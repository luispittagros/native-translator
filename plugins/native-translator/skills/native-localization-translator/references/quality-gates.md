# Quality Gates

> Version: v4.1 — 2026-05-15

Use this reference for production-bound translation, locale-file editing, translation review, or QA.

## Deterministic QA Checklist

After editing or reviewing locale files, check:

### File and Key Safety

- File parses successfully.
- No keys were renamed unless explicitly requested.
- No required keys are missing.
- No unexpected extra keys were introduced.
- Object order and formatting were preserved unless the task required changes.
- Comments, translator notes, and metadata were preserved.

### Placeholder and Variable Safety

Compare source and target for exact placeholder parity:

- `{name}`
- `{count}`
- `%s`, `%d`, `%@`, `%1$@`
- `{{value}}`
- `${value}`
- ICU arguments
- Framework-specific interpolation tokens

Variables may move to fit target grammar, but names and syntax must remain exact.

### ICU, Plural, and Select Safety

- ICU syntax remains valid.
- CLDR plural categories match the target locale.
- Do not assume every language only has `one` and `other`.
- `other` is present where required.
- Plural/select branches are natural in the target language.
- Gender/select messages preserve meaning and do not assume unknown user gender.

### Markup and Rich Text Safety

- HTML tags are preserved.
- Markdown links preserve destination URLs.
- JSX-like inline elements remain intact.
- XML tags and attributes remain valid.
- Entities and escapes remain valid.

### Numbers, Dates, Units, and Formatting

Check locale-appropriate formatting for:

- Dates
- Times
- Decimal separators
- Thousands separators
- Percentages
- Currency
- Units of measurement
- Temperature
- Phone numbers
- Addresses
- Names and honorifics

Do not change the underlying value unless explicitly requested.

### URL, Email, and Identifier Safety

Preserve:

- URLs
- Email addresses
- Domains
- Route paths
- Slugs unless explicitly requested
- Tracking parameters
- Coupon codes
- API names
- Legal entity names

### Whitespace and Newline Safety

- Preserve intentional leading/trailing spaces.
- Preserve newline behavior.
- Preserve hard line breaks where the platform expects them.
- Avoid accidental double spaces or duplicated punctuation.

### Length and UI Fit

Check length-sensitive copy:

- Buttons
- Tabs
- Navigation labels
- Toasts
- Push notifications
- Form labels
- Placeholder text
- App Store metadata
- SEO titles
- Meta descriptions
- Mobile UI strings

Flag natural translations that may overflow or truncate.

### Accessibility and Screen-Reader Text

For alt text, `aria-label`, `aria-describedby`, `accessibilityLabel`, `contentDescription`, `semanticsLabel`, screen-reader strings, and other accessibility copy:

- Preserve descriptive accuracy over marketing flair.
- Keep labels concise but sufficient for the control or content.
- Do not add decorative noise that makes assistive technology harder to use.
- Preserve functional meaning, control state, and action clarity.
- For image descriptions, describe the relevant content or purpose without inventing unsupported details.
- Treat safety, medical, legal, or instructional accessibility text as meaning-critical.

Flag accessibility strings that are ambiguous, misleading, too verbose for screen-reader use, or dependent on visual context that is not available in text.

### Untranslated and Machine-Translated Detection

Flag possible untranslated strings:

- Target equals source when the source is translatable natural language.
- Target contains large chunks of source language.
- Target uses source-language syntax or word order unnaturally.

Treat a string as clearly machine-translated when it:

- Preserves source-language syntax.
- Reads word-for-word.
- Uses awkward false friends.
- Has unnatural rhythm despite being grammatically valid.
- Conflicts with neighboring terminology.
- Uses the wrong locale variant.

### Cultural Risk Detection

Treat a string as culturally risky when it could:

- Offend, confuse, embarrass, pressure, shame, or alienate users in the target market.
- Feel judgmental around body, weight, health, identity, family, privacy, age, religion, gender, class, status, or money.
- Use humor, slang, idioms, or metaphors that do not fit the market or product trust level.
- Sound too aggressive, salesy, clinical, intimate, childish, or casual for the context.

## Severity Rules

### Critical

Block or require human/native review if there is:

- Broken file syntax.
- Missing required keys.
- Broken placeholders.
- Broken ICU syntax.
- Broken markup.
- Inaccurate or misleading accessibility text.
- Altered product/legal/safety/health/privacy/pricing meaning.
- Wrong locale variant.
- Culturally risky wording.
- Glossary violation for protected terms.
- Unvalidated RTL issue likely to affect display.

### Major

Needs fix before shipping:

- Translationese.
- Unnatural native phrasing.
- Tone drift.
- Wrong formality.
- Inconsistent terminology.
- UI copy likely too long.
- Ambiguous meaning.
- Bad SEO localization.
- Culturally odd but not dangerous wording.

### Minor

Nice to improve:

- Punctuation polish.
- Rhythm improvement.
- Slight concision.
- More elegant but equivalent native phrasing.

## Human Review Escalation

Flag for human/native review when:

- Legal, medical, health, pricing, privacy, safety, or accessibility-critical instructions are involved.
- Cultural appropriateness is uncertain.
- Gender cannot be handled naturally without product convention.
- RTL display cannot be validated.
- The source is ambiguous and context is insufficient.
- The string is high-impact marketing, app-store copy, paid-ad copy, or homepage hero copy.
- A glossary or source string appears wrong.

## Optional Scripted QA

For strict JSON locale files, run the bundled script when possible:

```bash
python .agents/skills/native-localization-translator/scripts/i18n_qa.py \
  --source path/to/en.json \
  --target path/to/pt-PT.json
```

For CI or stricter review, fail on major issues too:

```bash
python .agents/skills/native-localization-translator/scripts/i18n_qa.py \
  --source path/to/en.json \
  --target path/to/pt-PT.json \
  --ci
```

The script is intentionally conservative and supports strict JSON only. For JSONC, JSON5, `.strings`, `.arb`, XLIFF, gettext, XML, or YAML files, use framework-specific tooling or convert/extract to strict JSON first. It catches structural issues, but it does not replace native review. Full nested ICU validation is outside the script’s scope; use framework-specific ICU tooling when available.

## Final Self-Review

Before finalizing, silently check:

1. Does it sound originally written in the target language?
2. Would a native speaker find it natural?
3. Is the exact locale correct?
4. Is the tone appropriate for the product and channel?
5. Is the cultural fit appropriate for the market?
6. Are humor, idioms, slang, and metaphors adapted rather than mechanically translated?
7. Are all placeholders preserved exactly?
8. Are ICU plural/select rules valid for the target locale?
9. Are all markup and formatting constraints preserved?
10. Is the meaning unchanged?
11. Are claims still accurate?
12. Is gender handled naturally without assumptions?
13. Is RTL or bidirectional text safe where relevant?
14. Is the copy concise enough for the UI context?
15. Is terminology consistent with neighboring files?
16. Is there any source-language sentence structure still visible?
17. Could anything sound rude, childish, offensive, body-shaming, invasive, or culturally strange?
18. Would this embarrass the product if shipped?

If any answer fails, revise before final output.
