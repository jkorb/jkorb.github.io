# Deployment and CV hosting

## Build and publish

`.github/workflows/build-and-deploy.yaml` uses GitHub's artifact-based Pages
workflow. Pull requests build and validate the site. A push to `main`, or a
manual workflow run from `main`, also deploys it.

1. Hugo 0.164.0 builds the production site with missing-translation warnings enabled.
2. The workflow tests the CV installer and checks out the latest `main` of
   [jkorb/cv](https://github.com/jkorb/cv) into `cv-source/` on the runner.
3. Make runs the CV tests and compiles all four PDFs in parallel.
4. `scripts/install-cvs.py` checks the four PDFs and copies them into `public/`.
5. `python3 scripts/check-site.py --require-cvs` validates pages, navigation, and PDFs.
6. The workflow uploads only `public/` for deployment at `https://jkorbmacher.xyz/`.

The CV checkout and TeX build files stay outside `public/`. A failed checkout,
build, or validation stops deployment and leaves the previous site live.

## Local release build

Follow the [CV build instructions](https://github.com/jkorb/cv#readme) for
Python 3.9+, Make and TeX Live or MacTeX. The workflow uses Ubuntu 24.04 and
the TeX packages listed there. For a fresh checkout, run these commands from
the website repository. If you already have the CV source, set `cv_dir` to
that directory and skip the clone.

```sh
cv_dir="$(mktemp -d)/cv"
git clone --depth 1 --branch main https://github.com/jkorb/cv.git "$cv_dir"
hugo --minify --gc --cleanDestinationDir --printI18nWarnings --panicOnWarning
python3 scripts/test-install-cvs.py
make -C "$cv_dir" test
make -C "$cv_dir" -j4 all LATEXMK='latexmk -norc'
python3 scripts/install-cvs.py "$cv_dir/output"
python3 scripts/check-site.py --require-cvs
```

Check all four homepages and the project/slide views at desktop and mobile
widths. Confirm drafts and future pages are absent. After pushing to `main`,
check the workflow result, all language switches, and all four live CV URLs.

The workflow pins Hugo for reproducibility. Test a production build and the
regression checks with a proposed new version before changing the pin. See
[development](development.md) for local preview and embargo checks.

## GitHub Pages configuration

In **Settings → Pages**, select **GitHub Actions** as the source, set the custom
domain to `jkorbmacher.xyz`, and enable **Enforce HTTPS** when available. Follow
GitHub's current [custom-domain documentation](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site)
if DNS changes are needed.

There is no scheduled deployment. When an embargo expires, push a change or run
**Actions → Build and deploy → Run workflow** from `main`. Hugo evaluates
`publishDate` at build time. Never add `-F` to production to bypass the embargo.

## Updating CV releases

| Release | Public URL |
| --- | --- |
| English (US) | `https://jkorbmacher.xyz/cv_jkorbmacher.pdf` |
| German | `https://jkorbmacher.xyz/de/cv.pdf` |
| Dutch | `https://jkorbmacher.xyz/nl/cv.pdf` |
| Italian | `https://jkorbmacher.xyz/it/cv.pdf` |

Edit and review the CVs in `jkorb/cv`. After merging changes there, run
**Actions → Build and deploy → Run workflow** on the website's `main` branch
or wait for the next website deployment. A push to the CV repository alone
does not trigger this workflow.

`data/cv.json` maps each compiled filename in `output/` to the public path
used by the homepage's `{{< cv >}}` shortcode. Change labels in `i18n/*.yaml`.
Preserve the English public path so old links keep working.

The installer checks every PDF's signature and end marker before replacing
any public file. Run it after Hugo because a clean rebuild removes the PDFs.
For routine local page checks, run `python3 scripts/check-site.py` without
`--require-cvs`.

## Troubleshooting

- **Build succeeds but does not deploy:** PR builds deliberately do not deploy.
  Check that the workflow ran from `main` and Pages uses GitHub Actions.
- **CV build fails.** Check the CV checkout revision in the workflow log,
  run the tests at that revision, and compare the required TeX packages and
  output filenames with the CV repository's README.
- **A page is visible only locally:** preview flags may include drafts or future
  content. Check `draft` and `publishDate` in all translations.
- **A translated project link disappears:** it is only listed when that language's
  target page is published. Keep publication fields synchronized.
