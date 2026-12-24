"""Maintain the index in README.md and export the same entries for sharing."""
import argparse
import re
import sys
from dataclasses import dataclass, field
from datetime import date
from html import escape
from pathlib import Path
from textwrap import dedent
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
OUT = ROOT / "export"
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


def index(groups, stamp):
    main, extra = totals(groups)
    lines = [f"**Всего репозиториев — {main + extra}** · **Разделов — {len(groups)}** · Редакция от {stamp}",
             "", "| Раздел | Основные | Дополнительные |", "| --- | ---: | ---: |"]
    for key, group in groups.items():
        n, m = counts(group)
        lines.append(f"| [{group['title']}](#{key}) | {n} | {m} |")
    lines.append(f"| **Итого** | **{main}** | **{extra}** |")
    return "\n\n" + "\n".join(lines) + "\n\n"


def plain_entry(item):
    heading = " · ".join([item.title, item.channel, *item.generations])
    return f"{heading}\n{item.description}\nhttps://github.com/{item.repo}"


def reference_links(text, groups, url):
    seen = {f"https://github.com/{entry.repo}" for group in groups.values()
            for item in group["items"] for entry in (item, *item.related)}
    links = []
    for label, target in re.findall(r"\[([^\]\n]+)\]\(([^\s)]+)\)", text):
        href = url + target if target.startswith("#") else urljoin(url + "/blob/main/", target)
        if href not in seen:
            seen.add(href)
            links.append((label, href))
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


def html_entry(item):
    repo = escape(item.repo)
    marks = "".join(f' · <small class="generation">{escape(mark)}</small>' for mark in item.generations)
    return (f'<strong>{escape(item.title)}</strong> · <small>{escape(item.channel)}</small>{marks}<br>'
            f'{escape(item.description)}<br><a href="https://github.com/{repo}">{repo}</a>')


def printable(groups, url, stamp, notice, links):
    main, extra = totals(groups)
    chunks = ['''<!doctype html><html lang="ru"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Приложения для BMW iDrive 7 и 8</title>
<style>
body{max-width:47rem;margin:auto;padding:1.2rem;color:#12253b;font:16px/1.5 system-ui,sans-serif}
a{color:#0059ac;overflow-wrap:anywhere}h1,h2{line-height:1.2}h2{margin-top:2em;break-after:avoid}
.project{display:block;padding:.8em 0;border-bottom:1px solid #d5dfe9;break-inside:avoid}
ul{padding-left:1.35rem;margin-bottom:0}li{margin-top:.7em;break-inside:avoid}
small{color:#485e76}nav{line-height:1.8}strong{font-size:1.07em}
.generation{background:#edf2f6;color:#20384e;border-radius:.25em;padding:.1em .3em}
@page{size:A4;margin:15mm}@media print{body{font-size:10pt;padding:0}nav{display:none}a{text-decoration:none}}
</style><h1>BMW iDrive 7 и 8 · Приложения</h1>''',
              f'<p>Редакция от {escape(stamp)} · <a href="{escape(url)}">Каталог на GitHub</a></p>',
              f'<p>Всего репозиториев — {main + extra}. Основных — {main}, дополнительных — {extra}. '
              'Варианты и исходники указаны под основной карточкой.</p>',
              '<p>Метки ID7 и ID8 показывают поколение iDrive по данным автора. '
              'В скобках указаны отдельные компоненты и версии.</p>',
              f'<p><small>{escape(notice)}</small></p>',
              '<p>В MGU Store откройте Settings → Add source. Введите адрес автора и проекта. '
              'Выберите Releases, Tags или ветку с указанным именем. Для USB и исходников '
              'откройте инструкцию проекта. Перед установкой проверьте совместимость.</p><nav>']
    for key, g in groups.items():
        chunks.append(f'<a href="#{key}">{escape(g["title"])} · {sum(counts(g))}</a><br>')
    chunks.append('</nav>')
    for key, g in groups.items():
        chunks.append(f'<h2 id="{key}">{escape(g["title"])}</h2>')
        for item in g["items"]:
            chunks.append('<div class="project">' + html_entry(item))
            if item.related:
                chunks.append('<ul>')
                chunks.extend('<li>' + html_entry(child) + '</li>' for child in item.related)
                chunks.append('</ul>')
            chunks.append('</div>')
    chunks.append('<h2>Ссылки и разделы каталога</h2><ul>')
    for label, href in links:
        chunks.append(f'<li>{escape(label)}<br><a href="{escape(href)}">{escape(href)}</a></li>')
    chunks.append('</ul></html>')
    return "\n".join(chunks) + "\n"


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="только проверить README")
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
    updated = text[:a] + index(groups, stamp) + text[b:]
    if updated != text:
        if args.check or args.export:
            raise ValueError("Обновите оглавление командой python tools/catalog.py")
        README.write_text(updated, encoding="utf-8")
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
