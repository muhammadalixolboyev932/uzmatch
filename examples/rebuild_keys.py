"""Rebuild stored search keys after upgrading to UzMatch 0.3.0.

Run with python -m examples.rebuild_keys. Keep the original labels:
a shared key cannot tell us which spelling or script produced it.
"""

from uzmatch import search_key


def rebuild_keys(labels: dict[int, str]) -> dict[str, list[int]]:
    """Build a fresh index so another rebuild never appends duplicate IDs."""
    index: dict[str, list[int]] = {}
    for record_id, label in labels.items():
        index.setdefault(search_key(label), []).append(record_id)
    return index


def main() -> None:
    labels = {101: "Özbekiston", 102: "Ўзбекистон", 103: "Toşkent"}
    index = rebuild_keys(labels)
    assert rebuild_keys(labels) == index

    # Query with a third spelling and retrieve both original records.
    ids = index[search_key("Oʻzbekiston")]
    assert ids == [101, 102]
    assert index[search_key("Тошкент")] == [103]
    for record_id in ids:
        print(record_id, labels[record_id])


if __name__ == "__main__":
    main()
