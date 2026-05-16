# Native Translator Codex Plugin Marketplace Repo

Version: v4.1.1 - 2026-05-16

This repository packages `native-localization-translator` as a repo-scoped Codex marketplace plugin. The plugin provides native-quality localization, transcreation, locale-file editing, translation review, and strict JSON i18n QA.

## Repository layout

- `.agents/plugins/marketplace.json` - repo-scoped local marketplace entry.
- `plugins/native-translator/.codex-plugin/plugin.json` - Codex plugin manifest.
- `plugins/native-translator/skills/native-localization-translator/` - installable skill.
- `plugins/native-translator/skills/native-localization-translator/references/` - context, culture, file-format, examples, QA, and research references.
- `plugins/native-translator/skills/native-localization-translator/scripts/i18n_qa.py` - strict JSON structural i18n QA script.
- `plugins/native-translator/tests/test_i18n_qa.py` - plugin-source regression tests.
- `plugins/native-translator/optional-custom-agent/native-translator.toml` - optional Codex custom agent companion.
- `.codex/agents/native-translator.toml` - project-scoped copy of the optional custom agent.

The legacy project-local skill copy under `.agents/skills/native-localization-translator/` is kept for local development and compatibility. The marketplace plugin source is `plugins/native-translator`.

## Install from this repo

Open this repository in Codex, restart the session, then open `/plugins` or the Codex app plugin directory. Install `Native Translator` from `Local Native Translator Plugins`.

The marketplace entry points Codex at:

```txt
./plugins/native-translator
```

## Install into another repo

Copy these paths into the target repository root:

```txt
.agents/plugins/marketplace.json
plugins/native-translator/
```

Then restart Codex in that target repository and install `Native Translator` from the local marketplace.

## Optional custom agent

Plugins install the skill. Custom agents are configured separately under `.codex/agents/` or `~/.codex/agents/`.

For a project-scoped agent, copy:

```txt
plugins/native-translator/optional-custom-agent/native-translator.toml
```

to:

```txt
.codex/agents/native-translator.toml
```

## Usage

Invoke the plugin skill:

```txt
Use Native Translator to translate the new English strings into pt-PT, el-GR, es-ES, and fr-FR. Preserve keys, placeholders, ICU syntax, accessibility labels, and product claims.
```

Or explicitly invoke the bundled skill:

```txt
Use $native-localization-translator to review all locale files touched in this branch for native fluency, placeholder parity, ICU safety, cultural fit, accessibility labels, and unnecessary churn.
```

Run strict JSON structural QA from the plugin source folder:

```bash
python plugins/native-translator/skills/native-localization-translator/scripts/i18n_qa.py \
  --source path/to/en.json \
  --target path/to/el-GR.json \
  --ci \
  --json
```

The QA script supports strict JSON locale files only. For JSONC, JSON5, `.strings`, `.arb`, XLIFF, gettext, XML, or YAML files, use framework-specific tooling or convert/extract the relevant key/value content to strict JSON first.

## Verify

Run the plugin tests:

```bash
python -m unittest discover -s plugins/native-translator/tests
```

Run the legacy local-development tests:

```bash
python -m unittest discover -s tests
```

No third-party Python packages are required for the bundled QA script.

## Recent QA fix

v4.1.1 keeps real interpolation parity strict while avoiding false CRITICAL reports for:

- Literal percent symbols after brace tokens, such as `{percent}% complete`.
- Localized example email placeholders, such as `you@example.com` localized to `email@exemplo.com`.

Real contact emails still require exact parity outside placeholder/example email keys.
