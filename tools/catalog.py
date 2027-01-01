"""Build both catalogs, iDrive views and offline exports from the shared project list."""
import argparse
import json
import re
import sys
from dataclasses import dataclass, field, replace
from datetime import date
from html import escape
from pathlib import Path
from textwrap import dedent
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
ENGLISH = ROOT / "README.en.md"
TRANSLATIONS = ROOT / "translations" / "en.json"
PROJECTS = ROOT / "catalog" / "projects.md"
GALLERY = ROOT / "catalog" / "cards.json"
OUT = ROOT / "export"
GENERATIONS = ("ID7", "ID8")
ENTRY = re.compile(
    r"- \*\*([^\n]+?)\*\* · `([^`\n]+)`"
    r"((?: · `ID[78](?: \([^`\n]+\))?`)*)<br>\n"
    r"  ([^\n]+)<br>\n"
    r"  \[([^\]\n]+)\]\(https://github\.com/([A-Za-z0-9-]+/[\w.-]+)\)"
)
DATE = re.compile(r"Редакция от (\d{2}\.\d{2}\.\d{4})")


@dataclass
class Entry:
    title: str
    channel: str
    description: str
    repo: str
    related: list = field(default_factory=list)
    generations: list = field(default_factory=list)


def between(text, key):
    left, right = f"<!-- {key} -->", f"<!-- /{key} -->"
    if text.count(left) != 1 or text.count(right) != 1 or text.index(left) > text.index(right):
        raise ValueError(f"Проверьте границы блока {key}")
    return text.index(left) + len(left), text.index(right)


def parse(text):
    a, b = between(text, "projects")
    groups, seen = {}, set()
    current = parent = None
    for block in re.split(r"\n[ \t]*\n+|\n(?=  - \*\*)", text[a:b].strip()):
        if not block.strip():
            continue
        if block.startswith('<a name='):
            # The anchor and the heading are separated by a blank line.
            anchor = re.fullmatch(r'<a name="([a-z][a-z0-9-]*)"></a>', block)
            if not anchor or anchor[1] in groups or anchor[1] in ("contents", "install", "new"):
                raise ValueError(f"Некорректная или повторная ссылка на раздел {block}")
            parent = None
            current = anchor[1]
            groups[current] = {"title": "", "items": []}
        elif current and block.startswith("## ") and not groups[current]["title"]:
            groups[current]["title"] = block[3:].strip()
        elif current and block.startswith("> "):
            groups[current]["note"] = block[2:]
            parent = None
            continue
        else:
            nested = block.startswith("  - ")
            item = ENTRY.fullmatch(dedent(block) if nested else block)
            if not current or not item:
                raise ValueError(f"Проверьте формат записи {block[:100]}")
            title, channel, marks, description, label, repo = item.groups()
            if label != repo or repo.casefold() in seen:
                raise ValueError(f"Повтор или несовпадение подписи и адреса {repo}")
            seen.add(repo.casefold())
            generations = re.findall(r"`([^`]+)`", marks)
            if not generations or len({mark[:3] for mark in generations}) != len(generations):
                raise ValueError(f"Укажите ID7 и/или ID8 по одному разу для {repo}")
            entry = Entry(title, channel, description, repo, generations=generations)
            if nested:
                if parent is None:
                    raise ValueError(f"Нет основной карточки для {repo}")
                parent.related.append(entry)
            else:
                parent = entry
                groups[current]["items"].append(entry)
    if not groups or any(not g["title"] or not g["items"] for g in groups.values()):
        raise ValueError("Каждому разделу нужны заголовок и хотя бы одна запись")
    return groups


def counts(group):
    items = group["items"]
    return len(items), sum(len(item.related) for item in items)


def totals(groups):
    rows = [counts(group) for group in groups.values()]
    return sum(row[0] for row in rows), sum(row[1] for row in rows)


