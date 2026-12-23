import sys,os; sys.path[:0]=['../p18']; from fx import api,rep
B='/home/user/advocateakashchikate.com/advocateakashchikate.com-audit/backups/hc-menu-23dec'; os.makedirs(B,exist_ok=True)
p=api('/wp-json/wp/v2/pages/2814?context=edit'); c=p['content']['raw']
if not os.path.exists(B+'/2814.html'): open(B+'/2814.html','w').write(c)
rows=[('Bail refused by the Sessions Court','/bail-rejected-sessions-court-pune-what-next/','Bail refused: what next'),
('Bail after arrest','/practice-areas/bail-application/','Regular bail'),
('Fear of arrest','/practice-areas/anticipatory-bail/','Anticipatory bail'),
('NDPS case','/ndps-act-bail-pune/','NDPS bail'),
('Fraud, bank or company case','/economic-offences-bail-bombay-high-court/','Economic offences bail'),
('Bail wrongly granted to the accused','/cancellation-of-bail-section-483-bnss/','Cancellation of bail'),
('False FIR, or parties have settled','/practice-areas/fir-quashing/','FIR quashing'),
('Conviction by the Sessions Court','/practice-areas/criminal-appeals-suspension-of-sentence/','Appeal and suspension of sentence'),
('Preventive detention order','/mpda-detention-pune-habeas-corpus/','MPDA detention and habeas corpus'),
('Stopped at the airport or passport issue','/look-out-circular-loc-travel-abroad-pending-case-pune/','Look-out circular')]
d='<!-- akc-hc-index -->\n<h2>Bombay High Court matters: find your page</h2>\n<div style="overflow-x:auto;"><table>\n<thead><tr><th scope="col">Your situation</th><th scope="col">Read this</th></tr></thead>\n<tbody>\n'+'\n'.join(f'<tr><td>{a}</td><td><a href="{u}">{t}</a></td></tr>' for a,u,t in rows)+'\n</tbody></table></div>\n<!-- /akc-hc-index -->\n\n'
if 'akc-hc-index' not in c:
    c=rep(c,'<h2>Who this page is for</h2>',d+'<h2>Who this page is for</h2>')
    c=rep(c,'The High Court reads the grounds of detention and the procedure followed.</p>','The High Court reads the grounds of detention and the procedure followed. See <a href="/mpda-detention-pune-habeas-corpus/">MPDA detention and habeas corpus</a>.</p>')
    r=api('/wp-json/wp/v2/pages/2814',dict(content=c)); print('2814',r['status'],'akc-hc-index' in r['content']['raw'] if 'raw' in r['content'] else 'saved')
