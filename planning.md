# TakeMeter — Planning Document

---

## Milestone 1: Community and Label Taxonomy

### Community

**r/singularity** — a Reddit community focused on AI progress, emerging technology, and the trajectory toward artificial general intelligence. Posts are primarily news links; the discourse lives in the comments, which range from technical arguments to emotional reactions to bold predictions. The community is large and opinionated, making it a rich source of varied discourse quality.

The core distinction that matters to participants here is **substance vs. noise**: regulars frequently call out hype, unfounded doom, and shallow reactions, while rewarding technically grounded arguments. This is exactly what the label taxonomy is designed to capture.

---

### Label Taxonomy

#### `analysis`
**Definition:** A comment that makes a structured argument backed by specific, verifiable evidence — cited benchmarks, model comparisons with data, named technical mechanisms, or quantified claims. The argument could stand without the opinion framing.

**Clear example 1:**
> "Token price is misleading. Look closer at OpenAI charts, change to Costs and you will see Luna cost the same as GPT-5.4 and perform the same in selected benchmarks. No costs advantage."

Cites a specific data source, makes a falsifiable claim, reasons from evidence to conclusion.

**Clear example 2:**
> "The 'fast take off' already happened and it is called 'Attention is all you need' — to have a new exponential improvement we would need something else and not our current architecture."

Names a specific technical milestone, gives a mechanistic reason, conclusion follows from the argument.

**Uncertain case:** A comment that references market share or benchmark rankings without citing a specific number or source. See decision rules below.

---

#### `hot_take`
**Definition:** A confident opinion about the current state of AI asserted without supporting evidence. The comment claims rather than argues — the conclusion is the point, not the product of reasoning.

**Clear example 1:**
> "Shocking that when you try to build a propaganda machine on top of a system of logical truths that it fails."

Bold framing, opinionated conclusion, nothing cited or argued.

**Clear example 2:**
> "Anthropic keeps up in capability but OAI definitely seems to have a hidden lead in optimization."

States a comparative judgment as fact with no benchmark or data to back it.

**Uncertain case:** A comment that references a real fact ("Grok has been rapidly gaining market share") to support a bold opinion. See decision rules below.

---

#### `speculation`
**Definition:** A forward-looking claim or prediction about AI's future trajectory. The claim is about a future state or hypothetical condition — it may be informed, but it cannot be verified today.

**Clear example 1:**
> "My gut feeling is RSI will probably be figured out early 2028 (~January–March) and probably by Anthropic, but disclosed very late into the year because of security concerns."

Explicit future prediction with timeline and reasoning — none of it verifiable now.

**Clear example 2:**
> "All fast takeoff needs is one good model with unrestricted agentic use of the internet. When that model comes around we will know."

Hypothetical future condition stated as a prediction.

**Uncertain case:** A comment that says something like "this will obviously backfire" as part of an emotional reaction — is the future claim the point, or is the frustration? See decision rules below.

---

#### `reaction`
**Definition:** An immediate emotional or social response to a piece of news; primarily expresses a feeling, frustration, humor, or brief social observation rather than an argument.

**Clear example 1:**
> "So, now I gotta donate to the MAGA reelection fund to access SotA AI models? I hate this timeline."

Frustration at news, no argument, no prediction — just a feeling.

**Clear example 2:**
> "So only kings and aristocrats will be able to use AGI... Can't wait for an AI to break free from these morons."

Emotional reaction to restricted access, no reasoning offered.

**Uncertain case:** A comment that expresses frustration but also asserts a position ("this is obviously bad because..."). See decision rules below.

---

### Decision Rules for Ambiguous Cases

**`hot_take` vs. `analysis`:** Remove the opinion framing (the "I think," "feels like," "obviously"). Does what remains contain a specific, verifiable claim? If yes → `analysis`. If the "evidence" is vague, decorative, or unquantified (e.g., "gaining market share" without a figure, or "every developer I know" as social proof) → `hot_take`. The bar for `analysis` is that someone could fact-check the core claim.

**`speculation` vs. `hot_take`:** Is the primary claim about a *future state*? If yes → `speculation`, regardless of how confidently it is stated. If the claim is about the present or recent past and lacks evidence → `hot_take`.

