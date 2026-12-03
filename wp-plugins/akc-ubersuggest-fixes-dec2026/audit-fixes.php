/**
 * AKC Ubersuggest audit fixes (3 Dec 2026), owner request "Solve each and all issues".
 * 1. Stop advertising internal REST/oEmbed URLs in <head> and HTTP headers. robots.txt already blocks /wp-json/,
 *    so crawlers were finding 500+ blocked URLs through these links. The REST API itself keeps working (forms, admin).
 * 2. Short introduction on the /blog/ index (was 105 words, flagged as thin).
 * Deactivate to undo.
 */
add_action( 'init', function () {
	remove_action( 'wp_head', 'rest_output_link_wp_head', 10 );
	remove_action( 'wp_head', 'wp_oembed_add_discovery_links', 10 );
	remove_action( 'template_redirect', 'rest_output_link_header', 11 );
	remove_action( 'wp_head', 'wp_shortlink_wp_head', 10 );
	remove_action( 'template_redirect', 'wp_shortlink_header', 11 );
}, 20 );

add_action( 'template_redirect', function () {
	if ( is_admin() || is_feed() || is_preview() || ! is_home() || is_paged() ) {
		return;
	}
	ob_start( function ( $html ) {
		if ( ! is_string( $html ) || false !== strpos( $html, 'akc-blog-intro' ) ) {
			return $html;
		}
		$intro = '<p class="akc-blog-intro" style="max-width:760px;margin:1rem auto 0;line-height:1.7;opacity:.9">'
			. 'These guides explain Indian criminal procedure as it applies in Pune and Maharashtra: what to do after an FIR or arrest, '
			. 'how regular and anticipatory bail work under the BNSS, FIR quashing in the Bombay High Court, cyber-crime complaints and bank-account freezes, '
			. 'cheque bounce cases and family-law steps. Each guide gives the old and new section numbers (IPC and CrPC alongside BNS and BNSS), '
			. 'the court that usually hears the matter and the documents you will need. Several guides are also available in Marathi and Hindi. '
			. 'They are general information, not legal advice for your case.</p>';
		return preg_replace( '#(<p class="page-desc">.*?</p>)#s', '$1' . $intro, $html, 1 );
	} );
}, 5 );
