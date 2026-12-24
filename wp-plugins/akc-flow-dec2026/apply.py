import json,sys,os; sys.path[:0]=['../p39','../p18']
from fx import api,rep
R={r['id']:r for r in json.load(open('all.json'))}; go='go' in sys.argv
B='/home/user/advocateakashchikate.com/advocateakashchikate.com-audit/backups/flow-24dec'; os.makedirs(B,exist_ok=True)
C={}; M={}
def c(i): return C.get(i,R[i]['raw'])
def ed(i,a,b): C[i]=rep(c(i),a,b)
def end(i,h): 
    m='<!-- akc-new-guides -->'
    C[i]=c(i).replace(m,h+'\n'+m,1) if m in c(i) else c(i).rstrip()+'\n\n'+h+'\n'
ed(2608,'(3) the accused had <em>conscious possession</em> — they knew the substance was present, and (4) possession was without a valid permit or prescription.','(3) the accused had <em>conscious possession</em>, meaning control over it and knowledge of it, and (4) possession was without a valid permit or prescription. Once possession is shown, the Act presumes knowledge and intention, and the accused has to rebut that presumption (Sections 35 and 54).')
ed(2821,'अटकपूर्व जामीन मिळाला की पोलीस तुम्हाला अटक करू शकत नाहीत. तुम्ही मोकळे राहून खटल्याला तोंड देऊ शकता.','अटकपूर्व जामीन मिळाल्यावर, पोलिसांनी अटक केली तरी ठरलेल्या अटींवर तुम्हाला लगेच जामिनावर सोडावे लागते. तुम्ही बाहेर राहून खटल्याला तोंड देऊ शकता.')
ed(2821,'<strong>अटक होत नाही.</strong> न्यायालयाने आदेश दिल्यावर पोलीस थेट अटक करू शकत नाहीत — तुम्हाला आधी चौकशीसाठी बोलावणे आवश्यक होते.','<strong>कोठडी टळते.</strong> अटक झाली तरी न्यायालयाच्या आदेशानुसार जामिनावर सुटका होते. चौकशीसाठी बोलावल्यावर हजर राहणे आणि इतर अटी पाळणे आवश्यक असते.')
cr='https://advocateakashchikate.com/case-results/'
app=next(i for i,r in R.items() if r['link'].endswith('/practice-areas/criminal-appeals-suspension-of-sentence/')); bail=next(i for i,r in R.items() if r['link'].endswith('/practice-areas/bail-application/')); prop=next(i for i,r in R.items() if r['link'].endswith('/property-fraud-cheating-case-pune/'))
ed(app,'<h2>Documents to bring</h2>',f'<h2>Case notes on appeals</h2>\n<p>Short notes on Bombay High Court orders in appeal matters, including one where bail was refused. Every case is decided on its own facts.</p>\n<ul><li><a href="{cr}murder-sentence-suspended-bail-bhc-db-2025-jamdade/">Murder conviction: sentence suspended pending appeal</a></li><li><a href="{cr}murder-conviction-bail-women-co-accused-bhc-db-2025/">Murder conviction: bail pending appeal for women co-accused</a></li><li><a href="{cr}murder-conviction-altered-304-sentence-reduced-bhc-db-2025/">Conviction altered from Section 302 to Section 304 Part I IPC</a></li><li><a href="{cr}pocso-conviction-bail-pending-appeal-bhc-2025/">POCSO conviction: bail pending appeal</a></li><li><a href="{cr}murder-conviction-bail-rejected-bhc-db-2025/">Murder conviction: bail pending appeal refused</a></li></ul>\n<h2>Documents to bring</h2>')
end(prop,f'<p>Case note: <a href="{cr}interim-protection-cheating-sale-deed-adjoining-owner-bhc-aurangabad-2026/">interim protection for a person who signed the sale deed only as the adjoining landowner</a> (Bombay High Court, Aurangabad Bench, 2026).</p>')
end(bail,f'<p>Case note: <a href="{cr}child-trafficking-bail-section-370-bhc-2025/">bail after three years in custody in a Section 370 IPC case</a> (Bombay High Court, 2025). Every case is decided on its own facts.</p>')
mr=lambda u,t:f'<p>हेही वाचा: <a href="https://advocateakashchikate.com/{u}/">{t}</a></p>'
OF=('mr-online-fraud-cyber-scam-complaint-pune','ऑनलाइन फसवणूक: 1930 आणि पोर्टलवर तक्रार कशी करावी'); CL=('mr-how-to-choose-criminal-lawyer-pune','पुण्यात फौजदारी वकील कसा निवडावा'); AC=('mr-acb-lachluchpat-sapla-prakaran-jamin','एसीबी सापळा प्रकरण: अटक आणि जामीन')
for i,x in ((2931,OF),(2936,OF),(2819,CL),(2929,CL),(2821,CL),(2940,AC),(2937,AC)):
    if x[0] not in c(i): end(i,mr(*x))