def for_generation(groups, generation):
    """Filter each repository independently, keeping variants with a matching parent."""
    def selected(entry):
        marks = [mark for mark in entry.generations if mark.split()[0] == generation]
        return replace(entry, generations=marks, related=[]) if marks else None

    result = {}
    for key, group in groups.items():
        items = []
        for entry in group["items"]:
            parent = selected(entry)
            children = [child for item in entry.related if (child := selected(item))]
            if parent:
                parent.related = children
                items.append(parent)
            else:
                items.extend(children)
        if items:
            result[key] = {"title": group["title"], "items": items}
    return result


CHANNELS = {"Справка": "Guide", "Пакет": "Package", "Исходники": "Source code", "Уточнить": "Check first"}


def english_groups(groups, translations):
    """Keep URLs, generations, nesting and testing flags tied to the original cards."""
    def translate_mark(mark):
        name, _, detail = mark.partition(" (")
        if not detail:
            return name
        qualifier = detail[:-1]
        label = translations["labels"].get(qualifier, qualifier)
        if label.count("🧪") != qualifier.count("🧪"):
            raise ValueError(f"Проверьте метку 🧪 в переводе {mark}")
        return f"{name} ({label})"

    def translate(item):
        entry = translations["projects"].get(item.repo)
        if not entry:
            print(f"Добавьте перевод {item.repo} в translations/en.json", file=sys.stderr)
            entry = {"description": "English summary pending. Russian original — " + item.description}
        return replace(item, title=entry.get("title", item.title), description=entry["description"],
                       channel=CHANNELS.get(item.channel, item.channel),
                       generations=[translate_mark(mark) for mark in item.generations],
                       related=[translate(child) for child in item.related])

    return {key: {"title": translations["sections"].get(key, group["title"]),
                  "items": [translate(item) for item in group["items"]]}
            for key, group in groups.items()}


def filename(name, en):
    return f"{name}.en.md" if en else f"{name}.md"


LEGEND = {
    "ru": "Автор назвал сборку экспериментальной или пока не подтвердил проверку на машине. "
          "В скобках уточнены версия или функция. Отсутствие метки не гарантирует совместимость.",
    "en": "The author describes the build as experimental or has yet to confirm in-car testing. "
          "Check the version or feature in brackets. Unmarked entries may also be untested.",
}


def switcher(groups, views, active="README", en=False):
    russian = filename(active, False)
    english = filename(active, True)
    # Regional indicator pairs appear as letters on some Windows devices.
    ru_label = '<img src="https://github.githubassets.com/images/icons/emoji/unicode/1f1f7-1f1fa.png?v8" width="20" height="20" alt="🇷🇺"> Русский'
    en_label = '<img src="https://github.githubassets.com/images/icons/emoji/unicode/1f1ec-1f1e7.png?v8" width="20" height="20" alt="🇬🇧"> English'
    language = (f"[{ru_label}]({russian}) · **{en_label}**" if en
                else f"**{ru_label}** · [{en_label}]({english})")
    labels = []
    for name, selected in {"README": groups, **views}.items():
        label = ("All" if en else "Все") if name == "README" else name
        caption = f"**{label} ({sum(totals(selected))})**"
        if name != active:
            caption = f"[{caption}]({filename(name, en)})"
        labels.append(caption)
    legend = ("🧪 Experimental or awaiting in-car confirmation. Some screens are from simulators."
              if en else "🧪 Экспериментально или без проверки на машине. Среди снимков есть кадры из эмуляторов.")
    return "\n\n".join([language, "　·　".join(labels), legend])


def index(groups, stamp, views, en=False):
    main, extra = totals(groups)
    if en:
        summary = f"**{main + extra} repositories** · **{len(groups)} sections** · Updated {stamp}"
        header = "| Section | All | ID7 | ID8 |"
        total = "Total"
        hint = (f"{main} main repositories and {extra} related repositories. "
                "Select a number in the ID7 or ID8 column to open that section for your car.")
    else:
        summary = f"**Всего репозиториев — {main + extra}** · **Разделов — {len(groups)}** · Редакция от {stamp}"
        header = "| Раздел | Все | ID7 | ID8 |"
        total = "Итого"
        hint = (f"Основных репозиториев — {main}, дополнительных — {extra}. "
                "Числа в столбцах ID7 и ID8 открывают подборку по разделу.")
    lines = [summary, "", header, "| --- | ---: | ---: | ---: |"]
    for key, group in groups.items():
        # Allow the long Russian section name to wrap in the four-column mobile index.
        title = group["title"].replace("разработчиков", "разработ&shy;чиков")
        cells = [f"[{title}](#{key})", str(sum(counts(group)))]
        for name, view in views.items():
            target = filename(name, en)
            cells.append(f"[{sum(counts(view[key]))}]({target}#{key})" if key in view else "—")
        lines.append("| " + " | ".join(cells) + " |")
    totals_by_id = " | ".join(f"**{sum(totals(view))}**" for view in views.values())
    lines.extend([f"| **{total}** | **{main + extra}** | {totals_by_id} |", "", hint])
    return "\n".join(lines)


