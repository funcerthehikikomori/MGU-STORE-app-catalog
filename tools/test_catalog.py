"""Run from the repository root with python -m unittest discover -s tools."""
import json
import re
import unittest
import xml.etree.ElementTree as ET

import catalog


class GenerationTests(unittest.TestCase):
    def test_matching_variants_are_not_lost_or_duplicated(self):
        def example(name, *marks):
            return catalog.Entry(name, "main", "Описание", "test/" + name, generations=list(marks))

        parent = example("original", "ID7")
        parent.related = [example("fork", "ID7"), example("port", "ID8 (бета)")]
        shared = example("bundle", "ID7", "ID8 (только служба)")
        shared.related = [example("sources", "ID8")]
        groups = {"maps": {"title": "Карты", "items": [parent, shared]},
                  "games": {"title": "Игры", "items": [example("game", "ID7")]}}

        view = catalog.for_generation(groups, "ID8")
        self.assertEqual(list(view), ["maps"])
        port, bundle = view["maps"]["items"]
        self.assertEqual(port.repo, "test/port")
        self.assertEqual(port.generations, ["ID8 (бета)"])
        self.assertEqual(bundle.generations, ["ID8 (только служба)"])
        self.assertEqual([child.repo for child in bundle.related], ["test/sources"])
        self.assertEqual(catalog.totals(view), (2, 1))
        self.assertEqual(catalog.totals(catalog.for_generation(groups, "ID7")), (3, 1))
        self.assertEqual(catalog.totals(groups), (3, 3))

    def test_invalid_generation_marks(self):
        sample = catalog.Entry("Test", "main", "Описание", "test/a")
        for marks in ([], ["ID7", "ID7 (бета)"], ["ID9"]):
            with self.subTest(marks=marks), self.assertRaises(ValueError):
                sample.generations = marks
                catalog.parse('<!-- projects -->\n<a name="test"></a>\n\n## Test\n\n'
                              + catalog.markdown_entry(sample) + '\n<!-- /projects -->')

    def test_translation_cannot_drop_a_testing_flag(self):
        item = catalog.Entry("App", "main", "Описание", "test/app",
                             generations=["ID7", "ID8 (🧪 стенд)"])
        groups = {"test": {"title": "Тест", "items": [item]}}
        data = {"projects": {"test/app": {"description": "Test app"}},
                "sections": {"test": "Test"}, "labels": {"🧪 стенд": "bench"}}
        with self.assertRaises(ValueError):
            catalog.english_groups(groups, data)
        data["labels"]["🧪 стенд"] = "🧪 bench"
        translated = catalog.english_groups(groups, data)["test"]["items"][0]
        self.assertEqual(translated.generations, ["ID7", "ID8 (🧪 bench)"])
        self.assertIn('data-experimental="ID8"', catalog.html_entry(translated))


class PublishedPagesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = catalog.README.read_text(encoding="utf-8")
        cls.groups = catalog.parse(catalog.PROJECTS.read_text(encoding="utf-8"))

    def test_pages_match_source_order_and_generation_scope(self):
        entries = [entry for group in self.groups.values() for item in group["items"]
                   for entry in (item, *item.related)]
        for name in ("README", *catalog.GENERATIONS):
            expected = [entry for entry in entries if name == "README" or
                        any(mark.startswith(name) for mark in entry.generations)]
            for en in (False, True):
                page = (catalog.ROOT / catalog.filename(name, en)).read_text(encoding="utf-8")
                rows = re.findall(r'<tr><td width="100%">(.*?)</td></tr>', page, re.S)
                self.assertEqual(len(rows), len(expected))
                self.assertIn(f"({len(expected)})**", page)
                for entry, row in zip(expected, rows):
                    self.assertIn(f'href="https://github.com/{entry.repo}"', row)
                    self.assertIn(f'<a name="{catalog.anchor(entry)}"></a>', row)
                    self.assertIn("<details><summary>", row)
                    marks = [m for m in entry.generations if name == "README" or m.startswith(name)]
                    self.assertEqual(re.findall(r'alt="(ID[78])"', row), [m[:3] for m in marks])
                    self.assertEqual(row.count("🧪"), sum("🧪" in m for m in marks))
                    self.assertNotIn("\n\n", row, "Blank lines break GFM tables")

    def test_card_images_and_new_arrivals(self):
        gallery = json.loads(catalog.GALLERY.read_text(encoding="utf-8"))
        entries = {entry.repo: entry for group in self.groups.values() for item in group["items"]
                   for entry in (item, *item.related)}
        self.assertEqual(len(gallery["new"]), len(set(gallery["new"])))
        self.assertTrue(set(gallery["new"]) <= entries.keys())
        for repo, card in gallery["cards"].items():
            self.assertIn(repo, entries)
            self.assertTrue(card["ru"].strip() and card["en"].strip())
            for active in ("README", "ID7", "ID8"):
                for en in (False, True):
                    _, image = catalog.preview(entries[repo], gallery["cards"], en, active)
                    if "image" in card:
                        self.assertTrue(image)
        self.assertNotIn("<img align=", catalog.card_row(entries[next(iter(entries))], {}, False, "ID7"))

    def test_developer_sources_and_installation_links(self):
        cards = json.loads(catalog.GALLERY.read_text(encoding="utf-8"))["cards"]
        entries = catalog.entry_index(self.groups)
        sources = {entry.repo for entry in self.groups["developers"]["items"]}
        self.assertEqual(sources, {repo for repo, entry in entries.items() if entry.channel == "Исходники"})
        pairs = [(repo, card["install_repo"]) for repo, card in cards.items() if "install_repo" in card]
        for repo, target in pairs:
            self.assertIn(repo, sources)
            self.assertIn(target, entries.keys() - sources)
            self.assertTrue({m[:3] for m in entries[repo].generations} &
                            {m[:3] for m in entries[target].generations})
        for name in ("README", *catalog.GENERATIONS):
            groups = self.groups if name == "README" else catalog.for_generation(self.groups, name)
            visible = catalog.entry_index(groups)
            for en in (False, True):
                page = (catalog.ROOT / catalog.filename(name, en)).read_text(encoding="utf-8")
                for key in ("developers", "archive"):
                    self.assertEqual(f'<a name="{key}"></a>' in page, key in groups)
                for repo, target in pairs:
                    if repo in visible and target in visible:
                        for start, end in ((repo, target), (target, repo)):
                            marker = f'<a name="{catalog.anchor(entries[start])}"></a>'
                            row = page.split(marker, 1)[1].split("</td>", 1)[0]
                            self.assertIn(f'href="#{catalog.anchor(entries[end])}"', row)

    def test_asset_files(self):
        for svg in (catalog.ROOT / "assets").rglob("*.svg"):
            self.assertTrue(ET.parse(svg).getroot().tag.endswith("svg"), svg)
        for name in ("README", *catalog.GENERATIONS):
            for en in (False, True):
                page = (catalog.ROOT / catalog.filename(name, en)).read_text(encoding="utf-8")
                self.assertIn("🇬🇧", page)
                self.assertIn("🇷🇺", page)
                local = re.findall(r'src="(assets/[^"]+)"', page)
                self.assertTrue(local)
                for path in set(local):
                    self.assertTrue((catalog.ROOT / path).is_file(), path)
                for anchor in re.findall(r'href="#([^"]+)"', page):
                    self.assertEqual(page.count(f'<a name="{anchor}"></a>'), 1, anchor)
                self.assertLess(len(page.encode()), 500 * 1024)

    def test_navigation(self):
        names = ("README", *catalog.GENERATIONS)
        files = [catalog.filename(name, en) for name in names for en in (False, True)]
        pages = {file: (catalog.ROOT / file).read_text(encoding="utf-8") for file in files}
        for page, text in pages.items():
            for target, anchor in re.findall(r"\]\(([\w.]+\.md)?#([\w-]+)\)", text):
                self.assertEqual(pages[target or page].count(f'<a name="{anchor}"></a>'), 1,
                                 f"{page} -> {target}#{anchor}")
            en = page.endswith(".en.md")
            self.assertIn(f"]({catalog.filename(page.split('.')[0], not en)})", text)
            for name in names:
                other = catalog.filename(name, en)
                if page != other:
                    self.assertIn(f"]({other})", text)
            for path in re.findall(r"\]\(([\w.]+\.md)\)", text):
                self.assertTrue((catalog.ROOT / path).is_file(), path)

    def test_shared_links(self):
        links = catalog.reference_links(self.text, self.groups, "https://github.com/test/catalog")
        for name in catalog.GENERATIONS:
            self.assertEqual(sum(href.endswith(f"/{name}.md") for _, href in links), 1)

        targets = {href for _, href in links}
        self.assertEqual(len(targets), len(links))
        for target in re.findall(r'\]\((ID[78]\.md#[\w-]+)\)', self.text):
            self.assertIn("https://github.com/test/catalog/blob/main/" + target, targets)
        for anchor in re.findall(r'href="(#app-[^"]+)"', self.text):
            self.assertIn("https://github.com/test/catalog" + anchor, targets)
        for image in re.findall(r'<a href="(https://[^"]+)"><img ', self.text):
            self.assertIn(image, targets)
