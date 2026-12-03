from pathlib import Path
from html.parser import HTMLParser

root = Path(__file__).parent / 'dist'
pages = list(root.glob('*.html'))

class Checker(HTMLParser):
    def __init__(self):
        super().__init__()
        self.h1 = 0
        self.bad = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'h1':
            self.h1 += 1
        for key in ('href', 'src'):
            value = attrs.get(key, '')
            if value.startswith('./') and value != './' and not (root / value[2:]).exists():
                self.bad.append(value)

for page in pages:
    parser = Checker()
    parser.feed(page.read_text(encoding='utf-8'))
    print(page.name, 'H1:', parser.h1, 'некорректные пути:', parser.bad)
    assert parser.h1 == 1 and not parser.bad
assert len(pages) == 5
