import sys, json; sys.path.insert(0, '/tmp/claude-0/-home-user-advocateakashchikate-com/7870be64-34f5-5489-b1ca-04a3a327e5a9/scratchpad/p18')
from fx import *
d = json.load(open(BK + '/posts-3285.json')); r = d['content']['raw']
old = json.load(open(BK + '/old-fir-quashing-bombay-high-court-pune.json'))[0]['content']['raw']
def grab(a, b):
    i = old.index(a); j = old.index(b, i); return old[i:j]
common = grab('<h2>FIRs that are commonly taken to the High Court</h2>', '<h2>Documents required for quashing of FIR</h2>')
docs = grab('<h2>Documents required for quashing of FIR</h2>', '<h2>Quash petition procedure').replace('<h2>Documents required for quashing of FIR</h2>', '<h3>Documents required for quashing of FIR</h3>')
interim = grab('<h2>Interim relief: what to expect</h2>', '<h2>Quash petition fees and costs</h2>').replace('<h2>Interim relief: what to expect</h2>', '<h3>Interim relief: what to expect</h3>')
fees = grab('<h2>Quash petition fees and costs</h2>', '<!-- akc-cta-svc -->').replace('<h2>Quash petition fees and costs</h2>', '<h3>Quash petition fees and costs</h3>').replace('<h3>What decides the cost</h3>', '<h4>What decides the cost</h4>').replace('<h3>How long a quash petition takes</h3>', '<h4>How long a quash petition takes</h4>')
cta = grab('<!-- akc-cta-svc -->', '<h2>Frequently asked questions</h2>')
related = old[old.index('<!-- akc-new-guides -->'):].replace('<!-- /akc-new-guides -->', '').replace('<!-- akc-new-guides -->', '').strip()
r = strip_jsonld(r); r = fix_links(r)
# meaning: add the old plain-words paragraph
r = rep(r, 'Think of it as the Court stepping in, not the police stepping back. A closure or final report is something else: it is the police\'s own conclusion after investigation.</p>\n<!-- /wp:paragraph -->',
        'Think of it as the Court stepping in, not the police stepping back. A closure or final report is something else: it is the police\'s own conclusion after investigation.</p>\n<!-- /wp:paragraph -->\n\n'
        + P('You will also see it called a "quash petition", "quashing petition", "FIR quashing petition" or "quashing in High Court". A quash petition is not a bail application and not an appeal. It is a separate, limited remedy, and the court uses it sparingly.'))
# commonly taken FIRs, before the settlement / charge sheet section
i = r.index('<!-- wp:heading -->\n<h2>Can an FIR be quashed after a settlement or after a charge sheet?</h2>')
r = r[:i] + H(common) + '\n\n' + r[i:]
# replace the thin timelines/costs + documents sections with the fuller ones
i = r.index('<!-- wp:heading {"level":3} -->\n<h3>Timelines and costs</h3>'); j = r.index('<!-- wp:heading {"level":3} -->\n<h3>Where a local criminal law practice fits in</h3>')
r = r[:i] + H(interim) + '\n\n' + H(docs) + '\n\n' + H(fees) + '\n\n' + r[j:]
r = rep(r, ' This is information, not solicitation.', '')
# CTA after the local practice paragraph
r = rep(r, '<!-- wp:heading -->\n<h2>Quashing is a narrow remedy, so read the record before you plan</h2>', H(cta) + '\n\n<!-- wp:heading -->\n<h2>Quashing is a narrow remedy, so read the record before you plan</h2>')
# FAQs from the old guide
faqs = [
 FAQ('What does quash petition mean?', 'It means a petition asking the High Court to cancel an FIR or a criminal case. "Quash" means to set aside. It is filed under Section 528 BNSS, which was Section 482 CrPC before 1 July 2024.'),
 FAQ("Can an FIR be quashed without the complainant's consent?", 'Yes, where the FIR discloses no offence or the case is clearly an abuse of process. The complainant\'s consent matters mainly in settlement-based quashing, where the court needs to see that the dispute is genuinely settled.'),
 FAQ('What happens to the trial if the FIR is quashed?', 'If the High Court quashes the FIR and the proceedings, the case based on that FIR ends. The court\'s order sets out exactly what is quashed, so the order itself should be read carefully. A partial quashing leaves the remaining part of the case alive.'),
 FAQ('Can I apply for bail while the quash petition is pending?', 'Yes. A quash petition does not replace bail. Many people seek anticipatory bail or regular bail separately. See <a href="/bail-after-arrest-pune-guide/">bail after arrest</a> for the basics.'),
 FAQ('Do I need to go to Mumbai for a quash petition?', 'The petition is filed and heard at the Bombay High Court in Mumbai, because there is no Pune bench. Whether the petitioner must attend in person depends on the court\'s directions in the matter. The office is in Shivajinagar, Pune, and consultation can be by phone or video.'),
 FAQ('What is the difference between quashing and discharge?', 'Quashing is decided by the High Court and can be sought at any stage. Discharge is decided by the trial court, after the chargesheet, on the ground that there is not enough to frame a charge. See <a href="/practice-areas/discharge-application/">discharge application</a>.'),
]
r = r.rstrip() + '\n\n' + '\n\n'.join(faqs) + '\n\n' + H(related) + '\n\n' + REVIEWED + '\n'
r = fix_links(r)
check(r)
fk = 'quash fir india, quash petition, quash petition meaning, FIR quashing petition, documents required for quashing of FIR, grounds for quashing of FIR, fir quashing fees'
T = 'Quash an FIR in India: Grounds, Process, Fees and Time'
D = 'How to quash an FIR in India: grounds, Section 528 BNSS (old 482 CrPC), documents, Bombay High Court procedure, fees and how long a quash petition takes.'
print(len(T), len(D))
o = api('/wp-json/wp/v2/posts/3285?context=edit', {'content': r, 'meta': {'rank_math_focus_keyword': fk, 'rank_math_title': T, 'rank_math_description': D}})
print('3285 saved', o['content']['raw'] == r, len(r.split()))
o = api('/wp-json/wp/v2/posts/2586?context=edit', {'status': 'draft'}); print('2586', o['status'])
