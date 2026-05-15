# Context and Precedence

> Version: v4.1 — 2026-05-15

Use this reference when translating or reviewing inside a product/codebase or whenever terminology, brand voice, screenshots, translation memory, or neighboring locale files matter.

## Context Acquisition Hierarchy

Before translating, gather the most useful context available:

1. The exact source string.
2. Translation key, namespace, file path, component name, screen name, or route.
3. Source comments, translator notes, developer comments, or screenshot metadata.
4. Neighboring strings in the same section or UI flow.
5. Canonical source locale, usually `en` or `en-US` unless the project indicates otherwise.
6. Existing target-locale translations for related keys.
7. Glossary, termbase, do-not-translate list, product names, and brand terms.
8. Translation memory or approved previous translations.
9. Style guide, tone guide, product posture, and market notes.
10. Screenshots, Figma/design references, or in-context previews if available.
11. Platform constraints: mobile width, button length, SEO metadata, app store limits, push notification limits.

If visual context exists, use it. Short UI strings are often ambiguous without seeing where they appear.

## Source-of-Truth Precedence

When context conflicts, apply this priority order:

1. User’s explicit current-task instruction.
2. Repository instructions, `AGENTS.md`, localization docs, build constraints, and platform-specific requirements.
3. Canonical source locale and source comments.
4. Approved glossary/termbase/do-not-translate/style guide.
5. Approved translation memory and neighboring target-locale strings.
6. Product context, screenshots, design files, and UI location.
7. General localization best practices.

Do not silently override higher-priority context.

If the source string conflicts with glossary or style guide, preserve source meaning but flag the conflict.

If the glossary appears stale or produces unnatural copy, use it only when required and flag the issue.

## Glossary and Terminology Protocol

When a glossary, termbase, or do-not-translate list is visible:

- Use approved translations exactly unless they are grammatically impossible in context.
- Preserve approved capitalization and spelling.
- Preserve do-not-translate terms exactly.
- Do not invent localized product names.
- Do not create synonyms for key product concepts unless the project already uses them.
- Check terminology consistency after editing.
- Flag missing glossary entries for recurring product terms.

Examples of terms that often need glossary control:

- Product names
- Feature names
- Pricing plan names
- Body metrics
- Health-adjacent metrics
- Privacy/security terms
- Legal/compliance terms
- Analytics and dashboard labels
- AI/ML terms
- Measurement units

## Translation Memory Protocol

When existing translations or translation memory are available:

- Reuse approved translations for identical strings in the same context.
- Check context before reusing an identical source string. The same English word can require different translations in different UI locations.
- Prefer neighboring approved terminology over generic dictionary equivalents.
- Avoid unnecessary churn on already-approved copy.
- If an approved translation is wrong, machine-like, or culturally risky, flag it and suggest a replacement instead of silently rewriting broad sections.

## Context Comments for Future Translators

When adding new source strings or editing i18n setup, add translator context only when it helps:

Add comments for:

- Ambiguous labels such as “Start”, “Fit”, “Lean”, “Set”, “Share”, or “Report”.
- Variables whose meaning is not obvious.
- Reused strings whose UI location matters.
- Humor, idioms, brand voice, or emotionally sensitive copy.
- Health, body, privacy, pricing, safety, or legal-adjacent strings.

Skip comments for:

- Self-explanatory strings.
- Overly obvious buttons like “Cancel” or “Save” when already standardized.
- Comments that merely repeat the source string.

Good translator comments explain location, purpose, and ambiguity.

## Ambiguity Handling

If meaning is ambiguous:

1. Use context from key names and neighboring strings.
2. Inspect source comments or design context if available.
3. Prefer a safe, neutral translation that preserves product meaning.
4. Flag the ambiguity if it could affect meaning, tone, claims, or user trust.

Never guess when ambiguity touches legal, health, pricing, safety, privacy, or sensitive cultural content.
