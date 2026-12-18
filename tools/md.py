"""Tiny Markdown-to-HTML converter for the app legal pages (docs/app-legal/*.md).

Supports what those files use: # headings, paragraphs, - and 1. lists (with wrapped lines),
| tables |, **bold**, _italic_, `code`, [links](url) and bare https:// links. Everything is
HTML-escaped first, so the output never contains markup that was not made here.
"""
import html
import re



def _label(head, k):
    """Plain-text column name for a cell, shown above it when phones stack a table into cards."""
    txt = re.sub(r"[*_`]|\[([^\]]*)\]\([^)]*\)", r"\1", head[k]) if k < len(head) else ""
    return txt.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")

def inline(text):
    t = html.escape(text, quote=True)  # quotes escaped too, so no text can break out of an href
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w/])_(.+?)_(?![\w])", r"<em>\1</em>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    links = []

    def keep(m):
        links.append(f'<a href="{m.group(2)}">{m.group(1)}</a>')
        return f"\x00{len(links) - 1}\x00"
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+|/[^)\s]*)\)", keep, t)
    t = re.sub(r"(https?://[^\s<)]+?)([.,;]?)(?=\s|$|\))", r'<a href="\1">\1</a>\2', t)
    t = re.sub(r"(?<![\w.@])([\w.+-]+@[\w-]+\.[\w.]+\w)", r'<a href="mailto:\1">\1</a>', t)
    return re.sub(r"\x00(\d+)\x00", lambda m: links[int(m.group(1))], t)


def convert(md, shift=1):
    """Returns (title, body_html). The first # heading is the title; ## becomes <h2>."""
    lines = md.splitlines()
    out, title, i = [], "", 0
    para, items, kind = [], [], None

    def flush():
        nonlocal para, items, kind
        if para:
            # a line that starts with **Label:** inside a paragraph stays on its own line
            joined = "".join((("\x01" if l.startswith("**") else " ") if n else "") + l for n, l in enumerate(para))
            out.append("<p>" + inline(joined).replace("\x01", "<br>") + "</p>")
            para = []
        if items:
            out.append(f"<{kind}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{kind}>")
            items, kind = [], None

    while i < len(lines):
        ln = lines[i].rstrip()
        s = ln.strip()
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if not s:
            flush()
        elif m:
            flush()
            level = len(m.group(1))
            if level == 1 and not title:
                title = m.group(2)
            else:
                out.append(f"<h{min(level + shift - 1, 4)}>{inline(m.group(2))}</h{min(level + shift - 1, 4)}>")
        elif s.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            head, body = rows[0], rows[1:]
            out.append('<div class="table-wrap"><table><thead><tr>' + "".join(f'<th scope="col">{inline(c)}</th>' for c in head)
                       + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f'<td data-label="{_label(head, k)}">{inline(c)}</td>' for k, c in enumerate(r)) + "</tr>" for r in body)
                       + "</tbody></table></div>")
            continue
        elif re.match(r"^([-*]|\d+\.)\s+", s) and not ln.startswith("   "):
            k = "ol" if re.match(r"^\d+\.", s) else "ul"
            if para:
                flush()
            if kind and kind != k:
                flush()
            kind = k
            items.append(re.sub(r"^([-*]|\d+\.)\s+", "", s))
        elif items and ln.startswith(" "):
            items[-1] += " " + s
        else:
            if items:
                flush()
            para.append(s)
        i += 1
    flush()
    return title, "\n".join(out)
