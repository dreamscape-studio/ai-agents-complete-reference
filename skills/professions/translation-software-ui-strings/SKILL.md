---
name: translation-software-ui-strings
description: Localise app interface strings with context, length limits, and plural rules.
license: MIT
---

# Software UI String Localisation

Category: professions / translation-niches

## When to use
Software ships in additional languages.

## Inputs
- String files
- screenshots or context notes
- character limits

## Steps
1. Provide translators context for every string: screen, action, and variables
2. Handle plurals, gender, and date or number formats per language rules
3. Respect length limits for buttons and labels, flagging impossible constraints early
4. Keep terminology consistent with platform conventions in each language
5. Test pseudo-localisation to find truncation and encoding bugs before translation
6. Review in the running app, not only in spreadsheets

## Outputs
Localised string files tested in product.

## Limits and pitfalls
Machine translation without review breaks UI meaning; accessibility labels need translation too.
