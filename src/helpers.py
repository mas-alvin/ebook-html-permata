"""Reusable HTML component builders for BUKU AJAR HTML PERMATA."""

import html
import os
import re

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

_PHP_KW = {
    "if", "else", "elseif", "switch", "case", "default", "break", "continue",
    "for", "foreach", "while", "do", "as", "function", "fn", "return", "echo",
    "print", "exit", "die", "isset", "empty", "unset", "try", "catch", "finally",
    "throw", "new", "class", "public", "private", "protected", "const", "define",
    "global", "static", "include", "include_once", "require", "require_once",
    "use", "namespace", "array", "match", "true", "false", "null", "and", "or", "xor",
}

_PHP_TOKEN_RE = re.compile(
    r"(<\?php(?=\s|$)|<\?=|\?>)"
    r"|(/\*[\s\S]*?\*/)"
    r"|((?://|#)[^\n]*)"
    r"|(\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')"
    r"|(\$[a-zA-Z_][a-zA-Z0-9_]*)"
    r"|(\b[a-zA-Z_][a-zA-Z0-9_]*\b)"
    r"|(\b\d+(?:\.\d+)?\b)"
)

_CSS_TOKEN_RE = re.compile(
    r"(/\*[\s\S]*?\*/)"
    r"|(\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')"
    r"|(@[a-zA-Z-]+)"
    r"|(\b[a-zA-Z-]+(?=\s*:))"
    r"|(#[0-9a-fA-F]{3,8}\b|\b\d+(?:\.\d+)?(?:px|rem|em|%|pt|fr|vh|vw|s)?\b)"
    r"|([.#]?[a-zA-Z_-][a-zA-Z0-9_-]*)"
)

_JS_KW = {
    "const", "let", "var", "function", "return", "async", "await", "if", "else",
    "for", "while", "try", "catch", "finally", "throw", "new", "true", "false",
    "null", "undefined", "alert",
}

_JS_TOKEN_RE = re.compile(
    r"(/\*[\s\S]*?\*/|//[^\n]*)"
    r"|(\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)"
    r"|(\b[a-zA-Z_$][a-zA-Z0-9_$]*\b)"
    r"|(\b\d+(?:\.\d+)?\b)"
)


def _span(cls: str, text: str) -> str:
    return f'<span class="{cls}">{html.escape(text)}</span>'


def _highlight_tokens(text: str, regex: re.Pattern, classify) -> str:
    out = []
    pos = 0
    for m in regex.finditer(text):
        if m.start() > pos:
            out.append(html.escape(text[pos:m.start()]))
        out.append(classify(m))
        pos = m.end()
    if pos < len(text):
        out.append(html.escape(text[pos:]))
    return "".join(out)


def _highlight_php(chunk: str) -> str:
    def classify(m):
        if m.group(1):
            return _span("syn-tag", m.group(1))
        if m.group(2) or m.group(3):
            return _span("syn-com", m.group(0))
        if m.group(4):
            return _span("syn-str", m.group(4))
        if m.group(5):
            return _span("syn-var", m.group(5))
        if m.group(6):
            w = m.group(6)
            return _span("syn-kw", w) if w.lower() in _PHP_KW else html.escape(w)
        if m.group(7):
            return _span("syn-num", m.group(7))
        return html.escape(m.group(0))

    return _highlight_tokens(chunk, _PHP_TOKEN_RE, classify)


def _highlight_css(chunk: str) -> str:
    def classify(m):
        if m.group(1):
            return _span("syn-com", m.group(1))
        if m.group(2):
            return _span("syn-str", m.group(2))
        if m.group(3):
            return _span("syn-kw", m.group(3))
        if m.group(4):
            return _span("syn-var", m.group(4))
        if m.group(5):
            return _span("syn-num", m.group(5))
        if m.group(6):
            tok = m.group(6)
            if tok.startswith(".") or tok.startswith("#") or tok in {
                "body", "nav", "a", "h1", "h2", "h3", "p", "div", "header",
                "footer", "ul", "li", "main", "section", "article", "aside", "from", "to"
            }:
                return _span("syn-kw", tok)
            return html.escape(tok)
        return html.escape(m.group(0))

    return _highlight_tokens(chunk, _CSS_TOKEN_RE, classify)


def _highlight_js(chunk: str) -> str:
    def classify(m):
        if m.group(1):
            return _span("syn-com", m.group(1))
        if m.group(2):
            return _span("syn-str", m.group(2))
        if m.group(3):
            w = m.group(3)
            return _span("syn-kw", w) if w in _JS_KW else html.escape(w)
        if m.group(4):
            return _span("syn-num", m.group(4))
        return html.escape(m.group(0))

    return _highlight_tokens(chunk, _JS_TOKEN_RE, classify)


