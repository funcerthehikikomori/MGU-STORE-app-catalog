"""Build the catalog index, iDrive views and offline exports from README.md."""
import argparse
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
            if not anchor or anchor[1] in groups or anchor[1] in ("contents", "install"):
                raise ValueError(f"Некорректная или повторная ссылка на раздел {block}")
            parent = None
            current = anchor[1]
            groups[current] = {"title": "", "items": []}
        elif current and block.startswith("## ") and not groups[current]["title"]:
            groups[current]["title"] = block[3:].strip()
        elif current and (block.startswith("> ") or block == "[К разделам ↑](#contents)"):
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


def switcher(groups, views, active=None):
    choices = {"Все": groups, **views}
    labels = []
    for label, selected in choices.items():
        caption = f"**{label} ({sum(totals(selected))})**"
        target = "README" if label == "Все" else label
        if label != (active or "Все"):
            caption = f"[{caption}]({target}.md)"
        labels.append(caption)
    return "　·　".join(labels)


def index(groups, stamp, views):
    main, extra = totals(groups)
    lines = [f"**Всего репозиториев — {main + extra}** · **Разделов — {len(groups)}** · Редакция от {stamp}",
             "", "| Раздел | Все | ID7 | ID8 |", "| --- | ---: | ---: | ---: |"]
    for key, group in groups.items():
        cells = [f"[{group['title']}](#{key})", str(sum(counts(group)))]
        for name, view in views.items():
            cells.append(f"[{sum(counts(view[key]))}]({name}.md#{key})" if key in view else "—")
        lines.append("| " + " | ".join(cells) + " |")
    totals_by_id = " | ".join(f"**{sum(totals(view))}**" for view in views.values())
    lines.extend([f"| **Итого** | **{main + extra}** | {totals_by_id} |", "",
                  f"Основных репозиториев — {main}, дополнительных — {extra}. "
                  "Числа в столбцах ID7 и ID8 открывают подборку по разделу."])
    return "\n\n" + "\n".join(lines) + "\n\n"


def markdown_entry(entry, indent=""):
    labels = " · ".join(f"`{mark}`" for mark in [entry.channel, *entry.generations])
    return (f"{indent}- **{entry.title}** · {labels}<br>\n"
            f"{indent}  {entry.description}<br>\n"
            f"{indent}  [{entry.repo}](https://github.com/{entry.repo})")


def generation_page(name, groups, views, stamp, notice):
    view = views[name]
    lines = ["<!-- Автоматическая подборка. Правьте карточки в README.md. -->", "",
             f"# BMW iDrive {name[-1]} · Приложения для MGU Store", "",
             switcher(groups, views, active=name), "",
             f"Подборка для **{name}** по данным авторов. В скобках указаны ограничения и отдельные компоненты. "
             "Проверьте комплектацию и прошивку перед установкой. Тестируйте на стоянке.", "",
             "[Как добавить источник](README.md#install) · [Как дополнить каталог](CONTRIBUTING.md)", "",
             f"> {notice}", "", '<a name="contents"></a>', "", "## Содержание", "",
             f"Репозиториев — {sum(totals(view))} · Редакция от {stamp}", ""]
    if not view:
        lines.append("Для этого поколения пока нет проектов.")
    else:
        lines.extend(["| Раздел | Репозитории |", "| --- | ---: |"])
    for key, group in view.items():
        lines.append(f"| [{group['title']}](#{key}) | {sum(counts(group))} |")
    for key, group in view.items():
        lines.extend(["", f'<a name="{key}"></a>', "", "## " + group["title"]])
        for item in group["items"]:
            lines.extend(["", markdown_entry(item)])
            for child in item.related:
                lines.extend(["", markdown_entry(child, "  ")])
        lines.extend(["", f"[К разделам ↑](#contents) · [Все поколения](README.md#{key})"])
    return "\n".join(lines) + "\n"


def plain_entry(item):
    heading = " · ".join([item.title, item.channel, *item.generations])
    return f"{heading}\n{item.description}\nhttps://github.com/{item.repo}"


def reference_links(text, groups, url):
    seen = {f"https://github.com/{entry.repo}" for group in groups.values()
            for item in group["items"] for entry in (item, *item.related)}
    links = []
    for label, target in re.findall(r"\[([^\]\n]+)\]\(([^\s)]+)\)", text):
        if re.fullmatch(r"ID[78]\.md#[\w-]+", target):
            continue  # Per-section counts are just shortcuts within the index.
        href = url + target if target.startswith("#") else urljoin(url + "/blob/main/", target)
        if href not in seen:
            seen.add(href)
            links.append((label.strip("*"), href))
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
    marks = "".join(f' · <small class="generation">{escape(mark)}</small>' for mark in item.generations)
    return (f'<{tag} data-ids="{ids}"><strong>{escape(item.title)}</strong> · '
            f'<small>{escape(item.channel)}</small>{marks}<br>'
            f'{escape(item.description)}<br><a href="https://github.com/{repo}">{repo}</a></{tag}>')


