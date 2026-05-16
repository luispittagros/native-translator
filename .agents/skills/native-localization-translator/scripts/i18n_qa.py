#!/usr/bin/env python3
"""Lightweight strict-JSON i18n QA for locale files.

Checks:
- JSON parseability
- missing/extra keys
- empty target strings
- potential untranslated strings
- placeholder parity
- ICU argument/type parity for known message headers
- invalid ICU-like message type typos, such as ``plurale`` instead of ``plural``
- HTML/XML-ish tag parity
- URL/email parity, with localized example-email placeholders allowed
- newline parity
- leading/trailing whitespace parity
- target length ratio warnings

This script is intentionally conservative. It complements, but does not replace,
native linguistic review.

Scope note:
This script supports strict JSON files only. For JSONC, JSON5, .strings, .arb,
XLIFF, gettext, XML, or YAML, use framework-specific tooling or convert/extract
to strict JSON first.

Full ICU parsing, including deeply nested ICU messages and CLDR category
validation, is out of scope for this lightweight script. Use framework-specific
ICU tooling when available.
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

PLACEHOLDER_PATTERNS = [
    re.compile(r"\{\{\s*[^{}]+?\s*\}\}"),          # {{ value }}
    re.compile(r"\$\{[^{}]+?\}"),                    # ${value}
    re.compile(r"(?<![\d}])%(?:\d+\$)?[+#0\-]?(?:\d+|\*)?(?:\.\d+)?(?:hh|h|ll|l|L)?[@sdifouxXFeEgGcCp]"),  # printf/iOS
    re.compile(r"(?<!\{)\{[A-Za-z_][A-Za-z0-9_.-]*\}(?!\})"),  # {name}
]
KNOWN_ICU_TYPES = {"plural", "select", "selectordinal", "number", "date", "time"}
ICU_ANY_HEADER_RE = re.compile(r"\{\s*([A-Za-z_][A-Za-z0-9_.-]*)\s*,\s*([A-Za-z_][A-Za-z0-9_.-]*)\s*,")
TAG_RE = re.compile(r"</?[A-Za-z][A-Za-z0-9:-]*(?:\s+[^<>]*?)?/?>")
URL_RE = re.compile(r"https?://[^\s)\]}>\"']+")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
EMAIL_PLACEHOLDER_KEY_MARKERS = ("placeholder", "example", "sample", "demo", "dummy")
LETTER_RE = re.compile(
    r"[A-Za-zÀ-ÖØ-öø-ÿĀ-žƀ-ɏͰ-ϿЀ-ӿ֐-׿؀-ۿ一-鿿ぁ-ゟ゠-ヿ가-힣]",
    re.UNICODE,
)

SEVERITY_RANK = {"MINOR": 1, "MAJOR": 2, "CRITICAL": 3}


@dataclass
class Issue:
    severity: str
    key: str
    message: str


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise SystemExit(f"CRITICAL: failed to parse {path}: {exc}") from exc


def flatten(value: Any, prefix: str = "") -> dict[str, str]:
    out: dict[str, str] = {}
    if isinstance(value, dict):
        for key, child in value.items():
            child_prefix = f"{prefix}.{key}" if prefix else str(key)
            out.update(flatten(child, child_prefix))
    elif isinstance(value, list):
        for idx, child in enumerate(value):
            child_prefix = f"{prefix}[{idx}]"
            out.update(flatten(child, child_prefix))
    elif isinstance(value, str):
        out[prefix] = value
    return out


def collect_placeholders(text: str) -> list[str]:
    values: list[str] = []
    for pattern in PLACEHOLDER_PATTERNS:
        values.extend(pattern.findall(text))
    return sorted(values)


def collect_icu_headers(text: str) -> list[tuple[str, str]]:
    return sorted(
        (arg, kind)
        for arg, kind in ICU_ANY_HEADER_RE.findall(text)
        if kind in KNOWN_ICU_TYPES
    )


def collect_invalid_icu_headers(text: str) -> list[tuple[str, str]]:
    return sorted(
        (arg, kind)
        for arg, kind in ICU_ANY_HEADER_RE.findall(text)
        if kind not in KNOWN_ICU_TYPES
    )


def collect(pattern: re.Pattern[str], text: str) -> list[str]:
    return sorted(pattern.findall(text))


def is_email_placeholder_key(key: str) -> bool:
    normalized = re.sub(r"[^a-z0-9]+", "", key.lower())
    return "email" in normalized and any(marker in normalized for marker in EMAIL_PLACEHOLDER_KEY_MARKERS)


def looks_translatable(text: str) -> bool:
    stripped = text.strip()
    if not stripped:
        return False
    if not LETTER_RE.search(stripped):
        return False
    # Ignore obvious non-copy tokens while still flagging normal one-word UI labels like "Save".
    if URL_RE.fullmatch(stripped) or EMAIL_RE.fullmatch(stripped):
        return False
    if stripped.startswith("{") and stripped.endswith("}"):
        return False
    if re.fullmatch(r"[A-Z0-9_.:/#?&=%{}$@\-]{2,}", stripped):
        return False
    return True


def compare(source: dict[str, str], target: dict[str, str], max_length_ratio: float) -> list[Issue]:
    issues: list[Issue] = []
    source_keys = set(source)
    target_keys = set(target)

    for key in sorted(source_keys - target_keys):
        issues.append(Issue("CRITICAL", key, "missing target key"))
    for key in sorted(target_keys - source_keys):
        issues.append(Issue("MAJOR", key, "extra target key not present in source"))

    for key in sorted(source_keys & target_keys):
        src = source[key]
        tgt = target[key]

        if tgt == "":
            issues.append(Issue("CRITICAL", key, "empty target string"))
            continue

        src_ph = collect_placeholders(src)
        tgt_ph = collect_placeholders(tgt)
        if src_ph != tgt_ph:
            issues.append(Issue("CRITICAL", key, f"placeholder mismatch: source={src_ph} target={tgt_ph}"))

        src_invalid_icu = collect_invalid_icu_headers(src)
        tgt_invalid_icu = collect_invalid_icu_headers(tgt)
        if src_invalid_icu:
            issues.append(Issue("CRITICAL", key, f"source contains invalid ICU-like message type(s): {src_invalid_icu}"))
        if tgt_invalid_icu:
            issues.append(Issue("CRITICAL", key, f"target contains invalid ICU-like message type(s): {tgt_invalid_icu}"))

        src_icu = collect_icu_headers(src)
        tgt_icu = collect_icu_headers(tgt)
        if src_icu != tgt_icu:
            issues.append(Issue("CRITICAL", key, f"ICU argument/type mismatch: source={src_icu} target={tgt_icu}"))

        src_tags = collect(TAG_RE, src)
        tgt_tags = collect(TAG_RE, tgt)
        if src_tags != tgt_tags:
            issues.append(Issue("CRITICAL", key, f"markup/tag mismatch: source={src_tags} target={tgt_tags}"))

        src_urls = collect(URL_RE, src)
        tgt_urls = collect(URL_RE, tgt)
        if src_urls != tgt_urls:
            issues.append(Issue("CRITICAL", key, f"URL mismatch: source={src_urls} target={tgt_urls}"))

        src_emails = collect(EMAIL_RE, src)
        tgt_emails = collect(EMAIL_RE, tgt)
        if is_email_placeholder_key(key):
            if len(src_emails) != len(tgt_emails):
                issues.append(Issue("CRITICAL", key, f"email placeholder count mismatch: source={src_emails} target={tgt_emails}"))
        elif src_emails != tgt_emails:
            issues.append(Issue("CRITICAL", key, f"email mismatch: source={src_emails} target={tgt_emails}"))

        if src.count("\n") != tgt.count("\n"):
            issues.append(Issue("MAJOR", key, f"newline count changed: source={src.count(chr(10))} target={tgt.count(chr(10))}"))

        if (src[:1].isspace() != tgt[:1].isspace()) or (src[-1:].isspace() != tgt[-1:].isspace()):
            issues.append(Issue("MAJOR", key, "leading/trailing whitespace behavior changed"))

        if src == tgt and looks_translatable(src):
            issues.append(Issue("MAJOR", key, "target equals source; possible untranslated string"))

        if len(src) >= 8 and len(tgt) / max(len(src), 1) > max_length_ratio:
            issues.append(Issue("MINOR", key, f"target length ratio {len(tgt) / len(src):.2f} exceeds {max_length_ratio:.2f}"))

    return issues


def parse_fail_on(value: str) -> str:
    normalized = value.upper()
    if normalized not in SEVERITY_RANK:
        allowed = ", ".join(SEVERITY_RANK)
        raise argparse.ArgumentTypeError(f"invalid severity {value!r}; choose one of: {allowed}")
    return normalized


def should_fail(issues: list[Issue], fail_on: str) -> bool:
    threshold = SEVERITY_RANK[fail_on]
    return any(SEVERITY_RANK[issue.severity] >= threshold for issue in issues)


def summarize(issues: list[Issue]) -> dict[str, int]:
    return {severity: sum(1 for issue in issues if issue.severity == severity) for severity in SEVERITY_RANK}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lightweight strict-JSON i18n QA")
    parser.add_argument("--source", required=True, type=Path, help="Source strict JSON locale file, e.g. en.json")
    parser.add_argument("--target", required=True, type=Path, help="Target strict JSON locale file, e.g. pt-PT.json")
    parser.add_argument("--max-length-ratio", type=float, default=1.6, help="Warn when target/source length ratio exceeds this value")
    parser.add_argument("--json", action="store_true", help="Output a self-describing JSON report")
    parser.add_argument(
        "--fail-on",
        type=parse_fail_on,
        default="CRITICAL",
        help="Exit with status 1 when this severity or higher is present. Choices: CRITICAL, MAJOR, MINOR. Default: CRITICAL.",
    )
    parser.add_argument("--strict", action="store_true", help="Alias for --fail-on MAJOR")
    parser.add_argument("--ci", action="store_true", help="Alias for --fail-on MAJOR for CI pipelines")
    args = parser.parse_args(argv)

    fail_on = "MAJOR" if args.strict or args.ci else args.fail_on

    source = flatten(load_json(args.source))
    target = flatten(load_json(args.target))
    issues = compare(source, target, args.max_length_ratio)
    failed = should_fail(issues, fail_on)

    if args.json:
        report = {
            "source": str(args.source),
            "target": str(args.target),
            "fail_on": fail_on,
            "failed": failed,
            "issue_count": len(issues),
            "summary": summarize(issues),
            "issues": [issue.__dict__ for issue in issues],
        }
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        if not issues:
            print("OK: no structural i18n QA issues found")
        else:
            for issue in issues:
                print(f"{issue.severity}\t{issue.key}\t{issue.message}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
