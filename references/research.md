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
