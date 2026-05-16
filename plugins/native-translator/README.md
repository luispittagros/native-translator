# Native Translator Codex Plugin

Version: v4.1.1 - 2026-05-16

A Codex plugin that packages the `native-localization-translator` skill for native-quality localization, transcreation, locale-file editing, translation review, and strict JSON i18n QA.

## What this plugin contains

- `.codex-plugin/plugin.json` - Codex plugin manifest.
- `skills/native-localization-translator/SKILL.md` - main skill entry point.
- `skills/native-localization-translator/references/` - context, culture, file-format, examples, QA, and research references.
- `skills/native-localization-translator/scripts/i18n_qa.py` - strict JSON structural i18n QA script.
- `tests/test_i18n_qa.py` - regression tests for the QA script.
- `optional-custom-agent/native-translator.toml` - optional Codex custom agent config. This is not installed automatically by the plugin manifest.

## Custom agent note

Current Codex plugins package skills, app integrations, MCP servers, hooks, and assets. Custom agents are configured separately under `.codex/agents/` or `~/.codex/agents/`.

This plugin installs the skill. The custom agent is included as an optional companion file so it can be copied into a project or user Codex config when a dedicated `native-translator` subagent is useful.

## Invoke the plugin skill

```txt
Use Native Translator to translate the new English strings into pt-PT, el-GR, es-ES, and fr-FR. Preserve keys, placeholders, ICU syntax, accessibility labels, and product claims.
```

Or explicitly invoke the bundled skill:

```txt
Use $native-localization-translator to review all locale files touched in this branch for native fluency, placeholder parity, ICU safety, cultural fit, accessibility labels, and unnecessary churn.
```

## Run JSON i18n QA from the plugin source folder

From inside the plugin root:

```bash
python skills/native-localization-translator/scripts/i18n_qa.py \
  --source path/to/en.json \
  --target path/to/el-GR.json \
  --ci \
  --json
```

The QA script supports strict JSON locale files only. For JSONC, JSON5, `.strings`, `.arb`, XLIFF, gettext, XML, or YAML files, use framework-specific tooling or convert/extract the relevant key/value content to strict JSON first.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## License

This package is internal/project-use by default. Replace `LICENSE.md` before public distribution.
