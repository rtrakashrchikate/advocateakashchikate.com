<?php
/**
 * AKC Content — "Quick answer" box at the top of the most-read posts (data/quick-answers.json).
 * A short, direct answer in the searcher's own wording with one official source link.
 */
if ( ! defined( 'ABSPATH' ) ) exit;

function akc_ct_quick_answers() {
    static $data = null;
    if ( $data === null ) $data = json_decode( (string) @file_get_contents( __DIR__ . '/data/quick-answers.json' ), true ) ?: [];
    return $data;
}

function akc_ct_quick_answer_html( $post ) {
    $all = akc_ct_quick_answers();
    $qa  = $all[ $post->post_name ] ?? null;
    if ( ! $qa ) return '';
    $src = '';
    if ( ! empty( $qa['src'] ) ) {
        // One [url, label] pair or a list of pairs.
        $list = is_array( $qa['src'][0] ) ? $qa['src'] : [ $qa['src'] ];
        $src  = '<p class="akc-qa-src">Source: ' . akc_ct_source_links( $list ) . '</p>';
    }
    return '<aside class="akc-box akc-qa"><h2 class="akc-qa-title">' . esc_html( $qa['h'] ) . '</h2><p>' . esc_html( $qa['a'] ) . '</p>' . $src . '</aside>';
}

// Priority 7: runs after the intent-bridge box (6), so the quick answer ends up first.
add_filter( 'the_content', function ( $content ) {
    if ( is_admin() || ! in_the_loop() || ! is_main_query() || ! is_singular( [ 'post', 'practice_area' ] ) ) return $content;
    return akc_ct_quick_answer_html( get_post() ) . $content;
}, 7 );

add_action( 'wp_head', function () {
    if ( ! is_singular( [ 'post', 'practice_area' ] ) ) return;
    echo "<style id='akc-qa-css'>.akc-qa{margin:0 0 1.75rem!important;border-left-width:4px}.akc-qa .akc-qa-title{font-size:1.1rem!important;margin:0 0 .5rem!important}.akc-qa p{margin:0}.article-body .akc-cta-note p,.article-body .akc-cta-note strong{color:#fff}article>div>p[style*='--gray-400'],article>div>p[style*='--gray-400'] strong{color:#4b5563!important}aside a[style*='/contact/'],aside>div>a[style*='text-align: center'],aside>div>a[style*='text-align:center']{color:#d5dae6}.akc-qa .akc-qa-src{margin-top:.6rem;font-size:.85rem}</style>\n";
}, 99 );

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
