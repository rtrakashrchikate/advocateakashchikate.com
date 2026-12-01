<?php
/**
 * AKC case-notes list: the "Case notes" link list on /case-results/ is written by other code
 * late in the page. This adds any published case note the list does not link to yet, newest
 * first. It runs in W3 Total Cache's final HTML filter so it sees the finished page.
 */
function akc_cnl_add( $html ) {
	$path = (string) parse_url( isset( $_SERVER['REQUEST_URI'] ) ? $_SERVER['REQUEST_URI'] : '', PHP_URL_PATH );
	if ( ! preg_match( '#^/case-results/?$#', $path ) ) return $html;
	$marker = '<h2>Case notes</h2><ul>';
	$pos    = strpos( $html, $marker );
	if ( false === $pos ) return $html;
	$posts = get_posts( [
		'post_type'   => 'case_result',
		'post_status' => 'publish',
		'numberposts' => 50,
		'meta_key'    => 'akc_cr_date_sort',
		'orderby'     => 'meta_value',
		'order'       => 'DESC',
	] );
	$li = '';
	foreach ( $posts as $p ) {
		$url = get_permalink( $p );
		if ( false !== strpos( $html, '<li><a href="' . $url . '"' ) ) continue;
		$parts = preg_split( '/\s*[|\x{FF5C}]\s*/u', html_entity_decode( wp_strip_all_tags( $p->post_title ), ENT_QUOTES, 'UTF-8' ) );
		$li   .= '<li><a href="' . esc_url( $url ) . '">' . esc_html( $parts[0] ) . '</a></li>';
	}
	if ( '' === $li ) return $html;
	$at = $pos + strlen( $marker );
	return substr( $html, 0, $at ) . $li . substr( $html, $at );
}
add_filter( 'w3tc_process_content', 'akc_cnl_add', 999 );


/* Sitewide: other code prints a fixed long title for the Fursungi Atrocities Act note.
   Keep it in line with the order (a Section 14A appeal, not an anticipatory bail application). */
add_filter( 'w3tc_process_content', function ( $html ) {
	return str_replace(
		'Anticipatory Bail under the SC/ST (Atrocities) Act — Applicant Not Named in FIR, Omnibus Allegations',
		'Protection from Arrest in a Section 14A Appeal under the SC/ST (Atrocities) Act — Applicant Not Named in FIR, Omnibus Allegations',
		$html
	);
}, 999 );


/* Sitewide: another plugin labels the Hindi anticipatory-bail page as Marathi in its hreflang tags. Correct it to hi-IN. */
add_filter( 'w3tc_process_content', function ( $html ) {
	return str_replace(
		'hreflang="mr-IN" href="https://advocateakashchikate.com/agrim-jamanat-anticipatory-bail-hindi-pune/"',
		'hreflang="hi-IN" href="https://advocateakashchikate.com/agrim-jamanat-anticipatory-bail-hindi-pune/"',
		$html
	);
}, 999 );
