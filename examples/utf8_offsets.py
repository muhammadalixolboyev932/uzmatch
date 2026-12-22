"""Convert Python match positions to UTF-8 byte offsets for file indexing.

Python string indices count Unicode code points, whereas UTF-8 byte offsets
count encoded bytes, so multi-byte characters like the train emoji (4 bytes)
and Cyrillic letters (2 bytes each) make byte ranges differ from Python spans.
"""

from uzmatch import Match, finditer


def utf8_offset(text: str, python_index: int) -> int:
    """Return the UTF-8 byte offset for a Python string index."""
    return len(text[:python_index].encode("utf-8"))


def utf8_span(text: str, match: Match) -> tuple[int, int]:
    """Return a match's Python span as a half-open UTF-8 byte range [start, end)."""
    return utf8_offset(text, match.start), utf8_offset(text, match.end)


def main() -> None:
    text = "🚆 Тошкент | Toshkent"
    original = text
    encoded = text.encode("utf-8")

    matches = list(finditer(text, "toshkent"))
    byte_ranges: list[tuple[int, int]] = []
    for match in matches:
        start, end = utf8_span(text, match)
        byte_ranges.append((start, end))
        print(f"{match.text!r}: Python [{match.start}:{match.end}] UTF-8 [{start}, {end})")
        assert encoded[start:end].decode("utf-8") == match.text

    assert byte_ranges == [(5, 19), (22, 30)]
    assert text == original

    assert list(finditer(text, "samarqand")) == []
    print("no match: 'samarqand' -> []")


if __name__ == "__main__":
    main()
