"""Inspect a file's leading byte-order mark without modifying it."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path

BOMS = ((b"\x00\x00\xfe\xff", "UTF-32 BE"), (b"\xff\xfe\x00\x00", "UTF-32 LE"),
        (b"\xef\xbb\xbf", "UTF-8"), (b"\xfe\xff", "UTF-16 BE"), (b"\xff\xfe", "UTF-16 LE"))

def inspect_bytes(data: bytes) -> dict[str, object]:
    for signature, encoding in BOMS:
        if data.startswith(signature):
            return {"hasBom": True, "encoding": encoding, "signatureHex": signature.hex(" ").upper(), "payloadBytes": len(data) - len(signature)}
    return {"hasBom": False, "encoding": None, "signatureHex": None, "payloadBytes": len(data)}

def inspect_file(path: Path) -> dict[str, object]:
    with path.open("rb") as stream:
        prefix = stream.read(4)
        size = os.fstat(stream.fileno()).st_size
    result = inspect_bytes(prefix)
    signature = bytes.fromhex(result["signatureHex"]) if result["signatureHex"] else b""
    result["payloadBytes"] = size - len(signature)
    result.update({"file": str(path), "sizeBytes": size})
    return result

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Report a text file's BOM signature and byte length.")
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args(argv)
    try:
        reports = [inspect_file(path) for path in args.files]
    except OSError as exc:
        parser.error(str(exc))
    print(json.dumps(reports[0] if len(reports) == 1 else reports, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