def _highlight_html_attrs(attrs_text: str) -> str:
    # Support paired attributes (name="val") and boolean attributes (required, controls, disabled)
    attr_re = re.compile(
        r"(\x00PHP\d+\x00)"
        r"|([a-zA-Z_:][-a-zA-Z0-9_:.]*)(\s*=\s*)(\"[^\"]*\"|'[^']*')"
        r"|(\b(?:required|controls|disabled|allowfullscreen|selected|checked|download|hidden|multiple)\b)"
    )
    php_marker_re = re.compile(r"(\x00PHP\d+\x00)")
    out = []
    pos = 0
    for m in attr_re.finditer(attrs_text):
        if m.start() > pos:
            out.append(html.escape(attrs_text[pos:m.start()]))
        if m.group(1):
            out.append(m.group(1))
        elif m.group(2):
            name, eq, val = m.group(2), m.group(3), m.group(4)
            out.append(_span("syn-var", name))
            out.append(html.escape(eq))
            val_parts = []
            for vp in php_marker_re.split(val):
                if not vp:
                    continue
                if php_marker_re.fullmatch(vp):
                    val_parts.append(vp)
                else:
                    val_parts.append(_span("syn-str", vp))
            out.append("".join(val_parts))
        elif m.group(5):
            out.append(_span("syn-var", m.group(5)))
        pos = m.end()
    if pos < len(attrs_text):
        out.append(html.escape(attrs_text[pos:]))
    return "".join(out)


def _highlight_html_with_php_placeholders(text: str) -> str:
    tag_or_block_re = re.compile(
        r"(<!--[\s\S]*?-->)"
        r"|(<!DOCTYPE[^>]*>)"
        r"|(<script\b[^>]*>)([\s\S]*?)(</script>)"
        r"|(<style\b[^>]*>)([\s\S]*?)(</style>)"
        r"|(<(/?)([a-zA-Z][a-zA-Z0-9:-]*)((?:\s+[^<>]*?)?)(/?)>)",
        re.IGNORECASE,
    )
    out = []
    pos = 0
    for m in tag_or_block_re.finditer(text):
        if m.start() > pos:
            out.append(html.escape(text[pos:m.start()]))
        if m.group(1):
            out.append(_span("syn-com", m.group(1)))
        elif m.group(2):
            out.append(_span("syn-tag", m.group(2)))
        elif m.group(3):
            out.append(_highlight_html_with_php_placeholders(m.group(3)))
            out.append(_highlight_js(m.group(4)))
            out.append(_highlight_html_with_php_placeholders(m.group(5)))
        elif m.group(6):
            out.append(_highlight_html_with_php_placeholders(m.group(6)))
            out.append(_highlight_css(m.group(7)))
            out.append(_highlight_html_with_php_placeholders(m.group(8)))
        else:
            slash_open, tag_name, attrs, slash_close = m.group(10), m.group(11), m.group(12), m.group(13)
            out.append(html.escape("<" + slash_open))
            out.append(_span("syn-kw", tag_name))
            if attrs:
                out.append(_highlight_html_attrs(attrs))
            out.append(html.escape(slash_close + ">"))
        pos = m.end()
    if pos < len(text):
        out.append(html.escape(text[pos:]))
    return "".join(out)


def highlight_code(code: str, label: str = "") -> str:
    """Apply clean light-theme syntax coloring preserving exact characters."""
    src = code.strip()
    if label.startswith("CSS:"):
        return _highlight_css(src)

    php_blocks: list[str] = []
    php_split_re = re.compile(r"<\?(?:php(?=\s|$)|=)[\s\S]*?(?:\?>|$)")

    def _stash_php(m):
        idx = len(php_blocks)
        php_blocks.append(_highlight_php(m.group(0)))
        return f"\x00PHP{idx}\x00"

    masked = php_split_re.sub(_stash_php, src)
    highlighted = _highlight_html_with_php_placeholders(masked)
    for idx, php_html in enumerate(php_blocks):
        highlighted = highlighted.replace(f"\x00PHP{idx}\x00", php_html)
    return highlighted


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def chapter_open(num: int, title: str, intro_paragraphs: list[str]) -> str:
    toc_id = f"bab-{num}"
    badge_src = "../assets/original/badge_stack.png"
    intro_html = "\n".join(f"<p>{p}</p>" for p in intro_paragraphs)
    return f"""
<section class="chapter" id="{toc_id}">
  <div class="chapter-opener" data-toc="{toc_id}">
    <div class="bab-badge">
      <img src="{badge_src}" alt="BAB {num}">
      <div class="bab-badge-text">BAB {num}</div>
    </div>
    <h1 class="chapter-title">{title}</h1>
  </div>
  {intro_html}
"""


def chapter_close() -> str:
    return "</section>\n"


def sec(sec_id: str, title: str) -> str:
    return f'<h2 id="{sec_id}" data-toc="{sec_id}">{title}</h2>\n'


def def_alinea(paragraphs: list[str]) -> str:
    """Render clear prose paragraph (alinea) definitions without bold or cards."""
    for p in paragraphs:
        if "<b>" in p or "<strong>" in p:
            raise ValueError(f"Definition must not contain bold tags: {p[:80]}")
    return "\n".join(f'<p class="def-alinea">{p}</p>' for p in paragraphs) + "\n"


