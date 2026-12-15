# What Pangram measures and how it informed this editor

Pangram Labs offers AI detection for text, images and video. Its text product estimates authorship, including cases where someone used AI to edit a piece. The editorial question for this skill is whether a passage helps a reader understand the writer's point. A detector label cannot answer that question. [Product overview](https://www.pangram.com/) · [Pangram 4.1 model card](https://www.pangram.com/research/model-card/pangram-4-1)

## Three ideas adapted from the research

| Published method | Editorial adaptation |
| --- | --- |
| Pangram uses AI versions of human documents matched for attributes including style, tone and content. | Compare a proposed edit with the original under the same constraints. Prefer the writer's own examples from the same genre when judging voice. |
| Its training process revisits human examples the model misclassified. | Test the editor on lines that look formulaic but work. Use rejected edits as counterexamples to broad rules. |
| The 4.1 model groups token predictions into variable-length passages with estimates for human, AI-assisted and AI-generated writing. | Work locally. Read the surrounding passage, fix the weak span and leave strong material intact. |

These adaptations are editorial choices. The skill uses ordinary language instructions and runs independently of Pangram. [Training overview](https://www.pangram.com/research/how-it-works) · [Original paper](https://arxiv.org/abs/2402.14873) · [Model card](https://www.pangram.com/research/model-card/pangram-4-1)

## What counts as a clue

Pangram publishes nine visible cues. The company explicitly says the extracted cues are separate from the inputs to its flagship classifier. Its corpus comparisons describe how often patterns occur across groups. They cannot establish who wrote an individual passage. [Nine signs of AI writing](https://www.pangram.com/signs-of-ai-writing)

| Cues Pangram reports | Editing question |
| --- | --- |
| Overused phrases and assistant-style openings | Can the reader reach the specific point sooner? |
| Triads and formulaic contrasts | Is every item distinct? Does the comparison change what the reader understands? |
| Markdown and bullet lists | Does the structure help a person scan or complete a task in this channel? |
| Em dashes, unusual Unicode and emojis | Does the mark convey meaning, timing or tone? Would changing it damage the writer's voice or the notation? |

For example, Pangram reports 19 triads per 10,000 words in AI text and five in human text. Both groups use them. Frequency alone gives an editor little reason to change a three-item packing list. [Corpus comparison](https://www.pangram.com/signs-of-ai-writing)

Jenna Russell, Marzena Karpinska and Mohit Iyyer studied readers judging 300 English nonfiction articles. Their analysis of reader explanations includes originality, clarity, introductions and conclusions alongside vocabulary. The study concerns judgments about authorship in that setting. It offers no universal style prescription or performance estimate for this editor. [Paper and examples, especially the appendix](https://arxiv.org/abs/2501.15654)

Pangram's examples of automated paraphrasing include changed quotations, lost details and distorted meaning. This motivates a final comparison against the source. The editor has no target detector score. [Humanizer examples](https://www.pangram.com/blog/ai-humanizers-the-slop-2-problem)

## Evidence behind the second edition

| Evidence and boundary | Design decision |
| --- | --- |
| [Pangram technical report, §4](https://arxiv.org/abs/2402.14873) pairs documents and revisits false positives. Its objective is classification. | Pair each edit challenge with a preservation check. Include a separate set of authentic passages that should survive. |
| [EditLens](https://arxiv.org/abs/2510.03154) uses similarity to estimate how much editing took place. | Track compression as a description of the edit. It cannot tell whether a single deleted “may” changed the promise. |
| [DAMAGE, §4](https://arxiv.org/abs/2501.03437) qualitatively examined 19 paraphrasing tools. Its examples include invented citations and nonsensical language. | Trace each new claim and citation back to a source. Preserve the exact text of quotations. |
| [Kobak et al.](https://arxiv.org/abs/2406.07016) studied vocabulary shifts across over 15 million biomedical abstracts from 2010–2024. This is population evidence in one field. | Compare comparable genres. Treat word frequency as a lead for review. Keep precise field terms even when common. |
| [Liang et al.](https://arxiv.org/abs/2304.02819) found high false positives on 91 TOEFL essays under seven then-current detectors. This study does not evaluate today's Pangram. | Protect plain vocabulary, regional phrasing and multilingual writers' voices. Increasing vocabulary variety can harm precision. |
| [CoEdIT](https://arxiv.org/abs/2305.09857) studied targeted instructions at mainly sentence scale. The authors flag longer sequences as a limitation. | Specify one edit goal per pass, then reread the whole piece for duplicated claims, lost setup and broken references. |
| [Russell et al., limitations and appendix](https://arxiv.org/abs/2501.15654) used edited American English nonfiction. Their readers discussed predictable openings and endings. | Include reader and genre checks before applying any advice to dialogue, poetry, instructions or social posts. |
| [Zheng et al., §3](https://arxiv.org/abs/2306.05685) report order and verbosity effects in model judgments of chat responses. Effects in this editing task are unmeasured. | Blind comparisons, reverse order and record ties. The suggested editorial rubric has no validated weights. |

## Writing standards applied by field

These are practitioner guidelines and conventions. The examples in the field guide are original exercises. Prefer the user's supplied house rules where styles differ.

- **Public instructions.** Name the responsible person when known. “You may appeal” gives a choice. “You must appeal” invents a duty. Keep the distinction between permission, duty and prediction. [US National Archives, Principles of Clear Writing](https://www.archives.gov/federal-register/write/legal-docs/clear-writing.html)
- **Financial disclosure.** Give the investor the fee, trigger, timing and exceptions in familiar words. A strong verb can remove a long noun phrase. A shorter disclaimer can change liability. [SEC, A Plain English Handbook, chapters 5–7](https://www.sec.gov/pdf/handbook.pdf)
- **Technical procedures.** Set context before the step, lead with the action and distinguish optional work. Preserve parallel verbs in steps. [Google developer documentation style guide](https://developers.google.com/style/procedures)
- **Specifications.** In a standard that uses RFC 2119, MUST is absolute, SHOULD permits justified exceptions and MAY grants an option. Preserve the original keyword and scope. [RFC 2119, §§1–5](https://www.rfc-editor.org/rfc/rfc2119.txt)
- **Interfaces.** Put the choice or recovery action where a skimming reader will see it. Read it aloud. Brevity gives way to irreversible consequences and eligibility conditions. [Microsoft Writing Style Guide](https://learn.microsoft.com/en-us/style-guide/top-10-tips-style-voice)
- **Web accessibility.** Keep descriptive links, informative headings, alternatives for images and clear instructions. “Download the fare table (PDF)” remains meaningful when read outside the paragraph. [W3C WAI, Writing for Web Accessibility](https://www.w3.org/WAI/tips/writing/)

The rules and exercises are proposed editorial practices. Their effectiveness still needs testing with the intended readers.
