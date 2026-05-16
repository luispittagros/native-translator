from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".agents" / "skills" / "native-localization-translator" / "scripts" / "i18n_qa.py"


def load_qa_module():
    spec = importlib.util.spec_from_file_location("i18n_qa_under_test", SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Failed to load QA script from {SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


QA = load_qa_module()


class I18nQaScriptTests(unittest.TestCase):
    def run_qa(self, source: dict, target: dict, *extra: str) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            source_path = tmp_path / "en.json"
            target_path = tmp_path / "el-GR.json"
            source_path.write_text(json.dumps(source, ensure_ascii=False), encoding="utf-8")
            target_path.write_text(json.dumps(target, ensure_ascii=False), encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(SCRIPT), "--source", str(source_path), "--target", str(target_path), *extra],
                text=True,
                capture_output=True,
                check=False,
            )

    def test_clean_files_pass(self) -> None:
        result = self.run_qa(
            {"cta": "Start analysis", "photoCount": "{count, plural, one {# photo} other {# photos}}"},
            {"cta": "Έναρξη ανάλυσης", "photoCount": "{count, plural, one {# φωτογραφία} other {# φωτογραφίες}}"},
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("OK", result.stdout)

    def test_broken_placeholder_fails_default(self) -> None:
        result = self.run_qa({"hello": "Hi {name}"}, {"hello": "Γεια σου {user}"})
        self.assertEqual(result.returncode, 1)
        self.assertIn("placeholder mismatch", result.stdout)

    def test_literal_percent_after_brace_token_is_not_printf_placeholder(self) -> None:
        self.assertEqual(QA.collect_placeholders("{percent}% complete"), ["{percent}"])
        self.assertEqual(QA.collect_placeholders("Com {bodyFat}% de gordura"), ["{bodyFat}"])

    def test_literal_percent_after_brace_token_passes_cli_qa(self) -> None:
        result = self.run_qa(
            {"progress": "{percent}% complete", "bodyFat": "With {bodyFat}% body fat"},
            {"progress": "{percent}% concluído", "bodyFat": "Com {bodyFat}% de gordura"},
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_printf_placeholders_are_still_detected(self) -> None:
        placeholders = QA.collect_placeholders("%s %d %@ %1$@ %.2f")
        self.assertCountEqual(placeholders, ["%s", "%d", "%@", "%1$@", "%.2f"])

    def test_localized_example_email_placeholders_are_allowed(self) -> None:
        result = self.run_qa({"emailPlaceholder": "you@example.com"}, {"emailPlaceholder": "email@exemplo.com"})
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_non_placeholder_contact_emails_require_exact_parity(self) -> None:
        result = self.run_qa({"supportEmail": "Contact support@example.com"}, {"supportEmail": "Contacte apoio@example.com"})
        self.assertEqual(result.returncode, 1)
        self.assertIn("email mismatch", result.stdout)

    def test_ci_fails_on_major_untranslated_label(self) -> None:
        default = self.run_qa({"save": "Save"}, {"save": "Save"})
        strict = self.run_qa({"save": "Save"}, {"save": "Save"}, "--ci")
        self.assertEqual(default.returncode, 0)
        self.assertEqual(strict.returncode, 1)
        self.assertIn("possible untranslated string", strict.stdout)

    def test_code_like_tokens_are_not_flagged_as_untranslated(self) -> None:
        result = self.run_qa({"errorCode": "ERR_404", "url": "https://example.com"}, {"errorCode": "ERR_404", "url": "https://example.com"}, "--ci")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_invalid_icu_type_is_critical(self) -> None:
        result = self.run_qa(
            {"photos": "{count, plural, one {# photo} other {# photos}}"},
            {"photos": "{count, plurale, one {# φωτογραφία} other {# φωτογραφίες}}"},
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("invalid ICU-like message type", result.stdout)
        self.assertIn("ICU argument/type mismatch", result.stdout)

    def test_json_output_is_self_describing(self) -> None:
        result = self.run_qa({"save": "Save"}, {"save": "Save"}, "--json", "--ci")
        self.assertEqual(result.returncode, 1)
        report = json.loads(result.stdout)
        self.assertEqual(report["fail_on"], "MAJOR")
        self.assertTrue(report["failed"])
        self.assertEqual(report["summary"]["MAJOR"], 1)
        self.assertEqual(len(report["issues"]), 1)


if __name__ == "__main__":
    unittest.main()
