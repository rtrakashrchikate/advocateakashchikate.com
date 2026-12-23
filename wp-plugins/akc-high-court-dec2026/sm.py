import sys; sys.path[:0]=['../p18']; from fx import api
S='/wp-json/code-snippets/v1/snippets/43'
code="""add_action('rest_api_init',function(){register_rest_route('akc-tmp/v1','/sm',array('methods'=>'POST','permission_callback'=>function(){return current_user_can('manage_options');},'callback'=>function(){
$o=array('ok'=>class_exists('\\\\RankMath\\\\Sitemap\\\\Cache'));
if($o['ok']){\\RankMath\\Sitemap\\Cache::invalidate_storage();}
foreach(array(3556,3557,3558,3559,3560,3561,2814) as $i){$o[$i]=array(get_post_status($i),get_post_meta($i,'rank_math_robots',true),get_post_modified_time('c',true,$i));}
return $o;}));});"""
api(S,dict(code=code,active=True))
try: print(api('/wp-json/akc-tmp/v1/sm',{}))
finally: r=api(S,dict(code='/* removed */',active=False)); print('slot',r['active'])
