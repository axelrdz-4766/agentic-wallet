"""Small original SVG illustrations, drawn from the store's fixed catalog only."""

from base64 import b64encode
from html import escape
from textwrap import wrap

PALETTE = [
    ("#1f3151", "#ffac69"),
    ("#113d3d", "#ffcf77"),
    ("#833743", "#ffdbb0"),
    ("#234367", "#98e2e9"),
    ("#483663", "#e7b8f1"),
    ("#275440", "#dbeb91"),
    ("#312a51", "#ffcb85"),
    ("#843758", "#ffdbbf"),
    ("#244556", "#ffd276"),
    ("#254545", "#bde5ce"),
]


def book(name, ink, accent, n):
    title = "".join(
        f'<text x="117" y="{61 + i * 19}" text-anchor="middle">{escape(line)}</text>'
        for i, line in enumerate(wrap(name, 15))
    )
    rays = "".join(f'<path d="M0 -26v-8" transform="rotate({i * 15})"/>' for i in range(24))
    emblem = [
        '<path d="M-22 16V-3L0-22 22-3V16ZM-6 16V0H6V16"/>',
        '<circle r="15" cx="-4" cy="-4"/><path d="M7 7L22 22"/><circle r="4" cx="-4" cy="-4"/>',
        '<circle r="21"/><ellipse rx="10" ry="21"/><path d="M-21 0H21M0-21V21"/>',
        '<path d="M-22 0H22Q19 19 0 19T-22 0M-6-5Q-12-12-6-20M6-5Q0-12 6-20"/>',
        '<circle r="14"/><ellipse rx="25" ry="6" transform="rotate(-35)"/>',
        '<path d="M-19 19Q-24-17 19-20Q23 22-19 19L7-9"/>',
        '<path d="M-9 21L-4-13H4L9 21ZM-5-16L0-22 5-16M10-12L22-8M-10-12L-22-8"/>',
        '<path d="M-21-14H21V15H-21ZM-21-14L0 4 21-14"/>',
        '<path d="M-20 18V-6H-8V18M-8-6V-21H7V18M7-11H20V18H-20"/>',
        '<path d="M-22 12L-4-15 13 12ZM5-2L12-10 23 12H12"/>',
    ][n]
    return f"""<rect x="32" y="28" width="159" height="212" rx="6" fill="{ink}"/>
    <rect x="37" y="33" width="151" height="204" rx="4" fill="#f9ecd6"/>
    <rect x="32" y="21" width="159" height="210" rx="5" fill="{ink}"/>
    <path d="M39 22v208" stroke="white" opacity=".17" stroke-width="4"/>
    <path d="M46 23v205" stroke="black" opacity=".24" stroke-width="4"/>
    <g fill="#fff4da" font-family="Georgia,serif" font-size="16" font-weight="bold">{title}</g>
    <g transform="translate(117 148)" fill="none" stroke="{accent}" stroke-width="2">{rays}{emblem}</g>
    <text x="117" y="212" font-family="sans-serif" letter-spacing="2" font-size="8" fill="{accent}" text-anchor="middle">OCTOPUS</text>"""


def keyboard(ink, accent, sku):
    cols = 14 if sku in {"faro-100", "pixel-96"} else 11
    rows = 5 if sku.endswith("60") else 6
    keys = []
    for row in range(rows):
        for col in range(cols):
            if row == rows - 1 and 3 < col < 8:
                continue
            color = (
                accent
                if (row, col) in {(0, 0), (2, cols - 1), (rows - 1, 3)}
                else "#f2eee8"
                if col % 5
                else "#bdcbd4"
            )
            keys.append(
                f'<rect x="{col * 15}" y="{row * 16}" width="{73 if row == rows - 1 and col == 3 else 13}" height="13" fill="{color}" rx="2"/>'
            )
    return f"""<g transform="translate(10 65) scale({200 / (cols * 15 + 12)})">
    <rect y="7" width="{cols * 15 + 12}" height="{rows * 16 + 12}" rx="9" fill="#101929"/>
    <rect width="{cols * 15 + 12}" height="{rows * 16 + 12}" rx="9" fill="{ink}"/>
    <g transform="translate(7 7)">{"".join(keys)}</g></g>"""


def mouse(ink, accent):
    return f"""<defs><linearGradient id="shell"><stop stop-color="{ink}"/><stop offset=".35" stop-color="{accent}"/>
    <stop offset="1" stop-color="{ink}"/></linearGradient></defs>
    <path fill="url(#shell)" stroke="{ink}" stroke-width="4" d="M110 26C50 26 57 83 50 145Q39 226 110 229Q181 226 170 145C163 83 170 26 110 26Z"/>
    <path d="M110 26V107M55 114Q110 100 165 114" fill="none" stroke="{ink}" stroke-width="3"/>
    <rect x="101" y="57" width="18" height="39" rx="9" fill="{ink}"/>
    <path d="M110 65v23M100 178l10 9 10-9" stroke="white" stroke-width="3" fill="none"/>"""


def illustrations(catalog):
    sources = {}
    for i, (sku, item) in enumerate(catalog.items()):
        ink, accent = PALETTE[i % 10]
        if item.categoria == "libros":
            body = book(item.nombre, ink, accent, i % 10)
        elif item.categoria == "teclados":
            body = keyboard(ink, accent, sku)
        else:
            body = mouse(ink, accent)
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 260">{body}</svg>'
        sources[sku] = "data:image/svg+xml;base64," + b64encode(svg.encode()).decode()
    return sources