def markdown_entry(entry, indent=""):
    labels = " · ".join(f"`{mark}`" for mark in [entry.channel, *entry.generations])
    return (f"{indent}- **{entry.title}** · {labels}<br>\n"
            f"{indent}  {entry.description}<br>\n"
            f"{indent}  [{entry.repo}](https://github.com/{entry.repo})")


def anchor(entry):
    return "app-" + entry.repo.lower().replace("/", "--").replace(".", "-")


def preview(entry, cards, en, active):
    """Keep screenshot links in the author's repository, independent of the title."""
    card = cards.get(entry.repo, {})
    lang = "en" if en else "ru"
    short = card.get(lang + "_" + active.lower(), card.get(lang, ""))
    image = card.get("image_" + active.lower(), card.get("image_" + lang, card.get("image", "")))
    if image:
        root = re.escape(entry.repo)
        allowed = (rf"https://(?:raw\.githubusercontent\.com/{root}/[0-9a-f]{{40}}/[^?#]+"
                   rf"|github\.com/{root}/releases/download/[^?#]+"
                   r"|github\.com/user-attachments/assets/[a-f0-9-]+)")
        if not re.fullmatch(allowed, image):
            raise ValueError(f"Проверьте источник снимка {entry.repo}")
    return escape(short), escape(image, quote=True)


def badges(entry, compact=False):
    pieces = []
    for mark in entry.generations:
        name, _, detail = mark.partition(" ")
        pieces.append(f'<img src="assets/{name}.svg" width="44" height="19" alt="{name}">')
        if detail and not compact:
            pieces.append(escape(detail))
    if compact and any("🧪" in mark for mark in entry.generations):
        pieces.append("🧪")
    return " ".join(pieces)


def card_row(entry, cards, en, active, child=False, section="", links=()):
    short, image = preview(entry, cards, en, active)
    url = f"https://github.com/{entry.repo}"
    more = "Details and installation" if en else "Описание и установка"
    if section == "developers":
        more = "Project details" if en else "О проекте"
    elif section == "archive":
        more = "When this fix is needed" if en else "Когда нужно исправление"
    alt = ("Screen from " if en else "Экран из ") + entry.repo
    # A single cell keeps the thumbnail beside its own summary even on narrow displays.
    row = ['<tr><td width="100%">', f'<a name="{anchor(entry)}"></a>']
    if image:
        row.append(f'<a href="{image}"><img align="right" width="23%" src="{image}" alt="{alt}"></a>')
    prefix = "↳ " if child else ""
    row.append(f'{prefix}<strong><a href="{url}">{escape(entry.title)}</a></strong>  {badges(entry)}<br>')
    description = escape(entry.description)
    row.append(short or description)
    row.append(f'<details><summary>{more} · <code>{escape(entry.channel)}</code></summary>')
    if short and short != description:
        row.append(f'<p>{description}</p>')
    row.append(f'<a href="{url}">{entry.repo}</a>')
    if links:
        if section == "developers":
            label = "Install from" if en else "Источник для установки"
        else:
            label = "Source code" if en else "Исходники"
        targets = " · ".join(f'<a href="#{anchor(item)}">{escape(item.title)}</a>' for item in links)
        row.append(f'<p><strong>{label}</strong> · {targets}</p>')
    row.append('</details></td></tr>')
    return "\n".join(row)


