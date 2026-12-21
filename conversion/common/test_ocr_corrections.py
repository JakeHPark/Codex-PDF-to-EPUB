#!/usr/bin/env python3
import unittest

from ocr_corrections import apply_common_ocr_corrections


class CommonOcrCorrectionsTest(unittest.TestCase):
    def test_bea_requires_modal_context_and_preserves_names(self):
        source = 'would bea system; Could bea plan. may bea problem; Bea, call Bea. a beacon, bear, would beacons; bea'
        expected = 'would be a system; Could be a plan. may be a problem; Bea, call Bea. a beacon, bear, would beacons; bea'
        result = apply_common_ocr_corrections(source)
        self.assertEqual(result, expected)
        self.assertEqual(apply_common_ocr_corrections(result), result)

    def test_black_and_white_compound_requires_whole_token(self):
        source = 'black-andwhite; Black-andwhite. black-and-white black-andwhitefish'
        expected = 'black-and-white; Black-and-white. black-and-white black-andwhitefish'
        result = apply_common_ocr_corrections(source)
        self.assertEqual(result, expected)
        self.assertEqual(apply_common_ocr_corrections(result), result)

    def test_fused_ordinals_and_century_compounds(self):
        source = (
            "twentyfirst; FIRSTCENTURY; Nineteenthcentury; twentiehtcentury; "
            "earlytwentyfirstcentury; mid-nineteenthcentury; lateEighteenthCentury; "
            "TwentyFirstCentury; twenty-firstcentury; TWENTIEHT-CENTURY; "
            "fortyseventh; sixtysecond-century; 21stcentury."
        )
        expected = (
            "twenty-first; FIRST-CENTURY; Nineteenth-century; twentieth-century; "
            "early-twenty-first-century; mid-nineteenth-century; late-Eighteenth-Century; "
            "Twenty-First-Century; twenty-first-century; TWENTIETH-CENTURY; "
            "forty-seventh; sixty-second-century; 21st-century."
        )
        self.assertEqual(apply_common_ocr_corrections(source), expected)
        self.assertEqual(apply_common_ocr_corrections(expected), expected)

    def test_ordinal_repair_preserves_noun_phrases_and_longer_words(self):
        source = (
            "the twenty-first century; in the nineteenth century; first century; "
            "nineteenth- and twentieth-century books; twentyfirstly; "
            "xfirstcentury; firstcenturyish; ref_twentyfirst; earlytwentyfirst."
        )
        self.assertEqual(apply_common_ocr_corrections(source), source)

    def test_false_wrap_hyphens_in_raw_and_joined_prose(self):
        source = "battle-field; Battle-\n fields; CAMOU-FLAGED; camou‐flages; camou\u00adflaging."
        expected = "battlefield; Battlefields; CAMOUFLAGED; camouflages; camouflaging."
        self.assertEqual(apply_common_ocr_corrections(source), expected)
        self.assertEqual(apply_common_ocr_corrections(expected), expected)

    def test_false_wrap_repair_preserves_real_hyphens_and_boundaries(self):
        source = (
            "battle-ready; field-tested; twenty-first-century; full- and part-time; "
            "battle- and airfields; battle-fieldwork; camou-flag; "
            "prebattle-field; id_camou-flaged; battle-\n\nfield."
        )
        self.assertEqual(apply_common_ocr_corrections(source), source)

    def test_nested_opening_gap_repair_preserves_both_quote_levels(self):
        for source, expected in [
            ('“ ‘feudal law’ [which] was imposed.”', '“‘feudal law’ [which] was imposed.”'),
            ('“ ‘Bastard Feudalism,’”', '“‘Bastard Feudalism,’”'),
        ]:
            result = apply_common_ocr_corrections(source)
            self.assertEqual(result, expected)
            self.assertEqual(apply_common_ocr_corrections(result), expected)

    def test_iato_is_whole_token_and_case_sensitive(self):
        self.assertEqual(apply_common_ocr_corrections('elevated iato it; Iato (iato).'),
                         'elevated into it; Into (into).')
        source = 'IATO iatonic ciato iatos'
        self.assertEqual(apply_common_ocr_corrections(source), source)

    def test_detached_abolition_initial_preserves_case_and_boundaries(self):
        self.assertEqual(
            apply_common_ocr_corrections('A bolitionists; a bolitionist; a bolitionism.'),
            'Abolitionists; abolitionist; abolitionism.')
        source = 'A better argument. A book. a bolitionistic xa bolitionist a bolitionistsExtra X and Y'
        self.assertEqual(apply_common_ocr_corrections(source), source)

    def test_slashes_for_italic_ll_require_complete_prose_token(self):
        self.assertEqual(apply_common_ocr_corrections('a// of them; (a//), a//—yes. a//'),
                         'all of them; (all), all—yes. all')
        source = 'a//b a//2 a // b /a// https://a//b call// a///b'
        self.assertEqual(apply_common_ocr_corrections(source), source)
    def test_fused_a_system_is_whole_token_only(self):
        self.assertEqual(
            apply_common_ocr_corrections("asystem... (Asystem). ecosystem parasystem asystems ASYSTEM"),
            "a system... (A system). ecosystem parasystem asystems ASYSTEM",
        )

    def test_fused_i_am_is_case_sensitive_whole_token_only(self):
        self.assertEqual(apply_common_ocr_corrections("Iam ready. (Iam here.) IAM Iams William iambic."),
                         "I am ready. (I am here.) IAM Iams William iambic.")

    def test_yoii_is_whole_token_only(self):
        self.assertEqual(apply_common_ocr_corrections('Yoii can; yoii will. Yoiiko ayoii.'),
                         'You can; you will. Yoiiko ayoii.')
    def test_double_quote_in_its_contraction(self):
        self.assertEqual(
            apply_common_ocr_corrections('It"s warm; it"s useful. transit"s'),
            "It's warm; it's useful. transit\"s",
        )

    def test_fused_it_is_is_a_whole_token_repair(self):
        self.assertEqual(
            apply_common_ocr_corrections("Itis clear; (Itis true). Otitis arthritis Itison."),
            "It is clear; (It is true). Otitis arthritis Itison.",
        )

    def test_mosi_is_a_whole_token_repair(self):
        self.assertEqual(apply_common_ocr_corrections("Mosi of them, mosi often. Mosiac mosiac osmosis."),
                         "Most of them, most often. Mosiac mosiac osmosis.")

    def test_fused_in_a_preserves_case_and_names(self):
        source = "Ina sense, Anna Karenina was ina difficult position."
        self.assertEqual(
            apply_common_ocr_corrections(source),
            "In a sense, Anna Karenina was in a difficult position.",
        )

    def test_fused_pronoun_and_compound(self):
        self.assertEqual(
            apply_common_ocr_corrections("Ihave sought selfknowledge."),
            "I have sought self-knowledge.",
        )

    def test_exact_dictionary(self):
        self.assertEqual(
            apply_common_ocr_corrections("Their factbased teligion was mest prodigious."),
            "Their fact-based religion was most prodigious.",
        )

    def test_false_internal_word_spaces(self):
        self.assertEqual(
            apply_common_ocr_corrections(
                "dan gerous claims encour aged the dom inant but imagina ble account"
            ),
            "dangerous claims encouraged the dominant but imaginable account",
        )

    def test_whole_token_dictionary(self):
        self.assertEqual(
            apply_common_ocr_corrections("It restedupon a shelf upona table."),
            "It restedupon a shelf upon a table.",
        )

    def test_impossible_triple_opening_quote(self):
        self.assertEqual(
            apply_common_ocr_corrections("‘““Quoted words”"),
            "“Quoted words”",
        )

    def test_doubled_single_curly_marks_become_double_quotes(self):
        self.assertEqual(
            apply_common_ocr_corrections("‘‘Quoted words,’’ then prose."),
            "“Quoted words,” then prose.",
        )

    def test_malformed_primary_double_quote_cluster(self):
        self.assertEqual(
            apply_common_ocr_corrections(
                "opposites “co-act,’” and (“all the world loves a lover,’”’ because)"
            ),
            "opposites “co-act,” and (“all the world loves a lover,” because)",
        )

    def test_valid_nested_single_quote_is_untouched(self):
        source = "“He called it ‘no,’” she said."
        self.assertEqual(apply_common_ocr_corrections(source), source)

    def test_quote_cleanup_does_not_consume_layout_marker_evidence(self):
        source = "“Nothing better.’”°"
        self.assertEqual(apply_common_ocr_corrections(source), source)


if __name__ == "__main__":
    unittest.main()