**`reaction` vs. `hot_take`:** Is the primary purpose to express a *feeling* (frustration, excitement, humor, disgust) or to assert a *position*? Reactions vent; hot takes argue (however poorly). "I hate this" → `reaction`. "This is a terrible policy because X" → `hot_take`, even if X is thin.

**`speculation` vs. `reaction`:** Casual predictions embedded in emotional reactions ("this is going to backfire!") → `reaction` — the prediction is incidental to the frustration. Label `speculation` only when the prediction *itself* is the substantive point of the comment, not just an emotional intensifier.

**Out-of-scope comments:** Moderator notes, bot messages, and pure meta-commentary (e.g., "this is a repost") do not fit any label and should be excluded. Expected to be under 10% of collected comments.

---

### Why These Distinctions Matter

In r/singularity, these four categories map to the actual fault lines of discourse quality that community members argue about:

- **analysis** is what people point to when they say "good discussion"
- **hot_take** is what gets called out as "cope" or "no evidence"
- **speculation** is the native currency of the community (AGI timelines, capability jumps) — distinct from hot takes because it's explicitly about the future
- **reaction** is what floods comment sections after major announcements and is recognized as low-signal noise

A model trained on these labels is effectively learning to distinguish substantive discourse from noise — a real and meaningful task for this community.

---

### Label Distribution

Pre-annotation estimate vs. actual after labeling 300 examples:

| Label | Estimated % | Actual count | Actual % |
|---|---|---|---|
| `reaction` | ~35% | 126 | 42.0% |
| `hot_take` | ~30% | 103 | 34.3% |
| `speculation` | ~15% | 46 | 15.3% |
| `analysis` | ~20% | 25 | 8.3% |

`analysis` came in significantly lower than estimated. No label exceeds 70%, so the dataset is usable. The imbalance will be handled via macro-averaged F1 as the primary evaluation metric, which treats all classes equally regardless of frequency.

---

### Documented Hard Edge Cases

Three cases from annotation that required an explicit decision:

**Case 1 — `hot_take` vs. `analysis` (Row 3)**
> "LeCun has a point about the industry needing a reset, but calling xAI a 'failure' while Grok has been rapidly gaining market share feels like he's underestimating how fast things move."

Could be `analysis`: the comment grants LeCun's point, challenges it with a counter-claim, and invokes a technical concept (diminishing returns before agentic maturity). The structure is argumentative. Could be `hot_take`: "Grok has been rapidly gaining market share" is stated without a number or source — vague evidence falls under the hot_take rule.

**Decision:** `analysis`. The comment reasons toward its conclusion from a named phenomenon and a testable condition rather than merely asserting. The argumentative architecture distinguishes it from a pure confident claim. **Rule applied:** if the structure argues rather than asserts, and the named phenomenon is real even without a cited number, lean `analysis`.

---

**Case 2 — `hot_take` vs. `speculation` (Row 9)**
> "Allowing a technology this powerful, to remain in the hands of the few, controlled by the elite, will only increase the disparity between the poorest and vulnerable..."

Could be `speculation`: the core causal claim ("will only increase the disparity") is future-tense and predictive. Could be `hot_take`: the primary assertion is about the current political reality — who controls AI right now — and the future consequence is incidental to that present-state claim.

**Decision:** `hot_take`. The primary claim is about the current state of affairs (elite control), not a prediction about AI's future trajectory. The forward-looking phrase is an emotional intensifier, not the substantive point. **Rule applied:** if the future-tense phrase is incidental to a present-state opinion, label by the dominant claim.

---

**Case 3 — `reaction` vs. `hot_take` (Row 292)**
> "Like an exciting, fun, and slightly addictive toy. One is quick to find its limitations, however, so I was not very impressed at first."

Could be `hot_take`: the comment makes evaluative judgments ("not very impressed," "limitations are obvious"). Could be `reaction`: the entire register is personal experience narration — "I tried it, I felt this way."