def entry_index(groups):
    return {item.repo: item for group in groups.values() for parent in group["items"]
            for item in (parent, *parent.related)}


def source_links(groups, cards):
    """Connect code and installation cards only within the current generation."""
    entries = entry_index(groups)
    links = {}
    for source in groups.get("developers", {}).get("items", []):
        target = cards.get(source.repo, {}).get("install_repo")
        if target in entries:
            links[source.repo] = [entries[target]]
            links.setdefault(target, []).append(source)
    return links


def featured(groups, gallery, en, active):
    entries = entry_index(groups)
    recent = [entries[key] for key in gallery["new"] if key in entries]
    if not recent:
        return ""
    title = "New arrivals" if en else "Новинки"
    all_items = "All recent additions" if en else "Все последние добавления"
    gallery_items = []
    links = []
    for entry in recent:
        _, image = preview(entry, gallery["cards"], en, active)
        target = "#" + anchor(entry)
        label = escape(entry.title)
        if image and len(gallery_items) < 3:
            gallery_items.append(f'<td align="center" width="33%"><a href="{target}">'
                                 f'<img src="{image}" width="260" alt="{label}"><br>'
                                 f'<strong>{label}</strong></a><br>{badges(entry, True)}</td>')
        ids = " · ".join(escape(mark) for mark in entry.generations)
        links.append(f'<li><a href="{target}">{label}</a> · {ids}</li>')
    lines = ['<a name="new"></a>', "", f"## 🔥 {title}", ""]
    if gallery_items:
        lines.extend(["<table><tr>", *gallery_items, "</tr></table>", ""])
    lines.extend([f"<details><summary>{all_items} ({len(recent)})</summary>",
                  "<ul>", *links, "</ul></details>"])
    return "\n".join(lines)


def project_sections(groups, gallery, en, active, notes=None):
    back = "[Back to contents ↑](#contents)" if en else "[К разделам ↑](#contents)"
    all_label = "All generations" if en else "Все поколения"
    links = source_links(groups, gallery["cards"])
    lines = []
    for key, group in groups.items():
        banner = "assets/sections/" + key + (".en" if en else "") + ".svg"
        heading = group["title"]
        if (ROOT / banner).is_file():
            heading = f'<img src="{banner}" width="100%" alt="{escape(heading)}">'
        lines.extend([f'<a name="{key}"></a>', "", "## " + heading, ""])
        note = (notes or {}).get(key, group.get("note", ""))
        if note:
            if len(note) > 235:
                hint = "Usage notes" if en else "Что стоит знать"
                lines.extend([f"<details><summary>{hint}</summary>", "", note, "", "</details>", ""])
            else:
                lines.extend(["> " + note, ""])
        # Keep the table contiguous. Blank lines terminate a raw HTML block in GFM.
        lines.append("<table>")
        for item in group["items"]:
            for entry in (item, *item.related):
                lines.append(card_row(entry, gallery["cards"], en, active, child=entry is not item,
                                      section=key, links=links.get(entry.repo, ())))
        more = f" · [{all_label}]({filename('README', en)}#{key})" if active != "README" else ""
        lines.extend(["</table>", "", back + more, ""])
    return "\n".join(lines).rstrip()


