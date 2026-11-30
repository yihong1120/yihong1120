"""Draw a proportional language strip from GitHub's primary language per repository."""

from math import ceil
from pathlib import Path
from xml.sax.saxutils import escape

OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "language-mix.svg"
COLORS = ("#a1dac3", "#f98e6a", "#eec774", "#86b9dc", "#b8a3c9", "#d5d7ac")


def write_language_mix(languages):
    ranked = [(name, count) for name, count in languages if name is not None]
    entries = ranked[:6]
    if len(ranked) > 6:
        entries.append(("Other", sum(count for _, count in ranked[6:])))
    entries.extend(("Unclassified", count) for name, count in languages if name is None)

    total = sum(count for _, count in entries)
    rows = max(1, ceil(len(entries) / 2))
    height = 88 + 32 * rows
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{height * 1.5:g}" viewBox="0 0 640 {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">Primary language by repository</title>',
        '<desc id="desc">' + (escape(", ".join(f"{name}: {count}" for name, count in entries)) or "No repositories") + '</desc>',
        f'<rect width="640" height="{height}" rx="8" fill="#192d2e"/>',
        '<g font-family="Arial, Helvetica, sans-serif" font-size="22" fill="#f7f1df">',
    ]
    start = 0
    for index, (name, count) in enumerate(entries):
        color = "#94a3a2" if name == "Unclassified" else COLORS[index] if index < len(COLORS) else "#eae2d0"
        x = 22 + 596 * start / total
        width = 596 * count / total
        parts.append(f'<rect x="{x:.2f}" y="19" width="{width:.2f}" height="32" fill="{color}"/>')
        if total <= 85:
            for slot in range(start + 1, start + count):
                tick = 22 + 596 * slot / total
                parts.append(f'<path d="M{tick:.2f} 19v32" stroke="#192d2e" stroke-width="1.5"/>')
        if start:
            parts.append(f'<path d="M{x:.2f} 19v32" stroke="#192d2e" stroke-width="3"/>')
        start += count

        col, row = divmod(index, rows)
        left, baseline = 22 + col * 311, 87 + row * 32
        fit = ' textLength="195" lengthAdjust="spacingAndGlyphs"' if len(name) >= 19 else ''
        parts.extend([
            f'<circle cx="{left + 5}" cy="{baseline - 6}" r="5" fill="{color}"/>',
            f'<text x="{left + 20}" y="{baseline}"{fit}>{escape(name)}</text>',
            f'<text x="{left + 274}" y="{baseline}" text-anchor="end" font-weight="700">{count}</text>',
        ])
    if not total:
        parts.append('<text x="22" y="75">No public repositories</text>')
    parts.append('</g></svg>')
    OUTPUT.write_text("\n".join(parts) + "\n", encoding="utf-8")
