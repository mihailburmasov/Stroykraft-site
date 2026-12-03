from pathlib import Path
from html.parser import HTMLParser

root = Path(__file__).parent / 'dist'
pages = list(root.glob('*.html'))

class Checker(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1 = 0
        self.bad = []
        self.triggers = 0
        self.forms = 0
        self.disabled_submit = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'h1':
            self.h1 += 1
        if 'data-open-form' in attrs:
            self.triggers += 1
        if tag == 'form' and 'lead-form' in attrs.get('class', ''):
            self.forms += 1
        if tag == 'button' and attrs.get('type') == 'submit' and 'disabled' in attrs:
            self.disabled_submit += 1
        for key in ('href', 'src'):
            value = attrs.get(key, '')
            if value.startswith('./') and value != './' and not (root / value[2:]).exists():
                self.bad.append(value)

for page in pages:
    parser = Checker()
    parser.feed(page.read_text(encoding='utf-8'))
    print(page.name, 'H1:', parser.h1, 'некорректные пути:', parser.bad)
    assert parser.h1 == 1 and not parser.bad
    assert parser.forms == parser.disabled_submit
    if page.name == 'index.html' or page.name in ('stroitelstvo-domov.html', 'remont-otdelka.html', 'otdelnye-raboty.html'):
        assert parser.triggers == 1 and parser.forms == 1
    if page.name == 'kontakty.html':
        assert parser.forms == 2
assert len(pages) == 6