def generation_page(name, groups, views, stamp, notice, gallery, en=False):
    view = views[name]
    count = sum(totals(view))
    if en:
        title = f"# BMW iDrive {name[-1]} · Apps for MGU Store"
        links = "[Contents](#contents) · [Add a source](README.en.md#install) · [Contribute](CONTRIBUTING.en.md)"
        contents, summary = "Contents", f"{count} repositories · Updated {stamp}"
        header, empty = "| Section | Repositories |", "No listings for this generation yet."
        reminder = "Check your firmware and equipment. Install and test while parked."
        label = "About the catalog"
    else:
        title = f"# BMW iDrive {name[-1]} · Приложения для MGU Store"
        links = "[Разделы](#contents) · [Как добавить источник](README.md#install) · [Дополнить каталог](CONTRIBUTING.md)"
        contents, summary = "Содержание", f"Репозиториев — {count} · Редакция от {stamp}"
        header, empty = "| Раздел | Репозитории |", "Для этого поколения пока нет проектов."
        reminder = "Проверьте прошивку и комплектацию. Устанавливайте и тестируйте приложения на стоянке."
        label = "О каталоге"
    lines = ["<!-- Generated by tools/catalog.py -->", "", title, "",
             switcher(groups, views, name, en), "", links, "", reminder, "",
             f"<details><summary>{label}</summary>", "", f"> {notice}", "", "</details>", "",
             featured(view, gallery, en, name), "", '<a name="contents"></a>', "",
             f"## {contents}", "", summary, ""]
    if not view:
        lines.append(empty)
    else:
        lines.extend([header, "| --- | ---: |"])
        for key, group in view.items():
            lines.append(f"| [{group['title']}](#{key}) | {sum(counts(group))} |")
        lines.extend(["", project_sections(view, gallery, en, name)])
    return "\n".join(lines) + "\n"


def write_block(text, key, content):
    start, end = between(text, key)
    return text[:start] + "\n\n" + content + "\n\n" + text[end:]


def pages(text, groups, stamp, gallery, en=False, notes=None):
    n, m = between(text, "notice")
    notice = text[n:m].strip().removeprefix("> ").strip()
    if not notice:
        raise ValueError("Отсутствует памятка для читателей")
    views = {name: for_generation(groups, name) for name in GENERATIONS}
    # The two reference sections have the same scope on both generation pages.
    for view in views.values():
        for key in ("developers", "archive"):
            if key in view:
                view[key]["note"] = (notes or {}).get(key, groups[key].get("note", ""))
    text = write_block(text, "index", index(groups, stamp, views, en))
    text = write_block(text, "filters", switcher(groups, views, en=en))
    text = write_block(text, "featured", featured(groups, gallery, en, "README"))
    text = write_block(text, "projects", project_sections(groups, gallery, en, "README", notes))
    files = {ROOT / filename("README", en): text}
    for name in views:
        files[ROOT / filename(name, en)] = generation_page(name, groups, views, stamp, notice, gallery, en)
    return files, notice


def plain_entry(item):
    heading = " · ".join([item.title, item.channel, *item.generations])
    return f"{heading}\n{item.description}\nhttps://github.com/{item.repo}"


def reference_links(text, groups, url, en=False):
    seen = {f"https://github.com/{entry.repo}" for group in groups.values()
            for item in group["items"] for entry in (item, *item.related)}
    links = []
    page = url + "/blob/main/README.en.md" if en else url
    titles = {"#" + anchor(e): e.title for e in entry_index(groups).values()}
    destinations = re.findall(r"\[([^\]\n]+)\]\(([^\s)]+)\)", text)
    # Card thumbnails and cross-references are HTML links, including in English.
    for row in re.findall(r"<tr><td .*?</td></tr>", text, re.S):
        key = re.search(r'<a name="([^"]+)">', row)
        if not key:
            continue
        title = titles["#" + key[1]]
        for href in re.findall(r'href="([^"]+)"', row):
            label = titles.get(href)
            if label:
                destinations.append((title + " → " + label, href))
            elif href not in seen:
                destinations.append((("Screenshot · " if en else "Снимок · ") + title, href))
    for target in re.findall(r'href="(#app-[^"]+)"', text):
        destinations.append((titles[target], target))
    for label, target in destinations:
        view = re.fullmatch(r"(ID[78])(?:\.en)?\.md#([\w-]+)", target)
        if view:
            label = view[1] + " · " + groups[view[2]]["title"]
        href = page + target if target.startswith("#") else urljoin(url + "/blob/main/", target)
        if href not in seen:
            seen.add(href)
            label = re.sub(r'<img [^>]+>\s*', '', label)
            links.append((label.strip("*").replace("&shy;", ""), href))
    return links


