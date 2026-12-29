# Contributing to the MGU Store catalog

[Русский](CONTRIBUTING.md) · **English**

[Suggest a project](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=add-en.yml) · [Report a change or share a test](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/issues/new?template=update-en.yml) · [Browse the catalog](README.en.md)

GitHub issues and comments are public. Remove VINs, plates, addresses and credentials from screenshots and logs. Keep submissions about automotive features. Leave out access restriction workarounds, promotions, links to those tools, keys and configuration files. To flag a listing, give its name only.

## What helps other owners

- Share the repository URL, the app's purpose, the display it uses, the installation channel and the supported iDrive generations.
- For a fork, compare it with the latest original. Explain the difference a driver will notice. Mention any shared components the package replaces.
- For an in-car test, give the model, iDrive generation, firmware, app version and outcome. For maps, include the navigation app, phone connection, cluster type and HUD. Mention whether a route was active.

## When to use 🧪

Use the flag for builds described as experimental or awaiting in-car testing, including simulator and bench tests. Limit the flag to the affected generation, version or feature. For example, `ID7` · `ID8 (🧪 emulator)` flags only ID8. If an older version has been tested, name the new feature or version in brackets.

Missing test information is inconclusive. An unmarked entry carries no guarantee. When a test report arrives, record its scope and remove only the flags it resolves.

## Editing entries

1. The [Russian README](README.md) defines each repository, its channel, supported generations, order and nesting. Copy an existing three-line entry, keep a blank line between entries and list each repository once. Indent related variants and source links by two spaces on all three lines. A matching port stays visible even if the main app is for a different generation.
2. In [translations/en.json](translations/en.json), update the entry under `projects` keyed by `owner/repository`. Provide a `description` and a `title` if the English name differs. Translate new bracketed qualifiers under `labels`, keeping the 🧪 flag. Use `sections` and `notes` for section titles and notes. If a translation is missing, the catalog shows the Russian description with a pending translation notice.
3. The English project list, both indexes and all four generation pages are generated. The introduction and installation instructions outside the generated blocks in [README.en.md](README.en.md) can be edited directly. Keep existing section anchors so links from chats still work.

GitHub Actions [updates the pages](https://github.com/funcerthehikikomori/MGU-STORE-app-catalog/actions/workflows/index.yml) after changes on `main`. To rebuild locally, use Python 3.9 or newer from the repository root. No extra packages are needed.

```sh
python tools/catalog.py
python tools/catalog.py --check
python -m unittest discover -s tools
python tools/catalog.py --export
```

The first command rebuilds all six pages. The checks validate the local catalog and navigation without contacting GitHub. Verify availability separately. The export creates Russian Telegram messages and two offline catalogs in `export`. Keep `catalog.html` and `catalog.en.html` together. Open either file to switch languages, filter by generation or 🧪, search and print the selection to PDF.
