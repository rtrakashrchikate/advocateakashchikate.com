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
