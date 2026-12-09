"""Build static legal pages from Markdown. Run with --effective-date YYYY-MM-DD."""
from pathlib import Path
import argparse, datetime, html
import markdown

parser = argparse.ArgumentParser()
parser.add_argument('--effective-date', required=True, type=datetime.date.fromisoformat)
args = parser.parse_args()
root = Path(__file__).resolve().parent
base = 'https://alex-odinson12.github.io/legal/essaycheck/ios/'
# English only for now. A new language adds a folder under source/ and an entry here; existing
# paths do not change.
for lang in ('en',):
    date = args.effective_date.isoformat()
    label = {'en': {'privacy': 'Privacy Policy', 'terms': 'Terms of Use', 'support': 'Support'}}[lang]
    for kind in ('privacy', 'terms', 'support'):
        source = (root/'source'/lang/f'{kind}.md').read_text(encoding='utf-8')
        assert source.startswith('# ') and source.count('{{EFFECTIVE_DATE}}') == 1
        assert '—' not in source, f'em dash in {lang}/{kind}.md'
        lines = source.replace('{{EFFECTIVE_DATE}}', date).splitlines()
        title = lines[0][2:]
        body = markdown.markdown('\n'.join(lines[2:]), extensions=['sane_lists', 'tables'])
        output = root/lang/kind/'index.html'
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'none'; object-src 'none'; base-uri 'self'">
<title>{html.escape(title)}</title>
<link rel="canonical" href="{base}{lang}/{kind}/">
<link rel="stylesheet" href="../../../../style.css">
<link rel="stylesheet" href="../../style.css">
</head>
<body>
<header><p class="brand">EssayCheck · iPhone</p><h1>{html.escape(label[kind])}</h1></header>
<main>{body}</main>
<footer><nav aria-label="Legal documents"><a href="../privacy/">{label['privacy']}</a> · <a href="../terms/">{label['terms']}</a> · <a href="../support/">{label['support']}</a></nav>
<p><a href="mailto:quicklysearch.bot@gmail.com">quicklysearch.bot@gmail.com</a></p></footer>
</body>
</html>
''', encoding='utf-8')
print('Built three pages; no publication performed.')
