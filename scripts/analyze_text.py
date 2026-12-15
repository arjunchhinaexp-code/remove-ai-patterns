"""Local, descriptive measurements for English prose. Python 3.10+."""

import argparse
import json
import re
from collections import Counter
from pathlib import Path
from statistics import mean, median, pstdev

WORD = re.compile(r"\d+(?:[.,]\d+)*|[^\W\d_]+(?:[’'-][^\W\d_]+)*")
BOUNDARY = re.compile(r"""(?<=[.!?])["'’”)]*\s+""")
TRANSITION = re.compile(
    r"^(?:however|moreover|furthermore|additionally|ultimately|in conclusion|"
    r"as a result|therefore|in addition|nevertheless)\b"
)


def spread(lengths):
    if not lengths:
        return None
    return dict(min=min(lengths), median=median(lengths), max=max(lengths),
                mean=round(mean(lengths), 2), sd=round(pstdev(lengths), 2))


def repeated(items):
    counts = Counter(items)
    return {item: n for item, n in counts.most_common(10) if n > 1}


def analyze(text):
    paragraphs = re.split(r"\n\s*\n", text.strip())
    sentences = []
    paragraph_lengths = []
    for paragraph in paragraphs:
        length = 0
        for part in BOUNDARY.split(paragraph):
            tokens = WORD.findall(part.casefold())
            if tokens:
                sentences.append(tokens)
                length += len(tokens)
        if length:
            paragraph_lengths.append(length)

    words = [word for sentence in sentences for word in sentence]
    openings = [" ".join(sentence[:2]) for sentence in sentences]
    triples = (" ".join(sentence[i:i + 3]) for sentence in sentences
               for i in range(len(sentence) - 2))
    # Equal-sized blocks reduce the effect of document length on diversity.
    blocks = [len(set(words[i:i + 50])) / 50 for i in range(0, len(words) - 49, 50)]
    transitions = sum(bool(TRANSITION.match(" ".join(s))) for s in sentences)
    return {
        "words": len(words),
        "sentences": len(sentences),
        "sentence_words": spread([len(s) for s in sentences]),
        "paragraph_words": spread(paragraph_lengths),
        "mean_unique_fraction_50": round(mean(blocks), 3) if blocks else None,
        "repeated_openings": repeated(openings),
        "repeated_trigrams": repeated(triples),
        "repeated_paragraph_starts": repeated(
            " ".join(WORD.findall(p.casefold())[:3]) for p in paragraphs if WORD.search(p)
        ),
        "transition_starts_per_100_sentences": (
            round(100 * transitions / len(sentences), 2) if sentences else None
        ),
        "punctuation_counts": {mark: text.count(mark) for mark in ",.!?—:;…"},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path)
    parser.add_argument("--revision", type=Path)
    parser.add_argument("--sample", type=Path, action="append", default=[])
    args = parser.parse_args()

    def read(path):
        try:
            return analyze(path.read_text(encoding="utf-8-sig"))
        except (OSError, UnicodeError) as error:
            parser.error(str(error))

    draft = read(args.draft)
    result = {"draft": draft, "samples": [read(path) for path in args.sample]}
    if args.revision:
        revision = read(args.revision)
        result["revision"] = revision
        result["revision_to_draft_words"] = (
            round(revision["words"] / draft["words"], 3) if draft["words"] else None
        )
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
