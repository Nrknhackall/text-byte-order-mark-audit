import unittest
import tempfile
from pathlib import Path
from text_byte_order_mark_audit import inspect_bytes, inspect_file

class BomTests(unittest.TestCase):
    def test_utf8_bom(self):
        self.assertEqual(inspect_bytes(b"\xef\xbb\xbfabc")["encoding"], "UTF-8")
    def test_utf16_boms(self):
        self.assertEqual(inspect_bytes(b"\xff\xfeA\x00")["encoding"], "UTF-16 LE")
        self.assertEqual(inspect_bytes(b"\xfe\xff\x00A")["encoding"], "UTF-16 BE")
    def test_utf32_precedes_utf16_prefix(self):
        self.assertEqual(inspect_bytes(b"\xff\xfe\x00\x00x")["encoding"], "UTF-32 LE")
        self.assertEqual(inspect_bytes(b"\x00\x00\xfe\xffx")["encoding"], "UTF-32 BE")
    def test_no_bom_and_empty(self):
        self.assertIsNone(inspect_bytes(b"text")["encoding"])
        self.assertFalse(inspect_bytes(b"")["hasBom"])
    def test_payload_bytes(self):
        self.assertEqual(inspect_bytes(b"\xef\xbb\xbfabc")["payloadBytes"], 3)

    def test_file_payload_bytes_use_full_file_length(self):
        with tempfile.TemporaryDirectory() as td:
            plain = Path(td) / "plain.txt"
            with_bom = Path(td) / "with-bom.txt"
            plain.write_bytes(b"abcdefghij")
            with_bom.write_bytes(b"\xef\xbb\xbfabcdefghij")
            self.assertEqual(inspect_file(plain)["payloadBytes"], 10)
            self.assertEqual(inspect_file(with_bom)["payloadBytes"], 10)

if __name__ == "__main__": unittest.main()