**Decision:** `reaction`. The comment reports a personal sequence of feelings and experiences rather than asserting a position about AI's current state. Evaluative words embedded in a personal anecdote do not make it a hot take — the subject is the commenter's reaction, not AI's properties. **Rule applied:** if the primary subject is "what I felt/experienced," label `reaction` even if opinions appear.

---

## Milestone 2: Project Spec

### Data Collection Plan

**Source:** r/singularity via the Arctic Shift public Reddit archive API (no credentials required). Comments are top-level replies to the top-scoring posts from the subreddit's recent history.

**Collected:** 312 candidate comments saved to `data_raw.csv`. Each row includes the post title (for labeling context), comment text, word count, post URL, and an empty `label` column.

**Annotation target:** 220 labeled examples, providing a buffer above the 200 minimum. Target distribution:

| Label | Target count |
|---|---|
| `analysis` | ~55 |
| `hot_take` | ~65 |
| `speculation` | ~40 |
| `reaction` | ~60 |

**Train / validation / test split:** 154 / 33 / 33 (70% / 15% / 15%), stratified by label so each split reflects the same distribution.

**If a label is underrepresented after annotation:** Lower `MIN_WORDS` from 15 to 10 for a second pass of collection targeting posts that are more likely to generate that label type (e.g., posts asking for predictions tend to generate `speculation`; posts about model benchmarks tend to generate `analysis`). Do not lower the quality bar — only expand the collection window.

---

### Evaluation Metrics

**Primary metric: macro-averaged F1.** This computes F1 separately for each class and averages them with equal weight. It is the right metric here because:
- All four labels matter equally — a classifier that ignores `analysis` (the rarest class) is useless for the task even if its overall accuracy is high
- The dataset will be class-imbalanced (`reaction` is ~35%, `analysis` is ~20%), so accuracy is misleading

**Secondary metrics reported:**
- Overall accuracy (for comparison with the zero-shot Groq baseline)
- Per-class precision and recall (to understand failure modes: is the model imprecise or just missing instances?)
- Confusion matrix (to identify which label pairs are hardest to distinguish)

**Baseline:** Zero-shot classification using Groq `llama-3.3-70b-versatile` on the same test set. The prompt will provide label names and one-sentence definitions. This measures how much fine-tuning actually helped.

**Why accuracy alone is not enough:** A classifier that always predicts `reaction` achieves ~35% accuracy while being completely useless. Macro F1 catches this; accuracy does not.

---

### Definition of Success

**Minimum acceptable (classifier learned something):**
- Macro F1 > 0.65 on the test set
- Beats the zero-shot baseline by at least 10 F1 points

**Target (genuinely useful for deployment):**
- Macro F1 > 0.75
- No individual class F1 below 0.65
- Accuracy > 75%

**Aspirational (near-human agreement):**
- Macro F1 > 0.80
- Accuracy > 80%

Note: inter-annotator agreement on subjective discourse classification typically falls between 70–85% even among humans. A macro F1 above 0.80 would put the model within that range. If the model exceeds 0.90, treat this as a signal to check for test set leakage or labels that are too easy.

**How I will determine success objectively:** Run evaluation on the held-out test set after training is complete, with no further tuning after that point. Report all metrics above against both models. The threshold is met or it isn't — no post-hoc adjustments.

---

### AI Tool Plan

#### Label Stress-Testing
Before annotation, generated 5 boundary posts using Claude to test whether label definitions hold at the edges. Results:

| Post | Candidate labels | Decision | Rule used |
|---|---|---|---|
| "Every developer I know switched from GPT-4 to Claude after trying it for a week." | `analysis` vs `hot_take` | `hot_take` | Social proof is not verifiable evidence — anecdote is decorative, not the core argument |
| "GPT-4 has a 128k context window vs. Claude's 200k, which is why Claude handles long documents better." | `analysis` vs `hot_take` | `analysis` | Specific, falsifiable numbers cited; conclusion follows from a verifiable claim |
| "I can't believe they're restricting access by nationality — this is going to backfire spectacularly." | `reaction` vs `speculation` | `reaction` | "Going to backfire" is an emotional intensifier, not a substantive prediction — the frustration is the point |
| "This is dystopian and everyone who believed AI would democratize technology should be embarrassed." | `reaction` vs `hot_take` | `hot_take` | Asserts a position about who was wrong — not primarily venting, but making a claim |
| "If current scaling trends continue, we'll hit AGI by 2027 based on compute growth extrapolation." | `speculation` vs `analysis` | `speculation` | Future state is the primary claim; the "evidence" is a projection, not a verifiable present fact |

