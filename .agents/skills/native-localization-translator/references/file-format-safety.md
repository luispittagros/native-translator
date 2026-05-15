# File Format and i18n Safety

> Version: v4.1 — 2026-05-15

Use this reference when editing locale files or working with framework-specific i18n formats.

## Universal Rules

Preserve the exact syntax conventions of the locale file format being edited.

Do not convert between formats unless explicitly requested.

Do not reorder keys unless the file or task requires it.

Do not normalize formatting if that creates unnecessary churn.

Do not change framework-specific metadata unless explicitly requested.

## JSON, JSONC, JSON5, and TypeScript Locale Objects

Preserve:

- Object shape.
- Key order.
- Escaping.
- Comments if the file format allows them, especially JSONC and JSON5 translator comments.
- TypeScript exports/imports.
- `as const`, type annotations, and module structure.

Check:

- Valid JSON, JSONC, JSON5, or TS syntax as appropriate.
- No accidental key renames.
- Placeholder parity.
- No comment stripping in JSONC/JSON5 unless explicitly requested.
- No trailing comma, unquoted-key, or quote-style changes unless consistent with project style.

## YAML

Preserve:

- Indentation.
- Block scalar style.
- Quoting style where meaningful.
- Anchors and aliases.
- Comments.

Be careful with strings that contain `:`, `{}`, `%`, `#`, leading zeros, or booleans such as `yes`, `no`, `on`, `off`.

## iOS `.strings`

Preserve:

- Keys.
- Comments.
- Semicolons.
- Escape sequences.
- Format specifiers such as `%@`, `%d`, `%1$@`.

Do not translate keys unless the project convention uses source text as keys and the task explicitly requires it.

## iOS `.stringsdict`

Use for pluralized strings and variable-dependent forms.

Preserve:

- Plist/XML structure.
- Variable names.
- Format specifiers.
- Plural category keys.

Match CLDR plural needs for the target locale.

Do not flatten a `.stringsdict` plural into a single `.strings` entry.

## Xcode `.xcstrings` String Catalogs

Preserve:

- Catalog JSON structure.
- Source language metadata.
- Localization state fields where present.
- Variation/plural/device-width entries.
- Developer comments.

When adding translations, update only the intended locale entries.

Flag if state changes such as “translated” or “reviewed” require project convention.

## Android XML String Resources

Preserve:

- Resource names.
- XML escaping.
- `<string>`, `<plurals>`, `<string-array>`, and formatting tags.
- `formatted="false"` attributes.
- Positional format specifiers such as `%1$s`.

Do not translate resource names.

For `<plurals>`, match Android/CLDR quantity categories for the target locale.

## Flutter `.arb`

Preserve:

- Message keys.
- `@key` metadata.
- Placeholder metadata.
- ICU syntax.
- Meaning/description fields.

Do not remove placeholder metadata.

Do not translate metadata keys.

## XLIFF `.xliff` / `.xlf`

Preserve:

- `id` attributes.
- Source/target structure.
- Inline tags.
- Notes.
- State and approved attributes unless explicitly requested.

Do not alter segmentation unless the task requires it.

## gettext `.po` / `.pot`

Preserve:

- `msgid`.
- `msgctxt`.
- Plural forms.
- Header metadata.
- Flags.
- Comments.

Translate `msgstr` only.

Respect `fuzzy` status according to project convention.

## Java `.properties`

Preserve:

- Keys.
- Escaping.
- Continuation lines.
- Unicode escapes where project style uses them.
- Format placeholders.

Be careful with `:` and `=` separators.

## Markdown and MDX

Preserve:

- Links and destinations.
- Frontmatter keys.
- Code fences.
- Inline code.
- Component names and props.
- SEO metadata fields.
- Heading hierarchy unless explicitly asked to adapt structure.

Translate visible prose, not code blocks, commands, package names, or API identifiers unless explicitly requested.

## Accessibility Strings

For accessibility-specific strings, preserve the function of the text, not just the words.

Common examples:

- Web `alt`, `aria-label`, `aria-describedby`, and visually hidden text.
- iOS `accessibilityLabel`, `accessibilityHint`, and `accessibilityValue`.
- Android `contentDescription`.
- Flutter `semanticsLabel`.

Rules:

- Translate what assistive-technology users need to know or do.
- Keep labels concise, descriptive, and action-oriented where relevant.
- Do not add decorative or promotional copy to accessibility labels.
- Do not omit state, role, or action information if the source includes it.
- Flag strings that require visual context to localize accurately.

## RTL and Bidirectional Text

For right-to-left locales such as Arabic, Hebrew, Persian/Farsi, or Urdu:

- Ensure string direction, punctuation, number placement, and placeholder ordering remain natural.
- Preserve placeholders exactly while placing them where they read correctly in the target language.
- Be careful with mixed LTR/RTL strings, brand names, numbers, URLs, email addresses, variables, and code-like tokens.
- Follow repository conventions for bidi control characters if they exist.
- Do not introduce invisible bidi control characters unless the project convention or specific string context clearly requires them.

If RTL layout or directionality cannot be validated from the string alone, flag it for UI review.

## Pseudo-Localization and UI Testing

When working on UI localization setup or reviewing readiness:

- Recommend pseudo-localization for text expansion.
- Recommend RTL pseudo-locale testing for mirrored layout if the app may support RTL languages.
- Flag strings that are too short/ambiguous for translators.
- Flag hardcoded user-facing strings that bypass i18n extraction.