def messages(groups, url, stamp, notice, links):
    # Leave room for the shared notice and never split an entry across messages.
    limit = 4095 - len((f"BMW iDrive 7 и 8 · 999/999 · {stamp}\n{url}\n\n\n\n{notice}\n").encode("utf-16-le")) // 2
    parts = []
    body = ""
    for group in groups.values():
        heading = group["title"]
        new_heading = True
        for item in group["items"]:
            entry = plain_entry(item)
            for related in item.related:
                entry += "\n\n↳ " + plain_entry(related)
            prefix = heading + "\n\n" if new_heading else ""
            candidate = (body + "\n\n" + prefix + entry).strip()
            if len(candidate.encode("utf-16-le")) // 2 > limit:
                if body:
                    parts.append(body)
                candidate = heading + "\n\n" + entry
            body, new_heading = candidate, False
    parts.append(body)
    heading = "Ссылки и разделы каталога"
    if links:
        body = heading
        for label, href in links:
            line = f"\n\n{label}\n{href}"
            if len((body + line).encode("utf-16-le")) // 2 > limit:
                parts.append(body)
                body = heading
            body += line
        parts.append(body)
    for i, body in enumerate(parts, 1):
        msg = f"BMW iDrive 7 и 8 · {i}/{len(parts)} · {stamp}\n{url}\n\n{body}\n\n{notice}"
        if len((msg + "\n").encode("utf-16-le")) // 2 > 4096:
            raise ValueError("Слишком длинная запись для Telegram")
        yield msg + "\n"


def html_entry(item, tag="div"):
    repo = escape(item.repo)
    ids = " ".join(mark.split()[0] for mark in item.generations)
    experimental = " ".join(mark.split()[0] for mark in item.generations if "🧪" in mark)
    marks = "".join(f' · <small class="generation">{escape(mark)}</small>' for mark in item.generations)
    return (f'<{tag} data-ids="{ids}" data-experimental="{experimental}"><strong>{escape(item.title)}</strong> · '
            f'<small>{escape(item.channel)}</small>{marks}<br>'
            f'{escape(item.description)}<br><a href="https://github.com/{repo}">{repo}</a></{tag}>')


FILTER_SCRIPT = r"""<script>
const filters = document.querySelector('#filters');
const search = filters.querySelector('[type=search]');
const flag = filters.querySelector('[type=checkbox]');
const english = document.documentElement.lang === 'en';
const language = document.querySelector('#language');
const prefs = new URLSearchParams(location.search);
const buttons = filters.querySelectorAll('button');
const entries = [...document.querySelectorAll('[data-ids]')];
const normalize = text => text.toLowerCase().replaceAll('ё', 'е');
const texts = entries.map(entry => normalize(entry.textContent));
const sections = [...document.querySelectorAll('section')];
const nav = document.querySelectorAll('nav a');
function update() {
  const selected = filters.querySelector('[aria-pressed=true]');
  const terms = normalize(search.value.trim()).split(/\s+/);
  let count = 0;
  entries.forEach((entry, i) => {
    const ids = flag.checked ? entry.dataset.experimental : entry.dataset.ids;
    entry.hidden = !ids || !ids.includes(selected.value) ||
                   !terms.every(term => texts[i].includes(term));
    if (!entry.hidden) count++;
  });
  const visible = '[data-ids]:not([hidden])';
  document.querySelectorAll('.project, .project ul').forEach(el => {
    el.hidden = !el.querySelector(visible);
  });
  sections.forEach((section, i) => {
    const size = section.querySelectorAll(visible).length;
    section.hidden = nav[i].hidden = !size;
    nav[i].querySelector('span').textContent = size;
  });
  const none = english ? 'No results. Try a different search or filter.'
                       : 'Ничего не найдено. Измените запрос или фильтр.';
  document.querySelector('output').textContent = count
    ? selected.textContent + (flag.checked ? ' 🧪' : '') + ' · ' + count + ' / ' + entries.length
    : none;
  language.search = new URLSearchParams({id: selected.value, lab: flag.checked ? '1' : '0'});
}
flag.checked = prefs.get('lab') === '1';
const initial = [...buttons].find(b => b.value === prefs.get('id')) || buttons[0];
buttons.forEach(b => b.setAttribute('aria-pressed', String(b === initial)));
buttons.forEach(button => button.addEventListener('click', () => {
  buttons.forEach(b => b.setAttribute('aria-pressed', String(b === button)));
  update();
}));
search.addEventListener('input', update);
flag.addEventListener('change', update);
filters.hidden = false;
update();
</script>"""