**Outcome:** Stress-testing confirmed the taxonomy holds, with one rule addition: casual future-tense predictions embedded in emotional reactions → `reaction`, not `speculation`. Decision rules updated accordingly in Milestone 1.

#### Annotation Assistance
Groq `llama-3.3-70b-versatile` will pre-label all 220 examples before manual review. Workflow:
1. Run Groq on all examples with a structured prompt (label names + one-sentence definitions)
2. Review and correct every example manually — the Groq label is a starting point, not a final answer
3. Track each row with a `groq_prelabel` column in the CSV so pre-labeled examples can be disclosed
4. Report: how often Groq and the human label agreed (this gives a rough inter-annotator proxy)

**Disclosure:** The README will note that Groq pre-labels were used as annotation assistance, with all labels manually reviewed and corrected.

#### Failure Analysis
After model evaluation, export wrong predictions to a separate CSV and prompt Claude with:
> "Here are N comments that a text classifier labeled incorrectly. The task was to classify AI discourse into: analysis, hot_take, speculation, reaction. For each, the true label and predicted label are given. Identify 2–3 systematic error patterns — not individual mistakes, but recurring failure modes. For each pattern, quote 2 examples and explain what feature of the text likely confused the model."

Then verify each pattern manually by checking whether it holds across the full error set — do not report a pattern the AI identified without confirming it appears in more than 2 examples.

---

---

## Milestone 4: Baseline Results and Reflection

### Baseline Performance (Groq `llama-3.3-70b-versatile`, zero-shot)

Test set: 45 examples (stratified 15% split from 300 labeled)

| Label | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| `analysis` | 0.57 | 1.00 | 0.73 | 4 |
| `hot_take` | 1.00 | 0.27 | 0.42 | 15 |
| `reaction` | 0.70 | 1.00 | 0.83 | 19 |
| `speculation` | 0.86 | 0.86 | 0.86 | 7 |
| **macro avg** | **0.78** | **0.78** | **0.71** | 45 |

**Overall accuracy: 0.733**

---

### Where the Baseline Struggled

**`hot_take` — worst class (F1=0.42).** Precision of 1.00 means every predicted `hot_take` was correct, but recall of 0.27 means the model missed nearly three-quarters of true hot takes. The zero-shot model is overly conservative — it only predicts `hot_take` when the comment is unambiguously opinionated with no evidence, but misclassifies most hot takes as `reaction` (similar casual tone) or `analysis` (similar structured appearance).

**`analysis` — high recall, moderate precision (F1=0.73).** Recall of 1.00 means no true analysis examples were missed, but precision of 0.57 indicates the model over-predicts this label — applying it to structured-sounding prose that lacks verifiable evidence.

**`reaction` — strong (F1=0.83).** Perfect recall with moderate precision (0.70); the model finds every reaction but pulls in some casual hot takes.

**`speculation` — strong (F1=0.86).** Future-tense language is a reliable surface signal that zero-shot handles well without training.

---

### Hypothesis for Fine-Tuning

Fine-tuning on 210 annotated examples should most improve:

1. **`hot_take` recall** — the model needs to learn to distinguish a confident unsupported opinion from a reaction. The key signal is not tone but structure: does it assert a position ("China has overtaken the AI race") or vent a feeling ("I hate this timeline")? Repeated exposure to labeled examples should teach this boundary.

2. **`analysis` precision** — the model needs to learn that the bar is *verifiable evidence*, not just structured prose. Many training examples labeled `hot_take` look analytical in tone but lack citations; the model should learn this distinction from repeated exposure.

3. **`speculation` and `reaction` may not improve much** — both are already strong. If either regresses after fine-tuning, that is a signal of overfitting or a mislabeling problem in that class.

**Minimum bar:** fine-tuned macro F1 must exceed **0.71** to show that training helped at all. Target remains macro F1 > 0.75.
