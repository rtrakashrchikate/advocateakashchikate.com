import sys, json, re; sys.path.insert(0, '/tmp/claude-0/-home-user-advocateakashchikate-com/7870be64-34f5-5489-b1ca-04a3a327e5a9/scratchpad/p18')
from fx import *
MAP = {'default-bail-167-crpc-bnss-chargesheet-deadline': 'default-bail-bnss-section-187',
       'fir-quashing-bombay-high-court-pune': 'quash-fir-india',
       'how-should-i-reply-to-a-section-35-bnss-notice': 'practice-areas/police-notice-section-35-bnss'}
targets = {}
for k, v in json.load(open('hits.json')).items():
    base, i, slug = k.split('|'); targets[(base, int(i))] = slug
for i in (3224, 2921, 2919, 2594, 3265): targets.setdefault(('posts', i), '')
YW = r'(<a [^>]*href=")(?:https://advocateakashchikate\.com)?/yerwada-jail-mulakat-release-after-bail-pune/("[^>]*>)'
for (base, i) in sorted(targets):
    d = api(f'/wp-json/wp/v2/{base}/{i}?context=edit'); r0 = r = d['content']['raw']
    json.dump(d, open(f'{BK}/{base}-{i}-before-link.json', 'w'))
    for old, new in MAP.items():
        r = re.sub(r'href="(?:https://advocateakashchikate\.com)?/' + re.escape(old) + r'/', 'href="/' + new + '/', r)
    # Yerwada links
    r = re.sub(YW + r'Release from Yerwada jail</a>', r'\1/prisoner-release-after-bail-pune/\2Release from Yerwada jail</a>', r)
    r = re.sub(YW + r'(Yerwada [Jj]ail mulakat) and release after bail</a>',
               r'\1/yerwada-jail-mulakat-release-after-bail-pune/\2\3</a> and <a href="/prisoner-release-after-bail-pune/">release after bail</a>', r)
    if r != r0:
        o = api(f'/wp-json/wp/v2/{base}/{i}?context=edit', {'content': r})
        print(base, i, d['slug'], 'updated', o['content']['raw'] == r)
    else:
        print(base, i, d['slug'], 'NO CHANGE')
