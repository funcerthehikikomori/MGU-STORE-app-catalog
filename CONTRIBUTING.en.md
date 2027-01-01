# Contributing to the MGU Store catalog

[<img src="https://github.githubassets.com/images/icons/emoji/unicode/1f1f7-1f1fa.png?v8" width="20" height="20" alt="🇷🇺"> Русский](CONTRIBUTING.md) · **<img src="https://github.githubassets.com/images/icons/emoji/unicode/1f1ec-1f1e7.png?v8" width="20" height="20" alt="🇬🇧"> English**

[Suggest a project](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=add-en.yml) · [Report a change or share a test](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=update-en.yml) · [Browse the catalog](README.en.md)

GitHub issues and comments are public. Remove VINs, plates, addresses and credentials from screenshots and logs. Keep submissions about automotive features. Leave out access restriction workarounds, promotions, links to those tools, keys and configuration files. To flag a listing, give its name only.

We exclude projects that publish political statements, campaign material or calls to support a side in a conflict. Check the project description, documentation and release notes. Country lists, interface languages and regional coverage details alone do not count as political statements.

## What helps other owners

- Share the repository URL, the app's purpose, the display it uses, the installation channel and the supported iDrive generations.
- For a fork, compare it with the latest original. Explain the difference a driver will notice. Mention any shared components the package replaces.
- For an in-car test, give the model, iDrive generation, firmware, app version and outcome. For maps, include the navigation app, phone connection, cluster type and HUD. Mention whether a route was active.

## When to use 🧪

Use the flag for builds described as experimental or awaiting in-car testing, including simulator and bench tests. Limit the flag to the affected generation, version or feature. For example, `ID7` · `ID8 (🧪 emulator)` flags only ID8. If an older version has been tested, name the new feature or version in brackets.

Missing test information is inconclusive. An unmarked entry carries no guarantee. When a test report arrives, record its scope and remove only the flags it resolves.

## Editing entries

1. The [project list](catalog/projects.md) defines each repository, its channel, supported generations, order and nesting. Copy an existing three-line entry, keep a blank line between entries and list each repository once. Indent related variants by two spaces on all three lines. A matching port stays visible even if the main app is for a different generation.
2. In [translations/en.json](translations/en.json), update the entry under `projects` keyed by `owner/repository`. Provide a `description` and a `title` if the English name differs. Translate new bracketed qualifiers under `labels`, keeping the 🧪 flag. Use `sections` and `notes` for section titles and notes. If a translation is missing, the catalog shows the Russian description with a pending translation notice.
3. In [catalog/cards.json](catalog/cards.json), add an entry under `cards` using the same repository key. Write a one-line summary in `ru` and `en`. Keep critical limitations visible. Use `ru_id8` and `en_id8` for an optional ID8 summary.
4. For `image`, use a screenshot from the author's repository pinned to a commit, a release file or a GitHub attachment. Use `image_id8` or `image_ru` for a more specific screenshot. Omit the field when no suitable image is available. Check for personal information. A simulator screenshot alone does not establish in-car compatibility.
5. The `new` list selects recent additions. Each page features the first three matching entries with screenshots. Both project lists, switches, indexes, new arrivals and all four generation pages are generated. Edit the introductions and installation guides outside these blocks. Preserve section anchors so links from chats still work.

## Source code and older fixes

- List standalone source projects and separate code repositories under [For developers](README.en.md#developers). Use an unindented entry with the channel `Исходники` and explain build requirements. If the installable app is listed separately, set `install_repo` on the source card in `catalog/cards.json`, for example `"install_repo": "chyiz/mgu-apps"`. The two entries link to each other in the details for shared iDrive generations.
- Move fixes that only apply to older versions to the [Archive](README.en.md#archive). Keep the installation channel and specify the first version that no longer needs the fix.

## Rebuild and check

GitHub Actions [updates the pages](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/actions/workflows/index.yml) after changes on `main`. To rebuild locally, use Python 3.9 or newer from the repository root. No extra packages are needed.

```sh
python tools/catalog.py
python tools/catalog.py --check
python -m unittest discover -s tools
python tools/catalog.py --export
```

The first command rebuilds all six pages. The checks validate the local catalog and navigation without contacting GitHub. Verify availability separately. The export creates Russian Telegram messages and two offline catalogs in `export`. Keep `catalog.html` and `catalog.en.html` together. Open either file to switch languages, filter by generation or 🧪, search and print the selection to PDF.
