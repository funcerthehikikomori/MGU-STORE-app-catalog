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
            page = (catalog.ROOT / f"{name}.md").read_text(encoding="utf-8")
            actual = re.findall(r"^ +\[([^\]]+)\]\(https://github\.com/", page, re.M)
            self.assertEqual(actual, expected, name)
            self.assertIn(f"**{name} ({len(expected)})**", page)

    def test_navigation(self):
        files = ["README.md", "ID7.md", "ID8.md"]
        pages = {file: (catalog.ROOT / file).read_text(encoding="utf-8") for file in files}
        for page, text in pages.items():
            for target, anchor in re.findall(r"\]\(((?:README|ID[78])\.md)?#([\w-]+)\)", text):
                self.assertEqual(pages[target or page].count(f'<a name="{anchor}"></a>'), 1,
                                 f"{page} -> {target}#{anchor}")
            for other in files:
                if page != other:
                    self.assertIn(f"]({other})", text)

    def test_shared_links(self):
        links = catalog.reference_links(self.text, self.groups, "https://github.com/test/catalog")
        for name in catalog.GENERATIONS:
            self.assertEqual(sum(f"/{name}.md" in href for _, href in links), 1)
