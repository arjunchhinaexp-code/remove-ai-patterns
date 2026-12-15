# Content Editor

An AI editing skill for articles, newsletters, social posts, scripts and product copy. It cuts formulaic language while preserving the author's voice, factual qualifiers and direct quotes.

## Try it

Copy this repository into your agent's skills directory as `content-editor`, or paste [SKILL.md](SKILL.md) into your assistant's instructions. Include a draft with your request.

> Use Content Editor to trim generic language from this newsletter. Preserve my humor and return only the edited copy.

For feedback, ask for an **audit**. For explanations, ask for **teach** mode. To **calibrate** the edit, supply a sample of your writing for a similar audience.

## Example

**Draft**

> The numbers speak volumes. Of the 18 shops that finished the pilot, 11 reported fewer returns. We may have caught a seasonal dip. These findings underscore the power of innovation.

**Edit**

> Of the 18 shops that finished the pilot, 11 reported fewer returns. We may have caught a seasonal dip.

The edit preserves who finished the pilot, how the shops described the outcome and the author's uncertainty about the cause.

See [worked examples](references/examples.md) and [research notes](references/research.md). This independent skill draws on public research from Pangram Labs and others. It requires no API key and assigns no authorship score.

## Editorial guides

- [100 editing examples by field](references/field-guide.md) cover 20 genres and professional settings. Compare a draft with a suggested edit and the constraint it must preserve.
- [Reading for craft](references/reading.md) pairs 28 published passages with reasons to keep distinctive choices.
- [Writing standards and evidence](references/research.md) connects each recommendation to sources and limits.
- [Evaluation guide](tests/evaluation.md) covers preservation, scoring, and comparing two edits.

## Local analysis

The optional script uses Python 3.10+ and the standard library. Run it from this directory with your own UTF-8 plain text files.

```sh
python3 scripts/analyze_text.py draft.txt
python3 scripts/analyze_text.py draft.txt --revision edited.txt --sample newsletter.txt
python3 tests/check.py
```

Use one `--sample` per comparable piece. The JSON lists samples in input order. Check repeated openings and three-word sequences in context. Repetition in a recipe may be necessary. Word-count ratios below 1 indicate a shorter revision. A shorter edit can still lose a critical qualification.

Sentence and paragraph lengths use words and population standard deviation. Diversity averages the unique fraction in complete, nonoverlapping blocks of 50 words. Shorter drafts return null for that measure. Paragraphs require blank lines. Sentence splitting approximates English prose using punctuation followed by whitespace. Abbreviations, initials, headings and single-line lists can skew counts. Transition counts use a short English list in the script. Punctuation counts are raw totals. Use comparable lengths and formats.

The tool reads local files and prints results including fragments of the input. Use plain prose without markup or code. The skill also works without Python.
