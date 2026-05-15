# Examples

> Version: v4.1 — 2026-05-15

Use these examples as quality anchors. Do not copy them blindly; adapt to the product’s existing tone and terminology.

## UI String Set: English to pt-PT and pt-BR

Source locale: `en`

```json
{
  "hero.title": "AI body analysis from photos",
  "hero.subtitle": "Get a realistic body fat range, muscle balance insights, and practical next steps from 1–4 photos.",
  "cta.start": "Start free analysis",
  "upload.error.tooFewPhotos": "Upload at least {minPhotos} photo to continue.",
  "upload.tooltip": "Use clear front, side, and back photos for a better result."
}
```

Natural `pt-PT` localization:

```json
{
  "hero.title": "Análise corporal por IA a partir de fotografias",
  "hero.subtitle": "Recebe uma estimativa realista da tua gordura corporal, insights sobre equilíbrio muscular e próximos passos práticos a partir de 1 a 4 fotografias.",
  "cta.start": "Começar análise grátis",
  "upload.error.tooFewPhotos": "Carrega pelo menos {minPhotos} fotografia para continuar.",
  "upload.tooltip": "Usa fotografias nítidas de frente, de lado e de costas para obteres um melhor resultado."
}
```

Natural `pt-BR` localization:

```json
{
  "hero.title": "Análise corporal com IA a partir de fotos",
  "hero.subtitle": "Receba uma estimativa realista da sua gordura corporal, insights sobre equilíbrio muscular e próximos passos práticos a partir de 1 a 4 fotos.",
  "cta.start": "Começar análise grátis",
  "upload.error.tooFewPhotos": "Envie pelo menos {minPhotos} foto para continuar.",
  "upload.tooltip": "Use fotos nítidas de frente, de lado e de costas para ter um resultado melhor."
}
```

Notes:

- `{minPhotos}` is preserved exactly.
- `pt-PT` uses `fotografias`, `carrega`, and European Portuguese rhythm.
- `pt-BR` uses `fotos`, `envie`, and Brazilian phrasing.
- The copy preserves confidence-aware positioning: “realistic body fat range/estimate,” not a fake exact number.
- The CTA stays compact.
- The tooltip is adapted naturally, not translated word-for-word.

## Bad vs Better: Translationese

Source:

```txt
You’re all set. We’ll take it from here.
```

Bad literal translation to French:

```txt
Vous êtes tout fixé. Nous le prendrons d’ici.
```

Better French:

```txt
C’est prêt. On s’occupe du reste.
```

Why:

- The better version recreates intent and tone.
- It avoids English idiom copied into French.
- It sounds like native UI copy.

## Cultural Adaptation: Humor

Source:

```txt
Oops, that photo ghosted us. Try uploading it again.
```

Potential issue:

- “Ghosted us” may not translate naturally and may sound too childish for a trust-sensitive app.

Better neutral UI version:

```txt
We couldn’t upload that photo. Please try again.
```

Better if playful tone is approved:

```txt
That photo didn’t make it through. Try uploading it again.
```

Why:

- The joke is softened to preserve trust.
- The user still knows exactly what to do.

## Body-Sensitive Copy

Source:

```txt
Fix your weak areas with a better plan.
```

Problem:

- “Weak areas” and “fix” can feel judgmental in body/fitness contexts.

Better:

```txt
Focus on the areas with the most room to improve.
```

Why:

- Still actionable.
- Less shaming.
- Better fit for body-analysis or health-adjacent products.

## Review Output Example

Current `pt-PT`:

```txt
Faça upload de pelo menos {minPhotos} fotos para continuar.
```

Issue classification: Major

Problem:

- `Faça upload` is Brazilian/English-influenced for many Portugal UI contexts.
- The source placeholder is preserved, so this is not critical.

Better native version:

```txt
Carrega pelo menos {minPhotos} fotografias para continuar.
```

Reason:

- More natural European Portuguese.
- Preserves `{minPhotos}`.
- Matches the product’s informal direct-address tone if the repo uses `tu`.

## Multi-Locale Batch Example

Source locale: `en`

```json
{
  "progress.title": "Your progress, without the guesswork",
  "progress.subtitle": "Compare your latest photos with your previous analysis and see what changed.",
  "cta.viewReport": "View report"
}
```

Natural `pt-PT`:

```json
{
  "progress.title": "O teu progresso, sem suposições",
  "progress.subtitle": "Compara as tuas fotografias mais recentes com a análise anterior e vê o que mudou.",
  "cta.viewReport": "Ver relatório"
}
```

Natural `es-ES`:

```json
{
  "progress.title": "Tu progreso, sin suposiciones",
  "progress.subtitle": "Compara tus fotos más recientes con tu análisis anterior y descubre qué ha cambiado.",
  "cta.viewReport": "Ver informe"
}
```

Natural `fr-FR`:

```json
{
  "progress.title": "Vos progrès, sans approximation",
  "progress.subtitle": "Comparez vos photos les plus récentes avec votre analyse précédente et voyez ce qui a changé.",
  "cta.viewReport": "Voir le rapport"
}
```

Natural `el-GR`:

```json
{
  "progress.title": "Η πρόοδός σου, χωρίς υποθέσεις",
  "progress.subtitle": "Σύγκρινε τις πιο πρόσφατες φωτογραφίες σου με την προηγούμενη ανάλυση και δες τι άλλαξε.",
  "cta.viewReport": "Προβολή αναφοράς"
}
```

Notes:

- Each locale is translated from the canonical source, not from another target locale.
- The tone stays supportive and confidence-aware.
- Greek uses natural Modern Greek rhythm rather than preserving English structure.

## ICU Plural Example

Source `en`:

```txt
{count, plural, one {# photo} other {# photos}}
```

Natural `el-GR`:

```txt
{count, plural, one {# φωτογραφία} other {# φωτογραφίες}}
```

Illustrative `pl-PL`:

```txt
{count, plural, one {# zdjęcie} few {# zdjęcia} many {# zdjęć} other {# zdjęcia}}
```

Illustrative `ar`:

```txt
{count, plural, zero {لا توجد صور} one {صورة واحدة} two {صورتان} few {# صور} many {# صورة} other {# صورة}}
```

Notes:

- Preserve the ICU argument, here `count`.
- Do not assume every locale only has `one` and `other`.
- Verify plural categories against the project’s CLDR/runtime behavior.
- Make each branch read naturally; do not only swap nouns mechanically.

## Accessibility Copy Example

Source:

```json
{
  "photoPreview.close.ariaLabel": "Close photo preview",
  "upload.front.alt": "Front body photo preview"
}
```

Natural `el-GR`:

```json
{
  "photoPreview.close.ariaLabel": "Κλείσιμο προεπισκόπησης φωτογραφίας",
  "upload.front.alt": "Προεπισκόπηση μπροστινής φωτογραφίας σώματος"
}
```

Why:

- The accessibility label describes the action clearly.
- The alt text is descriptive and neutral.
- No promotional or decorative text is added.
