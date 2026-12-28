# Internationalization

## Language and URL policy

| Language | Hugo key / switcher | HTML locale | Homepage | CV |
| --- | --- | --- | --- | --- |
| English (US), default | `en` | `en-US` | `/` | `/cv_jkorbmacher.pdf` |
| German | `de` | `de-DE` | `/de/` | `/de/cv.pdf` |
| Dutch | `nl` | `nl-NL` | `/nl/` | `/nl/cv.pdf` |
| Italian | `it` | `it-IT` | `/it/` | `/it/cv.pdf` |

The switcher uses [ISO 639 two-letter codes](https://en.wikipedia.org/wiki/List_of_ISO_639_language_codes).
Italian uses `it`, even though the supplied PDF filename uses `ita`. The English
locale is explicitly US English; the generic `en` key keeps the control compact.
Hugo also generates an `/en/` redirect to `/`. Existing English page URLs remain
unchanged. There is no automatic browser-language redirect or stored preference.

## Editing translations

Use [Hugo's translation-by-filename convention](https://gohugo.io/content-management/multilingual/):

```text
content/_index.md
content/_index.de.md
content/_index.nl.md
content/_index.it.md
content/projects/digital-proof-tools/index.md
content/projects/digital-proof-tools/index.de.md
```

Unsuffixed files belong to English. Use the same base filename and bundle for
translations, and keep slugs unchanged unless deliberately changing a URL.
Translate body text and descriptive front matter. Keep `draft`, `publishDate`,
layout, milestone status identifiers, collaborators, funder URLs, and embed URLs
synchronized. The current project and slide wrapper exist in all four languages.
The presentation title and externally hosted slides remain in their original
language.

Shared headings, status labels, project summaries, accessible labels, and address
floor/country labels live in `i18n/{en,de,nl,it}.yaml`. Add each new key to all four
files. `data/projects.yaml` references summaries with `description_key`; project
names and URLs stay in the shared record. Contact and profile data are shared.
Page metadata lives in front matter; language-specific defaults live in
`hugo.toml`.

Social-sharing cards also have English, German, Dutch, and Italian versions.
Keep `assets/social/og*.svg` and the exported `static/og*.png` files in sync
with the homepage name and description. The shared social metadata partial
selects the page language's image and derives its accessible description from
that language's homepage. See [Design](design.md#social-sharing-images).

Preserve official institution, journal, project, software, and personal names.
Translate surrounding prose and generic disciplines. Preserve research claims,
dates, quantities, and all link destinations. Do not translate paper or talk
titles. Third-party legal notices remain verbatim.

## Navigation and incomplete translations

`languages.html` and `language-alternates.html` use `.AllTranslations`. They offer
only existing, published counterparts; no false fallback page is labeled as a
translation. A page with no translations has no switcher. Translate all public
pages for the current four-language site, and update the regression checks when
adding routes. Hugo's missing-translation warnings are fatal in CI; maintain key
parity because Hugo can otherwise fall back to English.

Resolve internal project links using `site.GetPage` and the resulting page's
`RelPermalink`. Use Hugo's `relref` shortcode for internal links in translated
Markdown, for example `[Project]({{< relref "/projects/digital-proof-tools" >}})`.
Avoid hardcoding `/projects/.../` as a visitor-facing URL in translated prose.

## CVs

`data/cv.json` maps each Hugo language key to the compiled filename in
[jkorb/cv](https://github.com/jkorb/cv) and the published path. The CV build
uses `en-us` for English and `ita` for Italian. Hugo uses `en` and `it`.
The homepage's `{{< cv >}}` shortcode reads the same manifest as
`scripts/install-cvs.py`. Preserve the existing English PDF address.

Edit CV translations in the CV repository. See [deployment](deployment.md)
for build and publication instructions.
