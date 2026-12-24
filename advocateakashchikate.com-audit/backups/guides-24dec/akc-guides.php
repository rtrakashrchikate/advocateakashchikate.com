<?php
/**
 * Plugin Name: AKC Guides (corrected PDFs)
 * Description: Serves the corrected free-guide PDFs (Oct 2026: Bar Council Rule 36 wording, enrolment details, POCSO presumption wording) and points AKC Lead Magnets at them. The previous PDF links are kept and restored if this plugin is deactivated.
 * Version: 1.0.0
 * Author: Adv. Akash Chikate
 */
if ( ! defined( 'ABSPATH' ) ) exit;

const AKC_GUIDES_VER = '1.0.0';

function akc_guides_files() {
    return [
        1 => '01-emergency-bail-guide.pdf',
        2 => '02-anticipatory-bail-guide.pdf',
        3 => '03-know-your-rights.pdf',
        4 => '04-ndps-defence-guide.pdf',
        5 => '05-cybercrime-defence-guide.pdf',
        6 => '06-false-498a-defence-guide.pdf',
        7 => '07-pocso-defence-guide.pdf',
        8 => '08-choose-a-criminal-lawyer.pdf',
    ];
}

function akc_guides_apply() {
    $urls = (array) get_option( 'akc_lm_pdf_urls', [] );
    if ( get_option( 'akc_lm_pdf_urls_backup' ) === false ) {
        update_option( 'akc_lm_pdf_urls_backup', $urls, false );
    }
    foreach ( akc_guides_files() as $id => $file ) {
        if ( file_exists( __DIR__ . '/pdfs/' . $file ) ) {
            $urls[ $id ] = add_query_arg( 'v', AKC_GUIDES_VER, plugins_url( 'pdfs/' . $file, __FILE__ ) );
        }
    }
    update_option( 'akc_lm_pdf_urls', $urls );
    update_option( 'akc_guides_ver', AKC_GUIDES_VER );
}

register_activation_hook( __FILE__, 'akc_guides_apply' );
add_action( 'admin_init', function () {
    if ( get_option( 'akc_guides_ver' ) !== AKC_GUIDES_VER && current_user_can( 'manage_options' ) ) akc_guides_apply();
} );

register_deactivation_hook( __FILE__, function () {
    $backup = get_option( 'akc_lm_pdf_urls_backup' );
    if ( is_array( $backup ) ) update_option( 'akc_lm_pdf_urls', $backup );
    delete_option( 'akc_guides_ver' );
} );
