"""Render the publication timeline from the supplied SciX metadata."""
from pathlib import Path
from itertools import groupby
import html
import json

root = Path(__file__).resolve().parents[1]
records = json.loads((root / '_assets/publications/publications.json').read_text())
escape = html.escape
lines = ['@def title = "Publications"', '@def descr = "Publications by Zhen-Bo Su on AGN variability, black hole accretion, and time-domain astronomy."', '', '# Publications', '', '[View my publication library on SciX](https://scixplorer.org/user/libraries/Pd1AA1hnT5ihR0FRALDL-w)', '', '~~~', '<div class="publication-timeline">']
for year, group in groupby(records, key=lambda row: row['year']):
    lines += [f'<section class="pub-year-group" aria-labelledby="year-{year}">', f'<h2 class="pub-year" id="year-{year}">{year}</h2>', '<div class="pub-year-list">']
    for row in group:
        authors = escape(row['authors']).replace('Su, Z.-B.', '<strong>Su, Z.-B.</strong>')
        if row['journal'] == 'arXiv':
            venue = f'arXiv preprint ({year}).'
        else:
            venue = f'<em>{escape(row["journal"])}</em>, <strong>{escape(row["volume"])}</strong>, {escape(row["pages"])} ({year}).'
        links = []
        if row['journal'] != 'arXiv':
            links.append(f'<a href="https://doi.org/{escape(row["doi"], quote=True)}">Journal</a>')
        links += [f'<a href="https://arxiv.org/abs/{escape(row["arxiv"], quote=True)}">arXiv</a>', f'<a href="https://scixplorer.org/abs/{escape(row["bibcode"], quote=True)}">SciX</a>']
        badge = '<span class="first-author-label">First author</span>' if row['authors'].startswith('Su, Z.-B.;') else ''
        lines += ['<article class="pub-item">', f'<h3 class="pub-title">{escape(row["title"])}</h3>', badge, f'<p class="pub-authors">{authors}</p>', f'<p class="pub-venue">{venue}</p>', '<p class="pub-links">' + ' · '.join(links) + '</p>', '</article>']
    lines += ['</div>', '</section>']
lines += ['</div>', '~~~', '']
(root / 'publications.md').write_text('\n'.join(lines))
print(f'Rendered {len(records)} publications in a year-by-year timeline.')
