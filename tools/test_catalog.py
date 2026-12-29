"""Run from the repository root with python -m unittest discover -s tools."""
import re
import unittest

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
        cls.groups = catalog.parse(cls.text)

    def test_exact_repository_lists_in_source_order(self):
        for name in catalog.GENERATIONS:
            expected = [entry.repo for group in self.groups.values() for item in group["items"]
                        for entry in (item, *item.related)
                        if any(mark.startswith(name) for mark in entry.generations)]
            for en in (False, True):
                page = (catalog.ROOT / catalog.filename(name, en)).read_text(encoding="utf-8")
                actual = re.findall(r"^ +\[([^\]]+)\]\(https://github\.com/", page, re.M)
                self.assertEqual(actual, expected, name)
                self.assertIn(f"**{name} ({len(expected)})**", page)

    def test_same_projects_and_testing_scope(self):
        def inventory(groups):
            return [(key, item.repo, entry.repo, catalog.CHANNELS.get(entry.channel, entry.channel),
                     [(mark[:3], "🧪" in mark) for mark in entry.generations])
                    for key, group in groups.items() for item in group["items"]
                    for entry in (item, *item.related)]
        translated = catalog.parse(catalog.ENGLISH.read_text(encoding="utf-8"))
        self.assertEqual(inventory(self.groups), inventory(translated))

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
            self.assertEqual(sum(f"/{name}.md" in href for _, href in links), 1)