FILTER_SCRIPT = r"""<script>
const filters = document.querySelector('#filters');
const search = filters.querySelector('input');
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
    entry.hidden = !entry.dataset.ids.includes(selected.value) ||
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
  document.querySelector('output').textContent = count
    ? selected.textContent + ' · Найдено ' + count + ' из ' + entries.length
    : 'Ничего не найдено. Измените запрос или выберите «Все».';
}
buttons.forEach(button => button.addEventListener('click', () => {
  buttons.forEach(b => b.setAttribute('aria-pressed', String(b === button)));
  update();
}));
search.addEventListener('input', update);
filters.hidden = false;
update();
</script>"""


def printable(groups, url, stamp, notice, links):
    main, extra = totals(groups)
    chunks = ['''<!doctype html><html lang="ru"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Приложения для BMW iDrive 7 и 8</title>
<style>
body{max-width:47rem;margin:auto;padding:1.2rem;color:#12253b;font:16px/1.5 system-ui,sans-serif}
a{color:#0059ac;overflow-wrap:anywhere}h1,h2{line-height:1.2}h2{margin-top:2em;break-after:avoid}
.project{padding:.8em 0;border-bottom:1px solid #d5dfe9;break-inside:avoid}
[hidden]{display:none!important}nav a,output{display:block}
#filters{display:flex;gap:.4rem;flex-wrap:wrap;margin:1em 0 .4em}
button,input{font:inherit;background:white;border:1px solid #9dabc0;border-radius:.5em;padding:.6em .9em}
button{cursor:pointer;font-weight:600;color:#0059ac}
button[aria-pressed=true]{background:#0059ac;border-color:#0059ac;color:white}
input{min-width:0;flex:1 1 16em}output{font-weight:600}
.project>div[hidden]+ul{padding:0;margin:0;list-style:none}
ul{padding-left:1.35rem;margin-bottom:0}li{margin-top:.7em;break-inside:avoid}
small{color:#485e76}nav{line-height:1.8}strong{font-size:1.07em}
.generation{background:#edf2f6;color:#20384e;border-radius:.25em;padding:.1em .3em}
@page{size:A4;margin:15mm}@media print{body{font-size:10pt;padding:0}nav,#filters{display:none}a{text-decoration:none}}
</style><h1>BMW iDrive 7 и 8 · Приложения</h1>''',
              f'<p>Редакция от {escape(stamp)} · <a href="{escape(url)}">Каталог на GitHub</a></p>',
              '<div id="filters" role="group" aria-label="Поколение iDrive и поиск" hidden>'
              '<button value="" aria-pressed="true">Все</button>'
              '<button value="ID7" aria-pressed="false">ID7</button>'
              '<button value="ID8" aria-pressed="false">ID8</button>'
              '<input type="search" aria-label="Поиск" placeholder="Название, описание или автор"></div>'
              '<output aria-live="polite"></output>',
              f'<p>Всего репозиториев — {main + extra}. Основных — {main}, дополнительных — {extra}. '
              'Варианты и исходники указаны под основной карточкой.</p>',
              '<p>Метки ID7 и ID8 показывают поколение iDrive по данным автора. '
              'В скобках указаны отдельные компоненты и версии.</p>',
              f'<p><small>{escape(notice)}</small></p>',
              '<p>В MGU Store откройте Sources → Add source (в старых версиях Settings → Add source). Введите адрес автора и проекта. '
              'Выберите Releases, Tags или ветку с указанным именем. Для USB и исходников '
              'откройте инструкцию проекта. Перед установкой проверьте совместимость.</p><nav>']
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
    chunks.append('<h2>Ссылки и разделы каталога</h2><ul>')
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
    n, m = between(text, "notice")
    notice = text[n:m].strip().removeprefix("> ").strip()
    if not notice:
        raise ValueError("Отсутствует памятка для читателей")
    groups = parse(text)
    a, b = between(text, "index")
    if args.check or args.export:
        match = DATE.search(text[a:b])
        if not match:
            raise ValueError("Нет даты редакции. Запустите python tools/catalog.py")
        day, month, year = map(int, match[1].split("."))
        stamp = date(year, month, day)
    else:
        stamp = args.date or date.today()
    stamp = stamp.strftime("%d.%m.%Y")
    views = {name: for_generation(groups, name) for name in GENERATIONS}
    updated = text[:a] + index(groups, stamp, views) + text[b:]
    a, b = between(updated, "filters")
    updated = updated[:a] + "\n\n" + switcher(groups, views) + "\n\n" + updated[b:]
    files = {README: updated}
    for name in views:
        files[ROOT / f"{name}.md"] = generation_page(name, groups, views, stamp, notice)
    for path, content in files.items():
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
        print(f"В {OUT} сохранены версия для печати и сообщения для Telegram ({len(parts)})")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit(str(error))
