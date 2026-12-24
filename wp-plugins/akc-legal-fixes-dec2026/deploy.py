import sys,base64,hashlib,glob,os; sys.path[:0]=['.']; from slot import run
R='/home/user/advocateakashchikate.com/lead-magnets/output/'
files={os.path.basename(f):base64.b64encode(open(f,'rb').read()).decode() for f in sorted(glob.glob(R+'*.pdf'))}; assert len(files)==8
rep=[["Sections 47, 49, 51, 57","Sections 36, 46, 47, 48, 53 and 58"],["Default bail rights under Section 479 BNSS","Default bail: 60, 90 or 180 days, depending on the case"],["The reversed burden of proof, bail challenges, and your legal options.","The statutory presumptions, bail, and your legal options."],["The reversed burden of proof — what it means for the defence","The Section 29 presumption: what it means for the defence"],["Advocate Akash Chikate — Bar Council of India Licensed Advocate","Advocate Akash R. Chikate — enrolled with the Bar Council of Maharashtra &amp; Goa (MAH/4681/2020)"]]
print(run(r"""$o=array();$d=WP_PLUGIN_DIR.'/akc-guides/pdfs/';
foreach($q['files'] as $n=>$b){$n=basename($n);if(!file_exists($d.$n)){return array('missing'=>$n);}$x=base64_decode($b);if(substr($x,0,4)!=='%PDF'){return array('bad'=>$n);}file_put_contents($d.$n,$x);$o[$n]=md5_file($d.$n);}
$f=WP_PLUGIN_DIR.'/akc-lead-magnets/akc-lead-magnets.php';$c=file_get_contents($f);foreach($q['rep'] as $r){if(substr_count($c,$r[0])!==1){return array('count'=>$r[0],'n'=>substr_count($c,$r[0]));}$c=str_replace($r[0],$r[1],$c);}
token_get_all($c,TOKEN_PARSE);file_put_contents($f,$c);
$g=WP_PLUGIN_DIR.'/akc-guides/akc-guides.php';$h=file_get_contents($g);$h=str_replace('1.0.0','1.1.0',$h);token_get_all($h,TOKEN_PARSE);file_put_contents($g,$h);
$u=(array)get_option('akc_lm_pdf_urls',array());foreach($u as $k=>$v){$u[$k]=str_replace('v=1.0.0','v=1.1.0',$v);}update_option('akc_lm_pdf_urls',$u);update_option('akc_guides_ver','1.1.0');
if(function_exists('opcache_reset')){opcache_reset();}$o['urls']=$u;return $o;""",{'files':files,'rep':rep}))
for k,v in files.items(): print(k,hashlib.md5(base64.b64decode(v)).hexdigest())
