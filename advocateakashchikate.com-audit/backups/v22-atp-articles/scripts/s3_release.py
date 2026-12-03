import sys, json; sys.path.insert(0, '/tmp/claude-0/-home-user-advocateakashchikate-com/7870be64-34f5-5489-b1ca-04a3a327e5a9/scratchpad/p18')
from fx import *
# ---- 3290: the release-after-bail page
d = json.load(open(BK + '/posts-3290.json')); r = d['content']['raw']
r = strip_jsonld(r); r = fix_links(r)
r = rep(r, '<a href="/yerwada-jail-mulakat-release-after-bail-pune/">prepares the release order</a>',
        'prepares the release order (Section 487 BNSS, old Section 442 CrPC, requires the court to issue it once the bond is executed)')
r = rep(r, " Some guidance on Yerwada release procedure mentions that if release hasn't occurred within seven days of bail, the jail should inform the District Legal Services Authority. Ask your advocate to confirm the source and exact terms of this direction. It's a useful marker, though you shouldn't wait seven days to start asking.</p>",
        "</p>\n<!-- /wp:paragraph -->\n\n" + H('''<h3>What the Supreme Court has said about delays</h3>
<p>In <em>In Re: Policy Strategy for Grant of Bail</em> (order dated 31 January 2023), the Supreme Court gave directions to stop delays in release:</p>
<ul>
<li>The court granting bail emails a soft copy of the order to the jail Superintendent for the prisoner.</li>
<li>If the person is not released within 7 days of bail, the jail must inform the Secretary of the District Legal Services Authority (DLSA).</li>
<li>If bail bonds are not furnished within one month, the court may itself consider changing the conditions.</li>
<li>Courts may avoid insisting on a local surety where that causes delay.</li>
</ul>
<p>These are useful markers, but you should not wait seven days to start asking.</p>''') + "\n\n<!-- wp:paragraph -->\n<p>")
# drop an empty paragraph pair that the split above may create
r = r.replace('<!-- wp:paragraph -->\n<p></p>\n<!-- /wp:paragraph -->', '')
r = rep(r, 'In suitable cases, the court may allow release on a personal bond or a cash deposit without an immediate surety',
        'In suitable cases, the court may allow release on a personal bond or a cash deposit (Section 490 BNSS, old Section 445 CrPC) without an immediate surety')
r = r.rstrip() + '\n\n' + '\n\n'.join([
  FAQ('Jail se release kaise hota hai after bail?', 'The bail bond and surety are filed and accepted in court. The court then sends a release order to the jail. The jail checks that the person is not needed in another case, and then releases them.'),
  FAQ('Bail mil gayi, phir bhi release kyon nahi hua?', 'Common reasons are a pending surety verification, missing documents, or custody in another case. A release order reaching the jail late can also push release to the next day. If release does not happen within 7 days, the jail must inform the District Legal Services Authority.'),
]) + '\n\n' + P('For jail visits, see <a href="/yerwada-jail-mulakat-release-after-bail-pune/">Yerwada jail mulakat and e-Mulakat</a>. For surety papers, see <a href="/bail-bond-surety-documents-pune/">bail bond and surety documents in Pune</a>.') + '\n\n' + REVIEWED + '\n'
check(r)
fk = 'prisoner release after bail pune, yerwada jail release after bail, jail se release kaise hota hai, release order after bail'
o = api('/wp-json/wp/v2/posts/3290?context=edit', {'content': r, 'meta': {'rank_math_focus_keyword': fk}})
print('3290 saved', o['content']['raw'] == r)
# ---- 3050: Yerwada page keeps mulakat only
y = json.load(open(BK + '/old-yerwada-jail-mulakat-release-after-bail-pune.json'))[0]; yr = y['content']['raw']
yr = rep(yr, ' After bail is granted, the person is released only when the bail bond and surety are accepted by the court and a release order reaches the jail.',
         ' For release after bail, see <a href="/prisoner-release-after-bail-pune/">prisoner release after bail in Pune</a>.')
i = yr.index('<h2>Release after bail: how it actually works</h2>'); j = yr.index('<h2>Mistakes to avoid</h2>')
k = yr.index('<p>If the family cannot afford a lawyer'); e = yr.index('</p>', k) + 4
aid = yr[k:e]
yr = yr[:i] + ('<h2>Release after bail</h2>\n<p>Release is not automatic on the day bail is granted. The bond and surety must be accepted by the court and a release order must reach the jail. Each step, the Supreme Court\'s directions on delays and the papers to carry are explained in <a href="/prisoner-release-after-bail-pune/">prisoner release after bail in Pune</a>.</p>\n'
               + aid + '\n\n') + yr[j:]
yr = rep(yr, 'Assuming release is automatic once bail is granted. Follow up on the bond and release order.',
         'Assuming release is automatic once bail is granted. Follow up on the bond and release order (see <a href="/prisoner-release-after-bail-pune/">release after bail</a>).')
for q in ['Jail se release kaise hota hai after bail?', 'Bail mil gayi, phir bhi release kyon nahi hua?']:
    a = yr.index('<h3>' + q + '</h3>'); b = yr.index('<h3>', a + 5); yr = yr[:a] + yr[b:]
assert 'Section 487' not in yr and 'Policy Strategy' not in yr
T = 'Yerwada Jail Mulakat and e-Mulakat: How to Meet a Prisoner'
D = 'How to meet a prisoner at Yerwada Central Prison, Pune: mulakat and e-Mulakat booking, ID to carry, sending money and finding the next court date.'
print(len(T), len(D))
o = api('/wp-json/wp/v2/posts/3050?context=edit', {'content': yr, 'title': 'Yerwada Jail Mulakat and e-Mulakat: A Guide for Families in Pune',
        'meta': {'rank_math_title': T, 'rank_math_description': D, 'rank_math_focus_keyword': 'yerwada jail mulakat, yerwada jail e mulakat booking, how to meet prisoner in yerwada jail'}})
print('3050 saved', o['content']['raw'] == yr, o['title']['raw'])