M[3438]={'rank_math_title':'115(2) BNS in Hindi: धारा 115(2) क्या है, सज़ा, जमानत, IPC 323'[:62]} if 0 else {'rank_math_title':'115(2) BNS in Hindi: धारा 115(2) क्या है, सज़ा, जमानत, 323'}
M[3223]={'rank_math_title':'Cancellation of Bail: Section 483(3) BNSS, Grounds, Procedure'}
M[2984]={'rank_math_title':'Anticipatory Bail Kitne Din Me Milti Hai? Kharcha, अग्रिम जमानत'[:0] or 'Anticipatory Bail Kitne Din Me Milti Hai? अग्रिम जमानत, खर्च'}
M[3210]={'rank_math_title':'Anticipatory Bail: Witness Made Accused | Bombay HC 2026'}
M[3558]={'rank_math_description':'What a habeas corpus petition is, who can file it in the Bombay High Court, and when it works: illegal or preventive detention, missing person, child custody.'}
M[2820]={'rank_math_focus_keyword':'nri criminal lawyer india, nri criminal lawyer pune'}; M[2821]={'rank_math_focus_keyword':'अटकपूर्व जामीन वकील पुणे, अटकपूर्व जामीन'}; M[2812]={'rank_math_focus_keyword':'legal fees consultation pune'}; M[3022]={'rank_math_focus_keyword':'consumer dispute lawyer pune'}
for i in M:
    for k,v in M[i].items(): print(i,k[10:],len(v))
json.dump({str(i):dict(type=R[i]['t'],content=R[i]['raw'],meta=R[i]['meta']) for i in set(C)|set(M)},open(B+'/pages.json','w'),ensure_ascii=False,indent=1)
print({i:len(C[i])-len(R[i]['raw']) for i in C})
if go:
    from slot import run
    Q=json.load(open('qa_new.json')); L=json.load(open('law.json'))
    php=r"""$d=WP_PLUGIN_DIR.'/akc-content/';$f=$d.'quick-answers.php';$j=$d.'data/quick-answers.json';$old=array('php'=>file_get_contents($f),'json'=>file_get_contents($j));
if(json_decode($old['json'],true)!=$q['was'])return array('err'=>'json changed');
$n=$old['php'];$a="    if ( ! empty( \$qa['src'][0] ) ) {";$p=strpos($n,$a);$z=strpos($n,"    return '<aside class",$p);if($p===false||$z===false||strpos($n,'law-sources.json')!==false)return array('err'=>'anchor');
$n=substr($n,0,$p).$q['src'].substr($n,$z).$q['law'];token_get_all($n,TOKEN_PARSE);
file_put_contents($d.'data/law-sources.json',json_encode($q['l'],JSON_UNESCAPED_UNICODE|JSON_UNESCAPED_SLASHES|JSON_PRETTY_PRINT));file_put_contents($j,json_encode($q['q'],JSON_UNESCAPED_UNICODE|JSON_UNESCAPED_SLASHES|JSON_PRETTY_PRINT));file_put_contents($f,$n);if(function_exists('opcache_reset'))opcache_reset();$old['new']=$n;return $old;"""
    src=r"""    if ( ! empty( $qa['src'] ) ) {
        // One [url, label] pair or a list of pairs.
        $list = is_array( $qa['src'][0] ) ? $qa['src'] : [ $qa['src'] ];
        $src  = '<p class="akc-qa-src">Source: ' . akc_ct_source_links( $list ) . '</p>';
    }
"""
    law=r"""
function akc_ct_source_links( $list ) {
    $out = [];
    foreach ( $list as $s ) $out[] = '<a href="' . esc_url( $s[0] ) . '" target="_blank" rel="noopener">' . esc_html( $s[1] ) . '</a>';
    return implode( ' · ', $out );
}

// "Read the law" line after the article: text of the Acts the page relies on (data/law-sources.json).
add_filter( 'the_content', function ( $content ) {
    if ( is_admin() || ! in_the_loop() || ! is_main_query() || ! is_singular( [ 'post', 'practice_area' ] ) ) return $content;
    static $all = null;
    if ( $all === null ) $all = json_decode( (string) @file_get_contents( __DIR__ . '/data/law-sources.json' ), true ) ?: [];
    $row = $all[ get_post()->post_name ] ?? null;
    if ( ! $row ) return $content;
    return $content . '<p class="akc-law-src" style="font-size:.9em"><strong>' . esc_html( $row['l'] ) . '</strong> ' . akc_ct_source_links( $row['s'] ) . '</p>';
}, 7 );
"""
    r=run(php,dict(was=json.load(open('qa_live.json')),q=Q,l=L,src=src,law=law)); assert 'err' not in r,r
    open(B+'/quick-answers.php','w').write(r['php']); open(B+'/quick-answers.json','w').write(r['json'])
    W='/home/user/advocateakashchikate.com/wp-plugins/akc-flow-dec2026'; os.makedirs(W,exist_ok=True); open(W+'/quick-answers.php','w').write(r['new'])
    for i in set(C)|set(M):
        d={}; 
        if i in C: d['content']=C[i]
        if i in M: d['meta']=M[i]
        api(f"/wp-json/wp/v2/{R[i]['t']}/{i}",d)
    print('saved',len(set(C)|set(M)))
