line = "My AI agent apologized for three pages, then confidently solved the wrong problem — in the wrong accent."
assert 1 <= len(line) <= 280, len(line)
open("/output/entry.txt", "w", encoding="utf-8").write(line)
print(f"wrote {len(line)} chars")