def printable(groups, url, stamp, notice, links, en=False):
    main, extra = totals(groups)
    if en:
        lang, title = "en", "BMW iDrive 7 and 8 · Apps for MGU Store"
        language_link = '<a id="language" href="catalog.html" lang="ru">🇷🇺 Русский</a> · <b>🇬🇧 English</b>'
        search, placeholder, all_name = "Search", "Name, description or author", "All"
        only, references = "Show 🧪 only", "Catalog links and sections"
        summary = f"{main + extra} repositories · {main} main and {extra} related."
        guide = ("In MGU Store, open Sources → Add source (Settings → Add source on older versions). "
                 "Enter the owner and project. Select Releases, Tags or the named branch. "
                 "For USB and source builds follow the project guide. Check compatibility before installing.")
    else:
        lang, title = "ru", "BMW iDrive 7 и 8 · Приложения для MGU Store"
        language_link = '<b>🇷🇺 Русский</b> · <a id="language" href="catalog.en.html" lang="en">🇬🇧 English</a>'
        search, placeholder, all_name = "Поиск", "Название, описание или автор", "Все"
        only, references = "Только с меткой 🧪", "Ссылки и разделы каталога"
        summary = f"Всего репозиториев — {main + extra}. Основных — {main}, дополнительных — {extra}."
        guide = ("В MGU Store откройте Sources → Add source (в старых версиях Settings → Add source). "
                 "Введите адрес автора и проекта. Выберите Releases, Tags или ветку с указанным именем. "
                 "Для USB и исходников откройте инструкцию проекта. Перед установкой проверьте совместимость.")
    chunks = [f'''<!doctype html><html lang="{lang}"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>''', '''<style>
body{max-width:47rem;margin:auto;padding:1.2rem;color:#12253b;font:16px/1.5 system-ui,sans-serif}
a{color:#0059ac;overflow-wrap:anywhere}h1,h2{line-height:1.2}h2{margin-top:2em;break-after:avoid}
.project{padding:.8em 0;border-bottom:1px solid #d5dfe9;break-inside:avoid}
[hidden]{display:none!important}nav a,output{display:block}
#filters{display:flex;gap:.4rem;flex-wrap:wrap;margin:1em 0 .4em}
button,input{font:inherit;background:white;border:1px solid #9dabc0;border-radius:.5em;padding:.6em .9em}
button{cursor:pointer;font-weight:600;color:#0059ac}
button[aria-pressed=true]{background:#0059ac;border-color:#0059ac;color:white}
input[type=search]{min-width:0;flex:1 1 16em}output{font-weight:600}
label{flex-basis:100%;padding:.4em 0;cursor:pointer}input[type=checkbox]{accent-color:#0059ac}
.project>div[hidden]+ul{padding:0;margin:0;list-style:none}
ul{padding-left:1.35rem;margin-bottom:0}li{margin-top:.7em;break-inside:avoid}
small{color:#485e76}nav{line-height:1.8}strong{font-size:1.07em}
.generation{background:#edf2f6;color:#20384e;border-radius:.25em;padding:.1em .3em}
@page{size:A4;margin:15mm}@media print{body{font-size:10pt;padding:0}nav,#filters{display:none}a{text-decoration:none}}
</style>''', f'<h1>{title}</h1><p>{language_link} · {escape(stamp)} · <a href="{escape(url)}">GitHub</a></p>',
              f'<div id="filters" role="group" aria-label="iDrive · {search}" hidden>'
              f'<button value="" aria-pressed="true">{all_name}</button>'
              '<button value="ID7" aria-pressed="false">ID7</button>'
              '<button value="ID8" aria-pressed="false">ID8</button>'
              f'<input type="search" aria-label="{search}" placeholder="{placeholder}">'
              f'<label><input type="checkbox"> {only}</label></div>'
              '<output aria-live="polite"></output>',
              f'<p>{summary}</p><p>🧪 {LEGEND[lang]}</p>',
              f'<p><small>{escape(notice)}</small></p>',
              f'<p>{guide}</p><nav>']
    for key, g in groups.items():
        chunks.append(f'<a href="#{key}">{escape(g["title"])} · <span>{sum(counts(g))}</span></a>')
    chunks.append('</nav>')
    for key, g in groups.items():
        chunks.append(f'<section id="{key}"><h2>{escape(g["title"])}</h2>')
        for item in g["items"]:
            chunks.append('<div class="project">' + html_entry(item))
            if item.related:
                chunks.append('<ul>')
                chunks.extend(html_entry(child, "li") for child in item.related)
                chunks.append('</ul>')
            chunks.append('</div>')
        chunks.append('</section>')
    chunks.append(f'<h2>{references}</h2><ul>')
    for label, href in links:
        chunks.append(f'<li>{escape(label)}<br><a href="{escape(href)}">{escape(href)}</a></li>')
    chunks.extend(['</ul>', FILTER_SCRIPT, '</html>'])
    return "\n".join(chunks) + "\n"


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="проверить каталог и обе подборки")
    mode.add_argument("--export", action="store_true", help="подготовить сообщения и версию для печати")
    mode.add_argument("--date", type=date.fromisoformat, help="дата редакции в формате YYYY-MM-DD")
    args = cli.parse_args()
    text = README.read_text(encoding="utf-8")
    groups = parse(PROJECTS.read_text(encoding="utf-8"))
    gallery = json.loads(GALLERY.read_text(encoding="utf-8"))
    a, b = between(text, "index")
    if args.check or args.export:
        match = DATE.search(text[a:b])
        if not match:
            raise ValueError("Нет даты редакции. Запустите python tools/catalog.py")
        day, month, year = map(int, match[1].split("."))
        stamp = date(year, month, day)
    else:
        stamp = args.date or date.today()
    translations = json.loads(TRANSLATIONS.read_text(encoding="utf-8"))
    english = english_groups(groups, translations)
    en_text = ENGLISH.read_text(encoding="utf-8")
    en_stamp = stamp.isoformat()
    en_files, en_notice = pages(en_text, english, en_stamp, gallery, en=True, notes=translations["notes"])
    stamp = stamp.strftime("%d.%m.%Y")
    files, notice = pages(text, groups, stamp, gallery)
    files.update(en_files)
    for path, content in files.items():
        if len(content.encode("utf-8")) >= 500 * 1024:
            raise ValueError(f"{path.name} превышает лимит отображения на GitHub")
        if path.exists() and path.read_text(encoding="utf-8") == content:
            continue
        if args.check or args.export:
            raise ValueError(f"Обновите {path.name} командой python tools/catalog.py")
        path.write_text(content, encoding="utf-8")
    primary, extra = totals(groups)
    print(f"Разделов — {len(groups)}, репозиториев — {primary + extra} "
          f"(основных — {primary}, дополнительных — {extra})")
    if args.export:
        home = re.search(r"(https://github\.com/[\w.-]+/[\w.-]+)/issues/new\?", text)
        if not home:
            raise ValueError("В README отсутствует ссылка для предложений")
        links = reference_links(text, groups, home[1])
        parts = list(messages(groups, home[1], stamp, notice, links))
        OUT.mkdir(exist_ok=True)
        for old in OUT.glob("telegram-[0-9][0-9]*.txt"):
            if re.fullmatch(r"telegram-\d+\.txt", old.name):
                old.unlink()
        for i, message in enumerate(parts, 1):
            (OUT / f"telegram-{i:02}.txt").write_bytes(message.encode("utf-8"))
        (OUT / "catalog.html").write_text(printable(groups, home[1], stamp, notice, links), encoding="utf-8")
        en_links = reference_links(en_text, english, home[1], en=True)
        page = printable(english, home[1] + "/blob/main/README.en.md", en_stamp, en_notice, en_links, en=True)
        (OUT / "catalog.en.html").write_text(page, encoding="utf-8")
        print(f"В {OUT} сохранены обе версии для печати и сообщения для Telegram ({len(parts)})")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit(str(error))
