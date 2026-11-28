# Text Byte Order Mark Audit

Inspect the first bytes of one or more files and report a recognized UTF-8, UTF-16, or UTF-32 BOM. UTF-32 signatures are checked before their UTF-16 prefixes. No file contents are changed and no encoding is guessed when a BOM is absent.

```powershell
python text_byte_order_mark_audit.py notes.txt
python text_byte_order_mark_audit.py *.txt
```

Reports JSON with signature bytes and payload length. Requires Python 3.10+; standard library only.

Run tests with `python -m unittest discover -s tests -v`.
