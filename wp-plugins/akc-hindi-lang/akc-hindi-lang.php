<?php
/**
 * AKC Hindi page language: these Hindi posts were being marked lang="mr-IN" (Marathi).
 * Sets lang="hi-IN" on them. Add more post IDs to the list as new Hindi posts go live.
 */
add_filter( 'language_attributes', function ( $output ) {
	if ( ! is_singular() ) return $output;
	$hindi = [ 2984, 3202 ];
	if ( ! in_array( (int) get_queried_object_id(), $hindi, true ) ) return $output;
	return preg_replace( '/lang="[^"]*"/', 'lang="hi-IN"', $output );
}, 99 );


/* hreflang pairs: English page <-> Hindi version (same topic). Tells Google which to show to whom. */
add_action( 'wp_head', function () {
	if ( ! is_singular() ) return;
	$pairs = [
		[ 'en' => 2710, 'hi' => 2923 ], // Section 103 BNS murder
		[ 'en' => 2913, 'hi' => 3202 ], // bank account freeze
	];
	$id = (int) get_queried_object_id();
	foreach ( $pairs as $p ) {
		if ( $id !== $p['en'] && $id !== $p['hi'] ) continue;
		$en = get_permalink( $p['en'] ); $hi = get_permalink( $p['hi'] );
		if ( ! $en || ! $hi ) return;
		echo '<link rel="alternate" hreflang="en-IN" href="' . esc_url( $en ) . '" />' . "\n";
		echo '<link rel="alternate" hreflang="hi-IN" href="' . esc_url( $hi ) . '" />' . "\n";
		echo '<link rel="alternate" hreflang="x-default" href="' . esc_url( $en ) . '" />' . "\n";
		return;
	}
}, 5 );
