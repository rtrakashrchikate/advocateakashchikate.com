import sys, json, re; sys.path.insert(0, '/tmp/claude-0/-home-user-advocateakashchikate-com/7870be64-34f5-5489-b1ca-04a3a327e5a9/scratchpad/p18')
from fx import *
n = json.load(open(BK + '/posts-3280.json'))['content']['raw']
i = n.index('<h3>How to verify it is genuine</h3>'); i = n.rfind('<!-- wp:heading', 0, i)
j = n.index('<h2>When does anticipatory bail'); j = n.rfind('<!-- wp:heading', 0, j)
chunk = n[i:j]
chunk = re.sub(r'<!-- /?wp:[^>]*-->\n?', '', chunk)
chunk = chunk.replace(' class="wp-block-list"', '')
chunk = fix_links(chunk)
chunk = chunk.replace('We read the FIR, notice or remand order in full before any advice is given.', 'The FIR, notice or remand order should be read in full before any advice is given.')
chunk = re.sub(r'\n{2,}', '\n', chunk).strip()
# heading levels: the moved block's H3s sit under H2s already; first heading is an H3 -> make it H2
chunk = chunk.replace('<h3>How to verify it is genuine</h3>', '<h2>How to verify the notice is genuine</h2>', 1)
chunk = chunk.replace('<h3>The document-first tip: read the notice and FIR together</h3>', '<h3>Read the notice and the FIR together</h3>', 1)
chunk = chunk.replace('<h2>What should a written reply contain, and what should you leave out?</h2>', '<h2>How to reply to a Section 35 BNSS notice</h2>', 1)
for d in UNWRAP: assert d not in chunk, d
d = json.load(open(BK + '/old-police-notice-section-35-bnss.json'))[0]; r = d['content']['raw']
r = rep(r, '<h2>Can I be arrested after appearing?</h2>', chunk + '\n\n<h2>Can I be arrested after appearing?</h2>')
r = rep(r, '<p><em>This page explains the law in general terms.', '<p><em>Reviewed by Adv. Akash R. Chikate (Bar Council of Maharashtra &amp; Goa, Enrolment No. MAH/4681/2020) on 3 December 2026.</em></p>\n<p><em>This page explains the law in general terms.')
print('p balance', len(re.findall(r'<p[ >]', r)), r.count('</p>'), '| words', len(re.sub(r'<[^>]+>', ' ', r).split()))
T = 'Section 35 BNSS (41A) Notice: What to Do and How to Reply'
D = 'Received a Section 35(3) BNSS (old 41A CrPC) notice from Pune police? What it means, how to verify it, how to reply or ask for a new date, and what to carry.'
print(len(T), len(D))
fk = 'section 35 bnss, 41a notice, police notice, 35 3 bnss notice, how to reply to section 35 bnss notice'
o = api('/wp-json/wp/v2/practice_area/2906?context=edit', {'content': r, 'meta': {'rank_math_title': T, 'rank_math_description': D, 'rank_math_focus_keyword': fk}})
print('2906 saved', o['content']['raw'] == r)
o = api('/wp-json/wp/v2/posts/3280?context=edit', {'status': 'draft'}); print('3280', o['status'])
