# Install Native Translator as a Codex Plugin

## Repo-scoped local marketplace

Use this when everyone working in a repository should see the plugin in Codex.

1. Copy the plugin folder to:

```txt
$REPO_ROOT/plugins/native-translator
```

2. Add or update:

```txt
$REPO_ROOT/.agents/plugins/marketplace.json
```

with:

```json
{
  "name": "local-native-translator-plugins",
  "interface": {
    "displayName": "Local Native Translator Plugins"
  },
  "plugins": [
    {
      "name": "native-translator",
      "source": {
        "source": "local",
        "path": "./plugins/native-translator"
      },
      "policy": {
        "installation": "AVAILABLE",
        "authentication": "ON_INSTALL"
      },
      "category": "Productivity"
    }
  ]
}
```

3. Restart Codex.
4. Open the plugin directory and install `Native Translator` from the local marketplace.

## CLI marketplace add

If your marketplace bundle is local, run:

```bash
codex plugin marketplace add ./path/to/marketplace-root
```

Then open Codex and use `/plugins` to install the plugin.

## Optional custom agent

Plugins install the skill. If you also want the project-scoped custom agent, copy:

```txt
plugins/native-translator/optional-custom-agent/native-translator.toml
```

to:

```txt
$REPO_ROOT/.codex/agents/native-translator.toml
```

For a personal agent available across repositories, copy it to:

```txt
~/.codex/agents/native-translator.toml
```
