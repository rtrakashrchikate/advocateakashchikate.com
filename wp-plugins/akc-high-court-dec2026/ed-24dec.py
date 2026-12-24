import sys,re,os; sys.path[:0]=['../p18']; from fx import api,rep
B='/home/user/advocateakashchikate.com/advocateakashchikate.com-audit/backups/hc-next-24dec'; os.makedirs(B,exist_ok=True)
K='https://indiankanoon.org/doc/'; A=lambda i,t:f'<a href="{K}{i}/" target="_blank" rel="noopener">{t}</a>'
EN=' The Supreme Court held on 5 November 2026 ('+A(5287349,'<em>Sujit Das v. Union of India</em>')+') that the time runs from when the person is actually held, not from the time written in the arrest memo.'
HI=' सुप्रीम कोर्ट ने 5 नवंबर 2026 को ('+A(5287349,'<em>Sujit Das v. Union of India</em>')+') कहा कि यह समय उस वक्त से गिना जाता है जब व्यक्ति को वास्तव में रोका गया, न कि अरेस्ट मेमो में लिखे समय से।'
def go(t,i,*pairs):
    c=api(f'/wp-json/wp/v2/{t}/{i}?context=edit')['content']['raw']
    if '5287349' in c: print(i,'done already'); return
    open(f'{B}/{i}.html','w').write(c)
    for a,b in pairs: c=rep(c,a,b)
    print(i,api(f'/wp-json/wp/v2/{t}/{i}',dict(content=c))['status'])
def after(a,x): return (a,a+x)
go('posts',2587,after('without presenting you before a Magistrate, who then decides on remand.',EN),('<strong>Note the exact time of arrest</strong> — the police must produce you before a Magistrate within 24 hours of that time.','<strong>Note the exact time you were first held</strong>, even if the arrest memo shows a later time. The police must produce you before a Magistrate within 24 hours of being held, not counting travel time to the court.'))
go('posts',2818,after('After that, they must either release him or seek remand.',EN+' So note when he was first picked up.'))
go('practice_area',2904,('excluding travel time (Section 58 BNSS). At that hearing','excluding travel time (Section 58 BNSS).'+EN+' At that hearing'))
go('practice_area',2568,('within 24 hours, not counting travel time (Section 58 BNSS).</li>','within 24 hours, not counting travel time (Section 58 BNSS).'+EN+'</li>'))
go('practice_area',2566,('within 24 hours, excluding travel time. The Magistrate','within 24 hours, excluding travel time.'+EN+' The Magistrate'))
go('posts',3489,after('इससे ज़्यादा रखने के लिए मजिस्ट्रेट का आदेश ज़रूरी है (धारा 58 और 187 BNSS)।',HI))
go('posts',2919,after('यह धारा 58 BNSS (पुरानी धारा 57 CrPC) और संविधान के अनुच्छेद 22(2) में है।',HI))
# main High Court page
c=api('/wp-json/wp/v2/pages/2814?context=edit')['content']['raw']
if 'akc-hc-rulings' not in c:
    open(f'{B}/2814.html','w').write(c)
    c=rep(c,'<a href="/ndps-act-bail-pune/">NDPS bail</a> and <a href="/economic-offences-bail-bombay-high-court/">economic offences bail</a>.','<a href="/ndps-act-bail-pune/#high-court">NDPS bail</a>, <a href="/mcoca-charges-bail-defence-maharashtra/#high-court">MCOCA bail</a>, <a href="/pocso-act-cases-pune-accused-families/#high-court">POCSO bail</a> and <a href="/economic-offences-bail-bombay-high-court/">economic offences bail</a>.')
    rows=[('ABA must normally be filed first in the Sessions Court. A larger bench reserved judgment on the point on 7 October 2026.',A(18871123,'<em>Mohammed Rasal C. v. State of Kerala</em>')+', Supreme Court, 8 September 2025','/practice-areas/anticipatory-bail/#high-court','ABA in the High Court'),
    ('In an SC/ST Act case, an order refusing anticipatory bail can be appealed under Section 14A.',A(9728506,'Criminal Appeal (St) No. 9087 of 2026')+', Bombay High Court, 2 November 2026','/practice-areas/sc-st-atrocities-act-defence/#high-court-appeal','Section 14A appeal'),
    ('The 24 hours for production run from when the person is actually held.',A(5287349,'<em>Sujit Das v. Union of India</em>')+', Supreme Court, 5 November 2026','/bombay-high-court-lawyer-pune/habeas-corpus-petition/','Habeas corpus'),
    ('Bail in a commercial quantity NDPS case must deal with Section 37.',A(108626990,'<em>State of Punjab v. Balraj Singh</em>')+', Supreme Court, 2 June 2026','/ndps-act-bail-pune/#high-court','NDPS bail'),
    ('If the police refuse an FIR, go to the Magistrate under Section 175(3) BNSS before the High Court.',A(162551459,'<em>Simran Singh Sehgal v. State of Maharashtra</em>')+', Bombay High Court, 20 September 2025','/bombay-high-court-lawyer-pune/writ-of-mandamus-police-directions/','Directions to the police'),
    ('Old cases cannot support an externment order.',A(116797797,'<em>Swapnil Rajesh Dcunha v. State of Maharashtra</em>')+', Bombay High Court, 2 December 2024','/bombay-high-court-lawyer-pune/externment-tadipar-order-challenge/','Externment')]
    s='<!-- akc-hc-rulings -->\n<h2>Recent rulings that affect High Court matters</h2>\n<div style="overflow-x:auto;"><table>\n<thead><tr><th scope="col">What was held</th><th scope="col">Ruling and guide</th></tr></thead>\n<tbody>\n'+'\n'.join(f'<tr><td>{h}</td><td>{r}<br><a href="{u}">{t}</a></td></tr>' for h,r,u,t in rows)+'\n</tbody></table></div>\n<p><em>Checked on 24 December 2026.</em> Each ruling depends on its own facts.</p>\n<!-- /akc-hc-rulings -->\n\n'
    c=rep(c,'<h2>How a High Court matter moves</h2>',s+'<h2>How a High Court matter moves</h2>'); print(2814,api('/wp-json/wp/v2/pages/2814',dict(content=c))['status'])
