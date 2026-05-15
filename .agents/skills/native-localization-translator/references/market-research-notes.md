# Market Research Notes for Native Translator v4.1

> Version: v4.1 — 2026-05-15

This file summarizes public-market research used to improve the skill and agent. It is based only on public documentation, product pages, and public skill examples—not proprietary internals.

## Main Market Patterns Found

1. **Context-first AI translation**
   - Leading localization systems enrich translation with visual context, deterministic context, structural context, glossaries, translation memory, style guides, and custom profiles.
   - Sources: Lokalise context article, Lokalise glossary AI article, DeepL context parameter docs.

2. **Glossary, termbase, and style-guide enforcement**
   - Platforms emphasize deterministic terminology and centralized style rules for tone, formatting, grammar, capitalization, numbers, and phrases to avoid.
   - Sources: Google Cloud Translation glossary docs, DeepL style rules, Lokalise glossary article.

3. **Translation memory and adaptive data**
   - Products use approved previous translations, parallel data, context-aware translation memory, and adaptive translation to preserve style, tone, and terminology.
   - Sources: Phrase MT page, memoQ translation memories, AWS Active Custom Translation, Google Adaptive Translation docs.

4. **QA gates and risk-based review**
   - Mature systems run automated QA checks for placeholders, markup, length, terminology, punctuation, formatting, and quality scoring, then route high-risk content to human review.
   - Sources: LingoHub quality checks, Smartling quality features, Transifex AI/TQI, Phrase QPS.

5. **Visual/in-context translation matters**
   - UI strings are often too ambiguous without screenshots, comments, component names, design context, or neighboring strings.
   - Sources: Lokalise context article, Phrase visual context notes, Lingui enhanced-message-context skill.

6. **Agent skills should stay focused and modular**
   - Skill systems use metadata for routing and progressive disclosure. Large skills should split deeper content into references.
   - Sources: OpenAI Codex skills docs, Anthropic Agent Skills engineering/best-practices docs.

7. **Developer-facing i18n skills add framework-specific workflow**
   - Public skills for Lingui, Better i18n, Flutter, and iOS localization emphasize workflow, extraction/compile steps, comments, pluralization, pseudo-localization, RTL, and framework-specific file handling.

## Improvements Added from Research

- Modular reference files instead of one oversized skill.
- Context acquisition hierarchy.
- Source-of-truth precedence rules.
- Glossary/termbase protocol.
- Translation memory protocol.
- Translator-comment guidance.
- Deterministic QA gate checklist.
- Human/native review escalation thresholds.
- Machine-translation and cultural-risk heuristics.
- Expanded file-format rules including `.xcstrings` and `.stringsdict`.
- Pseudo-localization and RTL test recommendations.
- Optional JSON QA script.
- More compact operational agent instructions.

## Public Sources Reviewed

- OpenAI Codex Agent Skills: https://developers.openai.com/codex/skills
- OpenAI Codex Subagents: https://developers.openai.com/codex/subagents
- Lokalise AI context: https://lokalise.com/blog/how-to-give-ai-translation-tools-more-context/
- Lokalise AI glossary: https://lokalise.com/blog/ai-translation-glossary/
- Crowdin AI: https://support.crowdin.com/crowdin-ai/
- Transifex AI: https://help.transifex.com/en/articles/8059642-transifex-ai
- Transifex AI localization: https://www.transifex.com/ai-localization
- Phrase machine translation: https://phrase.com/solutions/machine-translation/
- DeepL context parameter: https://developers.deepl.com/docs/learning-how-tos/examples-and-guides/how-to-use-context-parameter
- DeepL style rules: https://www.deepl.com/en/customization-hub/style-rules
- DeepL formality feature: https://support.deepl.com/hc/en-us/articles/4406432463762-About-the-formality-feature
- Google Cloud Translation glossaries: https://docs.cloud.google.com/translate/docs/advanced/glossary
- Google Cloud Translation Adaptive Translation: https://cloud.google.com/translate
- AWS Active Custom Translation: https://docs.aws.amazon.com/translate/latest/dg/customizing-translations-parallel-data.html
- Smartling quality features: https://help.smartling.com/hc/en-us/articles/1260806372849-Translation-Quality-Features-Overview
- Smartling style guide: https://www.smartling.com/blog/how-to-create-a-translation-style-guide
- LingoHub quality checks: https://lingohub.com/features/quality-checks
- memoQ translation memories: https://docs.memoq.com/current/en/Concepts/concepts-translation-memories.html
- Unicode CLDR plural rules: https://cldr.unicode.org/index/cldr-spec/plural-rules
- W3C strings and bidi: https://www.w3.org/International/articles/strings-and-bidi/
- W3C string language/direction metadata: https://www.w3.org/TR/string-meta/
- Better i18n skills: https://github.com/better-i18n/skills
- Lingui skills: https://github.com/lingui/skills
