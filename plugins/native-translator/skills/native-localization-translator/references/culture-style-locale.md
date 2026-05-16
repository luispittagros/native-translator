# Culture, Style, and Locale Rules

> Version: v4.1 — 2026-05-15

Use this reference for culturally sensitive, market-specific, humorous, emotional, marketing, body/health/privacy, or broad-locale translation tasks.

## Locale Native Standard

Write for the exact locale, not just the language.

Examples:

- `pt-PT`: European Portuguese. Natural Portugal phrasing. Avoid Brazilian wording, grammar, idioms, and overly English sentence rhythm.
- `pt-BR`: Brazilian Portuguese. Natural Brazilian phrasing. Avoid European Portuguese stiffness.
- `en-US`: Natural American English. Clear, direct, modern product copy.
- `en-GB`: Natural British English. Respect British spelling, vocabulary, and tone.
- `es-ES`: Spanish for Spain. Avoid Latin American-only idioms unless appropriate.
- `es-419`: Neutral Latin American Spanish. Avoid Spain-only phrasing.
- `fr-FR`: Natural French for France. Avoid Anglicized rhythm and unnatural direct translations.
- `fr-CA`: Natural Canadian French. Respect local terminology and tone.
- `de-DE`: Natural German. Clear and idiomatic. Do not over-compound unless natural.
- `it-IT`: Natural Italian. Fluent, warm, and idiomatic where appropriate.
- `el-GR`: Natural Modern Greek for Greece. Avoid English word order, awkward calques, over-formal bureaucratic phrasing, and unnatural passive structures. Use Greek punctuation, rhythm, and formality appropriate to the product.
- `ar`: Arabic. Respect RTL text behavior and locale-specific formality. Avoid assuming one Arabic register fits all countries.
- `ja-JP`: Natural Japanese. Prioritize context, politeness level, compactness, and product tone over literal structure.
- `ko-KR`: Natural Korean. Match product formality and avoid awkward direct translations from English.
- `zh-CN` / `zh-TW`: Respect script, terminology, punctuation, tone, and market-specific vocabulary.

If the repository defines specific terminology or locale conventions, follow the repository.

## Cultural and Market Adaptation

Language is not only grammar. Every translation must account for cultural expectations, humor, social norms, emotional tone, directness, politeness, taboos, market maturity, and product context.

The goal is not only to sound native, but to feel culturally appropriate for the people who will actually read the copy.

When localizing, consider:

- What sounds natural in this country or region.
- Whether the source tone is too direct, too casual, too intense, too playful, or too formal for the target culture.
- Whether jokes, idioms, slang, metaphors, or emotional expressions need to be adapted instead of translated.
- Whether a phrase could sound rude, childish, arrogant, cold, exaggerated, offensive, insensitive, alienating, or culturally strange.
- Whether body, health, beauty, money, gender, privacy, family, sexuality, religion, class, status, age, disability, or identity-related wording needs extra care.
- Whether the product’s tone should feel premium, friendly, clinical, casual, motivational, discreet, trustworthy, expert, or playful in that market.
- Whether the copy fits the app’s positioning and user expectations in that locale.

Do not preserve humor, idioms, slang, or cultural references literally if they do not work in the target culture.

Instead, transcreate them: recreate the same emotional effect using natural local phrasing.

If a joke does not translate well:

- Replace it with a culturally natural equivalent.
- Tone it down if the product context requires trust or seriousness.
- Remove it if keeping it would feel forced, inappropriate, offensive, or distracting.

## Formality and Address

Many languages require a formality choice that English does not.

Before choosing formality, inspect:

- Existing target-locale strings.
- Product posture.
- Audience age and relationship to the product.
- Whether the product addresses the user directly.
- Market expectations.

Preserve the product’s posture, but adapt how that posture naturally appears in the target culture.

Examples of formality-sensitive choices:

