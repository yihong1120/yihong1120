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
    height = 51 + 23 * rows
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="{height}" role="img" aria-labelledby="title desc">',
        '<title id="title">Primary language by repository</title>',
        '<desc id="desc">' + (escape(", ".join(f"{name}: {count}" for name, count in entries)) or "No repositories") + '</desc>',
        '''<style>
    text { font: 14px -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif; fill: #f7f1df }
    .count { font-weight: 600; fill: #cbd9d1; font-variant-numeric: tabular-nums }
    @media (max-width: 550px) { text { font-size: 12px } }
  </style>''',
        f'<rect width="100%" height="{height}" rx="8" fill="#192d2e"/>',
        f'<svg x="3%" width="94%" height="{height}">',
    ]
    start = 0
    for index, (name, count) in enumerate(entries):
        color = "#94a3a2" if name == "Unclassified" else COLORS[index] if index < len(COLORS) else "#eae2d0"
        x = 100 * start / total
        width = 100 * count / total
        parts.append(f'<rect x="{x:.5f}%" y="15" width="{width:.5f}%" height="12" fill="{color}"/>')
        if total <= 85:
            for slot in range(start + 1, start + count):
                tick = 100 * slot / total
                parts.append(f'<line x1="{tick:.5f}%" x2="{tick:.5f}%" y1="15" y2="27" stroke="#192d2e"/>')
        if start:
            parts.append(f'<line x1="{x:.5f}%" x2="{x:.5f}%" y1="15" y2="27" stroke="#192d2e" stroke-width="2"/>')
        start += count

        col, row = divmod(index, rows)
        baseline = 51 + 23 * row
        parts.extend([
            f'<svg x="{53 * col}%" y="{baseline - 18}" width="47%" height="22">',
            f'<circle cx="4" cy="13" r="3.5" fill="{color}"/>',
            f'<svg x="15" width="77%" height="22"><text y="18">{escape(name)}</text></svg>',
            f'<text x="100%" y="18" text-anchor="end" class="count">{count}</text></svg>',
        ])
    if not total:
        parts.append('<text y="48">No public repositories</text>')
    parts.append('</svg></svg>')
    OUTPUT.write_text("\n".join(parts) + "\n", encoding="utf-8")
