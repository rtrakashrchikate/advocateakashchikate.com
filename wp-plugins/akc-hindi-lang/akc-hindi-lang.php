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
