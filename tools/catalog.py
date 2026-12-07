"""Maintain the index in README.md and export the same entries for sharing."""
import argparse
import re
import sys
from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
OUT = ROOT / "export"
ENTRY = re.compile(
    r"- \*\*([^\n]+?)\*\* · `([^`\n]+)`<br>\n"
    r"  ([^\n]+)<br>\n"
    r"  \[([^\]\n]+)\]\(https://github\.com/([A-Za-z0-9-]+/[\w.-]+)\)"
)
DATE = re.compile(r"Редакция от (\d{2}\.\d{2}\.\d{4})")


def between(text, key):
    left, right = f"<!-- {key} -->", f"<!-- /{key} -->"
    if text.count(left) != 1 or text.count(right) != 1 or text.index(left) > text.index(right):
        raise ValueError(f"Проверьте границы блока {key}")
    return text.index(left) + len(left), text.index(right)


def parse(text):
    a, b = between(text, "projects")
    groups, seen = {}, set()
    current = None
    for block in re.split(r"\n[ \t]*\n+", text[a:b].strip()):
        if not block.strip():
            continue
        if block.startswith('<a name='):
            # The anchor and the heading are separated by a blank line.
            anchor = re.fullmatch(r'<a name="([a-z][a-z0-9-]*)"></a>', block)
            if not anchor or anchor[1] in groups or anchor[1] in ("contents", "install"):
                raise ValueError(f"Некорректная или повторная ссылка на раздел {block}")
            current = anchor[1]
            groups[current] = {"title": "", "items": []}
        elif current and block.startswith("## ") and not groups[current]["title"]:
            groups[current]["title"] = block[3:].strip()
        elif current and (block.startswith("> ") or block == "[К разделам ↑](#contents)"):
            continue
        else:
            item = ENTRY.fullmatch(block)
            if not current or not item:
                raise ValueError(f"Проверьте формат записи {block[:100]}")
            title, channel, description, label, repo = item.groups()
            if label != repo or repo.casefold() in seen:
                raise ValueError(f"Повтор или несовпадение подписи и адреса {repo}")
            seen.add(repo.casefold())
            groups[current]["items"].append((title, channel, description, repo))
    if not groups or any(not g["title"] or not g["items"] for g in groups.values()):
        raise ValueError("Каждому разделу нужны заголовок и хотя бы одна запись")
    return groups


def index(groups, stamp):
    count = sum(len(g["items"]) for g in groups.values())
    lines = [f"**Репозиториев — {count}** · **Разделов — {len(groups)}** · Редакция от {stamp}",
             "", "| Раздел | Репозиториев |", "| --- | ---: |"]
    for key, g in groups.items():
        lines.append(f"| [{g['title']}](#{key}) | {len(g['items'])} |")
    return "\n\n" + "\n".join(lines) + "\n\n"


def messages(groups, url, stamp, notice):
    # Leave room for the shared notice and never split an entry across messages.
    limit = 4095 - len((f"BMW iDrive 7 · 999/999 · {stamp}\n{url}\n\n\n\n{notice}\n").encode("utf-16-le")) // 2
    parts = []
    body = ""
    for group in groups.values():
        heading = group["title"]
        new_heading = True
        for title, channel, desc, repo in group["items"]:
            entry = f"{title} · {channel}\n{desc}\nhttps://github.com/{repo}"
            prefix = heading + "\n\n" if new_heading else ""
            candidate = (body + "\n\n" + prefix + entry).strip()
            if len(candidate.encode("utf-16-le")) // 2 > limit:
                if body:
                    parts.append(body)
                candidate = heading + "\n\n" + entry
            body, new_heading = candidate, False
    parts.append(body)
    for i, body in enumerate(parts, 1):
        msg = f"BMW iDrive 7 · {i}/{len(parts)} · {stamp}\n{url}\n\n{body}\n\n{notice}"
        if len(msg.encode("utf-16-le")) // 2 > 4096:
            raise ValueError("Слишком длинная запись для Telegram")
        yield msg + "\n"


def printable(groups, url, stamp, notice):
    chunks = ['''<!doctype html><html lang="ru"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Приложения для BMW iDrive 7</title>
<style>
body{max-width:47rem;margin:auto;padding:1.2rem;color:#12253b;font:16px/1.5 system-ui,sans-serif}
a{color:#0059ac;overflow-wrap:anywhere}h1,h2{line-height:1.2}h2{margin-top:2em;break-after:avoid}
.project{display:block;padding:.8em 0;border-bottom:1px solid #d5dfe9;break-inside:avoid}
small{color:#485e76}nav{line-height:1.8}strong{font-size:1.07em}
@page{size:A4;margin:15mm}@media print{body{font-size:10pt;padding:0}nav{display:none}a{text-decoration:none}}
</style><h1>BMW iDrive 7 · Приложения</h1>''',
              f'<p>Редакция от {escape(stamp)} · <a href="{escape(url)}">Каталог на GitHub</a></p>',
              f'<p><small>{escape(notice)}</small></p>',
              '<p>В MGU Store откройте Settings → Add source. Введите адрес автора и проекта. '
              'Выберите Releases, Tags или ветку с указанным именем. Для USB и исходников '
              'откройте инструкцию проекта. Перед установкой проверьте совместимость.</p><nav>']
    for key, g in groups.items():
        chunks.append(f'<a href="#{key}">{escape(g["title"])} · {len(g["items"])}</a><br>')
    chunks.append('</nav>')
    for key, g in groups.items():
        chunks.append(f'<h2 id="{key}">{escape(g["title"])}</h2>')
        for item in g["items"]:
            title, channel, desc, repo = map(escape, item)
            chunks.append(f'<div class="project"><strong>{title}</strong> · <small>{channel}</small><br>'
                          f'{desc}<br><a href="https://github.com/{repo}">{repo}</a></div>')
    chunks.append('</html>')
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
    print(f"{len(groups)} разделов, {sum(len(g['items']) for g in groups.values())} репозиториев")
    if args.export:
        home = re.search(r"(https://github\.com/[\w.-]+/[\w.-]+)/issues/new\?", text)
        if not home:
            raise ValueError("В README отсутствует ссылка для предложений")
        parts = list(messages(groups, home[1], stamp, notice))
        OUT.mkdir(exist_ok=True)
        for old in OUT.glob("telegram-[0-9][0-9]*.txt"):
            if re.fullmatch(r"telegram-\d+\.txt", old.name):
                old.unlink()
        for i, message in enumerate(parts, 1):
            (OUT / f"telegram-{i:02}.txt").write_text(message, encoding="utf-8")
        (OUT / "catalog.html").write_text(printable(groups, home[1], stamp, notice), encoding="utf-8")
        print(f"В {OUT} сохранены версия для печати и сообщения для Telegram ({len(parts)})")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit(str(error))
