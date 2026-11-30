"""Paragraph indentation must be measured from content, not its hanging marker."""
import unittest
from conversion.common.page_reconstruction import caption_panel_owners, starts_indented_paragraph


class PanelOwnershipTests(unittest.TestCase):
    def test_distinct_panels_and_nearby_noise(self):
        starts = [(10, 100), (115, 100), (220, 100)]
        boxes = [(10, 10, 110, 95), (115, 10, 215, 95), (220, 10, 320, 95),
                 (10, 105, 320, 190), (10, 0, 320, 20)]
        self.assertEqual(caption_panel_owners(starts, boxes, max_gap=8), [[0], [1], [2]])

    def test_shared_crop_and_missing_panel_are_visible(self):
        starts = [(10, 100), (115, 100), (220, 100)]
        boxes = [(12, 10, 215, 95)]
        self.assertEqual(caption_panel_owners(starts, boxes, max_gap=8, left_tolerance=3),
                         [[0], [0], []])

class HangingParagraphTests(unittest.TestCase):
    def test_wrapped_note_does_not_start_paragraph_after_number(self):
        # Number at x=36, first-line text and wrapped prose at x=54.
        self.assertFalse(starts_indented_paragraph(54, body_left=54))
        self.assertFalse(starts_indented_paragraph(55, body_left=54))

    def test_genuine_second_paragraph_is_retained(self):
        self.assertTrue(starts_indented_paragraph(66, body_left=54))
        self.assertTrue(starts_indented_paragraph(65.2, body_left=54))

    def test_alternating_page_margins(self):
        for edge in (54.432, 55.488):
            self.assertFalse(starts_indented_paragraph(edge, body_left=edge))
            self.assertTrue(starts_indented_paragraph(edge+12, body_left=edge))

    def test_deeper_hanging_list_uses_its_own_content_edge(self):
        self.assertFalse(starts_indented_paragraph(72, body_left=72))
        self.assertTrue(starts_indented_paragraph(84, body_left=72))

if __name__ == '__main__':
    unittest.main()
