<?php
/**
 * AKC schema photo (10 Dec 2026, owner: "Yes").
 * The AKC Compliance & Leads plugin (schema.php) hard-codes the old AI-generated portrait
 * (2026/07/akash-chikate-hero-800w.webp) as the image of the Person and LegalService nodes.
 * This swaps it for the real photo, but ONLY inside the <script id="akc-schema"> JSON-LD block.
 * The About page photo (option akc_about_photo) is deliberately left unchanged.
 * Undo: deactivate this snippet.
 */
function akc_schema_photo_swap( $html ) {
	if ( false === strpos( $html, 'id="akc-schema"' ) ) return $html;
	return preg_replace_callback(
		'#<script type="application/ld\+json" id="akc-schema">.*?</script>#s',
		function ( $m ) {
			return str_replace(
				'/wp-content/uploads/2026/07/akash-chikate-hero-800w.webp',
				'/wp-content/uploads/2026/12/akash-chikate-hero-hc-1000w.webp',
				$m[0]
			);
		},
		$html
	);
}
add_filter( 'w3tc_process_content', 'akc_schema_photo_swap', 1000 );
add_action( 'template_redirect', function () { ob_start( 'akc_schema_photo_swap' ); }, 0 );


/**
 * Homepage share preview (WhatsApp, Facebook, X): replace the old AI portrait in the
 * og:image / twitter:image tags with a 1200x630 crop of the real photo (media 3363).
 * Front page only. Added 10 Dec 2026 (owner: "Yes").
 */
$GLOBALS['akc_is_front'] = false;
add_action( 'template_redirect', function () { $GLOBALS['akc_is_front'] = is_front_page(); }, -1 );
function akc_share_photo_swap( $html ) {
	if ( empty( $GLOBALS['akc_is_front'] ) || false === strpos( $html, 'hero-800w.webp' ) ) return $html;
	$new = 'https://advocateakashchikate.com/wp-content/uploads/2026/12/akash-chikate-advocate-share-1200x630-1.jpg';
	$html = preg_replace( '#(<meta (?:property="og:image(?::secure_url)?"|name="twitter:image") content=")[^"]*hero-800w\.webp[^"]*(")#', '$1' . $new . '$2', $html );
	$html = str_replace(
		[ '<meta property="og:image:width" content="800" />', '<meta property="og:image:height" content="993" />', '<meta property="og:image:type" content="image/webp" />', '<meta name="twitter:card" content="summary" />' ],
		[ '<meta property="og:image:width" content="1200" />', '<meta property="og:image:height" content="630" />', '<meta property="og:image:type" content="image/jpeg" />', '<meta name="twitter:card" content="summary_large_image" />' ],
		$html
	);
	return $html;
}
add_filter( 'w3tc_process_content', 'akc_share_photo_swap', 1001 );
add_action( 'template_redirect', function () { if ( is_front_page() ) ob_start( 'akc_share_photo_swap' ); }, 0 );
