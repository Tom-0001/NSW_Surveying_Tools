# -*- coding: utf-8 -*-
"""
Created on Tue Jun 30 09:20:16 2026

@author: Tom McDonald
"""

import re
import pymupdf

INPUT_PDF = "DP1329809_S.pdf"
OUTPUT_PDF = "DP1329809_no_draft.pdf"

doc = pymupdf.open(INPUT_PDF)

draft_pattern = re.compile(
    rb"q\s+0\.70711[\s\S]*?\(DRAFT\)Tj[\s\S]*?ET\s+Q\s+Q\s+Q\s*"
)

removed = 0

for page in doc:
    for xref in page.get_contents():
        stream = doc.xref_stream(xref)

        if b"(DRAFT)" not in stream:
            continue

        new_stream, count = draft_pattern.subn(b"", stream)

        if count:
            doc.update_stream(xref, new_stream)
            removed += count
            print(f"Removed DRAFT from content stream xref {xref}")

doc.save(OUTPUT_PDF, garbage=4, deflate=True, clean=True)
doc.close()

print(f"Done. Removed {removed} DRAFT stamp(s).")