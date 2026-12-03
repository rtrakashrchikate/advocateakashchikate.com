import json, re, ssl, urllib.request

UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
CTX = ssl.create_default_context(cafile='/root/.ccr/ca-bundle.crt')
SITE = 'https://advocateakashchikate.com'
BK = '/home/user/advocateakashchikate.com/advocateakashchikate.com-audit/backups/v22-atp-articles'

REVIEWED = ('<!-- wp:paragraph -->\n<p><em>Reviewed by Adv. Akash R. Chikate (Bar Council of Maharashtra &amp; Goa, '
            'Enrolment No. MAH/4681/2020) on 3 December 2026.</em> This article is general information, '
            'not legal advice.</p>\n<!-- /wp:paragraph -->')

UNWRAP = ['scconline.com', 'niyam.ai', 'righttoinformation.wiki', 'legalrepublic.in', 'lawizard.in',
          'juniorlawyer.in', 'drishtijudiciary.com', 'livelaw.in', 'lawbeat.in', 'scribd.com',
          'taxmann.com', 'ipleaders.in']


def api(path, body=None, method=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(SITE + path, data=data, method=method or ('POST' if data else 'GET'),
                                 headers={'User-Agent': UA, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req, context=CTX, timeout=90))


def P(t):
    return '<!-- wp:paragraph -->\n<p>' + t + '</p>\n<!-- /wp:paragraph -->'


def H(html):
    return '<!-- wp:html -->\n' + html.strip() + '\n<!-- /wp:html -->'


def FAQ(q, a):
    return ('<!-- wp:heading {"level":3} -->\n<h3>' + q + '</h3>\n<!-- /wp:heading -->\n\n' + P(a))


def strip_jsonld(r):
    i = r.find('<!-- wp:html -->\n<script type="application/ld+json">')
    if i < 0:
        return r
    tail = r[i:]
    assert re.sub(r'<!-- wp:html -->\s*<script type="application/ld\+json">.*?</script>\s*<!-- /wp:html -->', '', tail, flags=re.S).strip() == '', 'non-schema content after JSON-LD'
    return r[:i].rstrip() + '\n'


def fix_links(r):
    # internal links: relative, no target/rel
    r = re.sub(r'<a href="https://advocateakashchikate\.com(/[^"]*)"[^>]*>', r'<a href="\1">', r)
    # unwrap third-party blog links, keep the anchor text
    for d in UNWRAP:
        r = re.sub(r'<a href="https?://(?:[a-z0-9-]+\.)*' + re.escape(d) + r'[^"]*"[^>]*>(.*?)</a>', r'\1', r, flags=re.S)
    return r


def rep(r, a, b):
    assert r.count(a) == 1, (a[:80], r.count(a))
    return r.replace(a, b)


def check(r):
    assert 'application/ld+json' not in r
    for d in UNWRAP:
        assert d not in r, d
    assert not re.search(r'<a [^>]*href="/[^"]*"[^>]*nofollow', r)