def callout(kind: str, title: str, body_html: str) -> str:
    return f"""<div class="callout callout-{kind}">
  <div class="callout-title">{title}</div>
  {body_html if body_html.lstrip().startswith("<p") or body_html.lstrip().startswith("<ul") or body_html.lstrip().startswith("<ol") else f"<p>{body_html}</p>"}
</div>\n"""


def code_box(label: str, code: str, output_note: str = "", allow_break: bool = False) -> str:
    cls = "code-wrap allow-break" if allow_break else "code-wrap"
    out_html = f'<div class="output-note"><b>Keluaran / Penjelasan:</b> {output_note}</div>' if output_note else ""
    return f"""<div class="{cls}">
  <div class="code-caption">{label}</div>
  <pre class="code-block">{highlight_code(code, label)}</pre>
  {out_html}
</div>\n"""


def term_box(label: str, cmd: str, output_note: str = "") -> str:
    out_html = f'<div class="output-note"><b>Catatan:</b> {output_note}</div>' if output_note else ""
    return f"""<div class="code-wrap">
  <div class="code-caption">{label}</div>
  <pre class="term-block">{html.escape(cmd.strip())}</pre>
  {out_html}
</div>\n"""


def table_box(headers: list[str], rows: list[list[str]], col_widths: list[str] | None = None) -> str:
    ths = []
    for i, h in enumerate(headers):
        w = f' style="width:{col_widths[i]}"' if col_widths and i < len(col_widths) else ""
        ths.append(f"<th{w}>{h}</th>")
    trs = []
    for row in rows:
        tds = "".join(f"<td>{cell}</td>" for cell in row)
        trs.append(f"<tr>{tds}</tr>")
    return f"""<table class="book-table">
  <thead><tr>{''.join(ths)}</tr></thead>
  <tbody>{''.join(trs)}</tbody>
</table>\n"""


def orig_fig(filename: str, caption: str, from_screenshots: bool = False, max_h: str = "") -> str:
    folder = "screenshots" if from_screenshots else "original"
    style = f' style="max-height:{max_h}"' if max_h else ""
    return f"""<div class="figure-block">
  <img class="orig-img" src="../assets/{folder}/{filename}" alt="{html.escape(caption)}"{style}>
  <div class="figure-caption">{caption}</div>
</div>\n"""


def illus_fig(filename: str, caption: str, max_h: str = "") -> str:
    style = f' style="max-height:{max_h}"' if max_h else ""
    return f"""<div class="figure-block">
  <img class="illus-img" src="../assets/illustrations/{filename}" alt="{html.escape(caption)}"{style}>
  <div class="figure-caption">{caption}</div>
</div>\n"""


def ss_fig(filename: str, caption: str, max_h: str = "") -> str:
    style = f' style="max-height:{max_h}"' if max_h else ""
    return f"""<div class="figure-block">
  <img class="ss-img" src="../assets/screenshots/{filename}" alt="{html.escape(caption)}"{style}>
  <div class="figure-caption">{caption}</div>
</div>\n"""


def diag_fig(title: str, body_html: str, caption: str) -> str:
    return f"""<div class="figure-block">
  <div class="diagram-card">
    <div class="diagram-hdr">{title}</div>
    <div class="diagram-body">
      {body_html}
    </div>
  </div>
  <div class="figure-caption">{caption}</div>
</div>\n"""


def ringkasan_bab(num: int, points: list[str]) -> str:
    toc_id = f"ringkasan-{num}"
    items = "\n".join(f"<li>{p}</li>" for p in points)
    return f"""<h3 class="summary-heading" id="{toc_id}" data-toc="{toc_id}">Ringkasan Bab {num}</h3>
<ol>
{items}
</ol>\n"""


def latihan_bab(num: int, items: list[str], mini_project: str = "") -> str:
    toc_id = f"latihan-{num}"
    lis = "\n".join(f"<li>{it}</li>" for it in items)
    mp_html = (
        f'<div class="callout callout-tip"><div class="callout-title">Mini Project / Tantangan Bab {num}</div>'
        f'<p>{mini_project}</p></div>\n'
        if mini_project
        else ""
    )
    return f"""<div style="break-inside: avoid;">
<h3 class="exercise-heading" id="{toc_id}" data-toc="{toc_id}">Latihan &amp; Mini Project</h3>
<ol>
{lis}
</ol>
{mp_html}</div>\n"""


def glossary_az(entries: list[tuple[str, str]]) -> str:
    groups: dict[str, list[tuple[str, str]]] = {}
    for term, desc in sorted(entries, key=lambda x: re.sub(r"[^a-zA-Z]", "", x[0]).upper()):
        m = re.search(r"[A-Za-z]", term)
        letter = m.group(0).upper() if m else "#"
        groups.setdefault(letter, []).append((term, desc))
    out = []
    for letter in sorted(groups.keys()):
        items = "\n".join(
            f'  <div class="glossary-entry"><b>{term}:</b> {desc}</div>'
            for term, desc in groups[letter]
        )
        out.append(f'<div class="glossary-group">\n  <div class="glossary-letter">{letter}</div>\n{items}\n</div>')
    return "\n".join(out) + "\n"
