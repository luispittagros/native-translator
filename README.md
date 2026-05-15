# Native Translator Codex Package

Version: v4.1 — 2026-05-15

A production-grade Codex skill and agent for native-quality localization, transcreation, locale-file editing, translation review, and i18n QA.

## Files

- `.agents/skills/native-localization-translator/SKILL.md`
- `.agents/skills/native-localization-translator/references/context-and-precedence.md`
- `.agents/skills/native-localization-translator/references/quality-gates.md`
- `.agents/skills/native-localization-translator/references/culture-style-locale.md`
- `.agents/skills/native-localization-translator/references/file-format-safety.md`
- `.agents/skills/native-localization-translator/references/examples.md`
- `.agents/skills/native-localization-translator/references/market-research-notes.md`
- `.agents/skills/native-localization-translator/scripts/i18n_qa.py`
- `.codex/agents/native-translator.toml`
- `tests/test_i18n_qa.py`
- `RESEARCH.md` — pointer to the single source of truth in `references/market-research-notes.md`
- `LICENSE.md`
- `.gitignore`

## Installation

Install the package into any Codex workspace by copying the skill and agent files into that workspace:

```bash
mkdir -p /path/to/workspace/.agents/skills /path/to/workspace/.codex/agents
cp -R .agents/skills/native-localization-translator /path/to/workspace/.agents/skills/
cp .codex/agents/native-translator.toml /path/to/workspace/.codex/agents/
```

Then reopen that workspace in Codex, or restart the current Codex session, so the new skill and agent are discovered.

Verify the QA script and tests with:

```bash
python -m unittest discover -s tests
```

No third-party Python packages are required for the bundled QA script.

## Usage

Invoke the skill for translation/localization work:

```txt
Use $native-localization-translator to translate the new English strings into pt-PT, el-GR, es-ES, and fr-FR. Preserve all keys, placeholders, ICU syntax, and product claims. Make every locale sound native and culturally appropriate.
```

Invoke the agent for larger i18n work:

```txt
Spawn the native-translator agent to review all locale files touched in this branch. Check native fluency, wrong-locale phrasing, cultural risk, placeholder parity, ICU plural safety, accessibility labels, and unnecessary churn.
```

Run strict JSON structural QA:

```bash
python .agents/skills/native-localization-translator/scripts/i18n_qa.py \
  --source path/to/en.json \
  --target path/to/el-GR.json
```

The bundled QA script supports **strict JSON locale files only**. For JSONC, JSON5, `.strings`, `.arb`, XLIFF, gettext, XML, or YAML files, use framework-specific tooling or convert/extract the relevant key/value content to strict JSON first.

Run stricter CI-style QA that fails on major issues too:

```bash
python .agents/skills/native-localization-translator/scripts/i18n_qa.py \
  --source path/to/en.json \
  --target path/to/el-GR.json \
  --ci
```

Produce a self-describing JSON report for CI logs:

```bash
python .agents/skills/native-localization-translator/scripts/i18n_qa.py \
  --source path/to/en.json \
  --target path/to/el-GR.json \
  --ci \
  --json
```

Run the QA script tests:

```bash
python -m unittest discover -s tests
```

## What changed in v4.1

- Fixed the stale `market-research-notes.md` title.
- Added a self-describing `--json` report with `fail_on`, `failed`, `summary`, and issue details.
- Added `tests/test_i18n_qa.py` for clean files, placeholder mismatches, ICU type typos, untranslated labels, code-like tokens, and CI JSON output.
- Added invalid ICU-like message type detection, such as `plurale` instead of `plural`.
- Clarified that the bundled QA script supports strict JSON files only.
- Tightened the agent description to clarify that glossary, translation memory, and style guides are consumed when present in the repo or task context.

## What changed in v4.0

- Added Greek (`el-GR`) guidance and examples.
- Added accessibility and screen-reader localization rules.
- Added JSONC/JSON5 handling guidance.
- Added multi-locale batch and ICU plural examples.
- Refined broad Portuguese fallback: use the product’s primary market locale for non-trivial copy; do not pretend neutral Portuguese exists.
- Added CI/strict failure behavior to the QA script.
- Added ICU argument/type parity checks to the QA script while documenting that full nested ICU validation remains out of scope.
- Removed duplicate package content: the TOML agent and research reference are now the single sources of truth.
- Added `LICENSE.md` and `.gitignore` scaffolding.
