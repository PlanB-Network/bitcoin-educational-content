# Course sources

Every course can have a `sources/` folder with one file, `sources/sources.yml`. It lists the course's checkable claims: quotes, figures, dates, attributions, historical and product facts. For each claim it gives the evidence that backs it. The file travels with the course, so anyone (a reviewer, a translator, a reader) can see where a statement comes from. The platform can later show it as a "Sources" tab.

```
courses/
  └── btc101/
      ├── en.md
      ├── ...
      └── sources/
          └── sources.yml
```

## One entry per claim

```yaml
# sources.yml — <course id> · format: docs/course_sources.md

# --- <chapter title> ---
- chapitre: "<chapter title in en.md>"       # stable anchor (line numbers move)
  passage: "<a few exact words from en.md>"  # finds the place in the text
  affirmation: "<what the course claims, in one sentence>"
  statut: verifiee | corrigee | attribuee | contestee
  avant: "<previous wording>"                # only when statut is corrigee
  note: "<anything a reviewer should know>"
  sources:
    - titre: "<title>"
      auteur: "<author or institution>"
      date: "<publication date>"
      url: "<link>"                          # and/or
      reference: "<work, edition, page, or the exact excerpt>"
      type: primaire | secondaire
  consulte: 2026-12-05                       # date the source was actually read
```

The keys are in French because the file was born in a French-speaking team. Their meaning:

| Key | Meaning |
|---|---|
| `chapitre` | chapter title, as in `en.md` |
| `passage` | exact words from `en.md`, enough to find the sentence |
| `affirmation` | the claim being checked |
| `statut` | `verifiee` (confirmed), `corrigee` (the course was fixed; the old wording is in `avant`), `attribuee` (a quote whose original could not be found, so the course presents it as attributed), `contestee` (not confirmed: no source found, a secondary source only, or not yet checked) |
| `note` | free text. `à vérifier en ligne` means the claim has not been checked against an online source yet. `à revoir` means it was confirmed only by a secondary source. |
| `sources` | the evidence, primary first |
| `type` | `primaire`: the original text, BIP, code, release notes, archive, legal act. `secondaire`: an encyclopedia, an article about the original. |
| `consulte` | the day someone read the source. It is absent when the reference is cited from memory. |

## Rules

- **Primary source whenever one exists.** Wikipedia is only a secondary source, ideally with the reference it cites.
- **Never invent a source.** No source found means `statut: contestee` and a note.
- **Fix the course text, record the fix.** When a claim turns out wrong, the sentence in `en.md` is corrected and the entry gets `statut: corrigee` with the old wording in `avant`.
- **A Plan ₿ Academy page is never a source** for a Plan ₿ Academy course, because the argument would be circular.
- **Only the English text is sourced.** Translations follow `en.md`.
