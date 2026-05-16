# Native Translator Codex Plugin - Repo Marketplace Bundle

Drop the contents of this repository into a repository root.

It contains:

- `plugins/native-translator/` - the Codex plugin.
- `.agents/plugins/marketplace.json` - repo-scoped marketplace entry.
- `.codex/agents/native-translator.toml` - optional project-scoped custom agent companion.

After copying, restart Codex and open `/plugins` or the Codex app plugin directory. Install `Native Translator` from `Local Native Translator Plugins`.

The plugin installs the bundled skill. The `.codex/agents/native-translator.toml` file is included separately because custom agents are configured outside the current plugin manifest format.