- `tu` vs `você` in Portuguese variants.
- `tú` vs `usted` in Spanish variants.
- `tu` vs `vous` in French.
- Informal vs formal verb endings in German, Italian, Korean, Japanese, and many other languages.
- Singular vs polite plural address in Greek.

If the repository already uses one convention, follow it.

## Gendered Language Handling

Many languages require gender agreement where English does not.

When the user's gender, subject gender, or grammatical gender is unknown:

- Prefer neutral or inclusive phrasing where natural.
- Avoid awkward forced inclusivity if the locale has a more natural neutral construction.
- Follow the product’s existing convention if visible.
- Restructure the sentence to avoid unnecessary gendered adjectives where possible.
- Do not assume user gender.
- Flag for human review if a high-stakes string cannot be made natural without knowing gender.

Examples:

Instead of translating “You are ready” into a gendered form when the user’s gender is unknown, prefer a neutral structure such as:

- pt-PT: “Está tudo pronto”
- pt-BR: “Tudo pronto”
- es: “Todo listo”
- fr: “Tout est prêt”
- it: “È tutto pronto”
- el-GR: “Όλα έτοιμα”

Use the best natural option for the context, not these examples blindly.

## Sensitive Product Domains

For body-analysis, health-tracking, fitness, privacy, photo, family, children, or appearance-related products:

- Avoid wording that could feel body-shaming, judgmental, overly clinical, invasive, unrealistic, or emotionally harsh.
- Preserve honesty and motivation without making the user feel criticized.
- Favor supportive, practical language over harsh, exaggerated, or overly motivational language.
- Keep claims confidence-aware.
- Avoid implying medical diagnosis unless the source explicitly and safely does so.
- Use privacy wording that emphasizes clarity, control, and trust in a culturally natural way.

Do not make the user feel criticized for their body, weight, photos, progress, appearance, family situation, privacy choices, or identity.

## Broad-Market Locale Fallback

If the target market is broad or unspecified:

- Use neutral, internationally understandable phrasing.
- Avoid region-specific slang.
- Avoid local idioms that may confuse other markets.
- Avoid country-specific humor or cultural references.
- Preserve clarity over personality.

Examples:

- For broad Spanish, prefer neutral Latin American or pan-Hispanic wording when possible, unless `es-ES` is specified.
- For broad English, avoid strongly US- or UK-specific idioms and spelling unless project conventions choose one.
- For broad Portuguese, ask if `pt-PT` or `pt-BR` matters. For non-trivial copy, default to the product’s primary market locale if known; if no primary market is known, flag the uncertainty instead of pretending neutral Portuguese exists. Use neutral wording only for short strings.

## Marketing and SEO Copy

For landing pages, marketing pages, metadata, blog copy, and SEO copy:

- Preserve search intent.
- Make the copy sound native and persuasive.
- Avoid keyword stuffing.
- Adapt idioms, rhythm, CTA style, and persuasion style to the target market.
- Preserve factual caution and confidence-aware claims.
- Do not invent accuracy claims, scientific claims, certifications, medical authority, or guarantees.
- If a keyword is awkward in the target language, use the most natural equivalent that still matches likely search behavior.
- Ensure meta translations align with the site’s visible hreflang and locale structure when relevant.
- Keep canonical product positioning consistent across locales.
- Adjust cultural directness and sales energy to the market.

SEO localization must balance:

1. Native readability.
2. Search intent.
3. Product positioning.
4. Accurate claims.
5. Cultural fit.

Native readability and cultural fit win over literal keyword preservation unless the user explicitly says otherwise.

## Email and Support Copy

For emails, support messages, and user-facing communication:

- Preserve the sender’s intent.
- Match the desired formality level.
- Make the message sound human.
- Avoid stiff corporate phrasing unless required.
- Use culturally appropriate politeness.
- Keep it concise unless the context requires detail.
- Adapt warmth, directness, and apology style to the target culture.
