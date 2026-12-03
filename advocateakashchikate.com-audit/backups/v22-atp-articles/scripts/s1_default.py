import sys, json; sys.path.insert(0, '/tmp/claude-0/-home-user-advocateakashchikate-com/7870be64-34f5-5489-b1ca-04a3a327e5a9/scratchpad/p18')
from fx import *
d = json.load(open(BK + '/posts-3295.json')); r = d['content']['raw']
r = strip_jsonld(r); r = fix_links(r)
# self-link to the page being retired -> practice page
r = rep(r, '<a href="/default-bail-167-crpc-bnss-chargesheet-deadline/">', '<a href="/practice-areas/default-bail-undertrial-release/">')
r = r.rstrip() + '\n\n' + P('See also: <a href="/practice-areas/default-bail-undertrial-release/">default bail and undertrial release</a>, <a href="/practice-areas/bail-application/">regular bail applications</a> and <a href="/mr-default-bail-bnss-chargesheet-deadline/">this topic in Marathi</a>.') + '\n\n' + REVIEWED + '\n'
check(r)
fk = 'default bail bnss section 187, default bail, default bail chargesheet deadline, statutory bail'
o = api('/wp-json/wp/v2/posts/3295?context=edit', {'content': r, 'meta': {'rank_math_focus_keyword': fk}})
print('3295 saved', o['content']['raw'] == r)
o = api('/wp-json/wp/v2/posts/2605?context=edit', {'status': 'draft'}); print('2605', o['status'])
