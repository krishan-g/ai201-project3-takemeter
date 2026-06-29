# TakeMeter

**AI201 Project 3 — Text Classification**
Community: r/singularity | Labels: `analysis`, `hot_take`, `reaction`, `speculation`

---

## What This Project Does

TakeMeter is a fine-tuned text classifier that evaluates discourse quality in r/singularity, a Reddit community focused on AI progress and the trajectory toward artificial general intelligence. Given a comment from the subreddit, the model assigns one of four labels reflecting the comment's rhetorical role: whether it makes a reasoned argument, asserts an opinion without evidence, makes a future prediction, or expresses an emotional reaction.

The goal is to distinguish **substantive discourse** from **noise** — a distinction that community members themselves actively make and argue about when calling out hype, doomer predictions with no reasoning, or shallow reactions.

---

## Community: r/singularity

r/singularity is a large Reddit community (~750k members) built around discussion of AI progress, emerging technology, and the path toward AGI. Posts are typically news links; the discourse lives in the comments, which span a wide range: technically grounded arguments, emotional reactions, speculative predictions, and confident opinions with no evidence.

The core tension that drives discourse here is **substance vs. noise**. Regulars frequently call out unfounded claims while rewarding comments that cite evidence or make specific, falsifiable arguments. This is precisely what the label taxonomy is designed to capture.

---

## Label Taxonomy

**`analysis`** — A comment that makes a structured argument backed by specific, verifiable evidence — cited benchmarks, named technical mechanisms, or quantified claims. The argument could stand without the opinion framing.

> "Token price is misleading. Look closer at OpenAI charts, change to Costs and you will see Luna cost the same as GPT-5.4 and perform the same in selected benchmarks. No costs advantage."

> "The 'fast take off' already happened and it is called 'Attention is all you need' — to have a new exponential improvement we would need something else and not our current architecture."

**`hot_take`** — A confident opinion about the current state of AI asserted without supporting evidence. The comment claims rather than argues — the conclusion is the point, not the product of reasoning.

> "Shocking that when you try to build a propaganda machine on top of a system of logical truths that it fails."

> "Anthropic keeps up in capability but OAI definitely seems to have a hidden lead in optimization."

**`speculation`** — A forward-looking claim or prediction about AI's future trajectory that cannot be verified today. The claim may be informed, but it is about a future or hypothetical state.

> "My gut feeling is RSI will probably be figured out early 2028 (~January–March) and probably by Anthropic, but disclosed very late into the year because of security concerns."

> "All fast take off needs is one good model with unrestricted agentic use of the internet. When that model comes around we will know."

**`reaction`** — An immediate emotional or social response to a piece of news — primarily expresses a feeling, frustration, humor, or brief social observation rather than an argument.

> "So, now I gotta donate to the MAGA reelection fund to access SotA AI models? I hate this timeline."

> "So only kings and aristocrats will be able to use AGI... Can't wait for an AI to break free from these morons."

**Key decision rules for ambiguous cases:**

- `hot_take` vs. `analysis`: If the core claim is specifically falsifiable (cites a number, names a mechanism), it's `analysis`. Vague social proof ("everyone I know uses Claude") is `hot_take`.
- `hot_take` vs. `reaction`: If the comment asserts a position ("this policy is wrong because X"), it's `hot_take`. If it vents a feeling ("I hate this timeline"), it's `reaction`.
- `speculation` vs. `reaction`: Casual future-tense intensifiers embedded in an emotional reaction ("this is going to backfire!") are `reaction` — the prediction must be the substantive point to qualify as `speculation`.

---

## Data Collection

**Source:** r/singularity via the Arctic Shift public Reddit archive API (no credentials required).
**Method:** Top 100 posts by score, top-level comments only, filtered to ≥15 words. Raw output: 312 comments.
**After cleaning:** 300 labeled examples (12 removed for data quality: bot messages, pure meta-commentary).

**Label distribution (final):**

| Label | Count | % |
|---|---|---|
| `reaction` | 126 | 42.0% |
| `hot_take` | 103 | 34.3% |
| `speculation` | 46 | 15.3% |
| `analysis` | 25 | 8.3% |

`analysis` came in significantly lower than the pre-annotation estimate of ~20%. This imbalance directly affected fine-tuning performance (see Evaluation).

**Train / validation / test split:** 210 / 45 / 45 (70% / 15% / 15%), stratified by label.

### Hard Annotation Cases

Three cases that required an explicit labeling decision:

**Case 1 — `hot_take` vs. `analysis`**
> "LeCun has a point about the industry needing a reset, but calling xAI a 'failure' while Grok has been rapidly gaining market share feels like he's underestimating how fast things move."

**Decision: `analysis`.** The comment grants LeCun's point, challenges it with a counter-claim, and invokes a testable condition (market share growth). The argumentative structure — reasoning toward a conclusion from named evidence — distinguishes it from a pure confident assertion, even though "rapidly gaining market share" is stated without a specific number.

**Case 2 — `hot_take` vs. `speculation`**
> "Allowing a technology this powerful, to remain in the hands of the few, controlled by the elite, will only increase the disparity between the poorest and vulnerable..."

**Decision: `hot_take`.** The phrase "will only increase the disparity" is future-tense, but the substantive claim is about the present state of affairs — who controls AI right now. The forward-looking language is an emotional intensifier attached to a present-state opinion, not a prediction that stands on its own.

**Case 3 — `reaction` vs. `hot_take`**
> "Like an exciting, fun, and slightly addictive toy. One is quick to find its limitations, however, so I was not very impressed at first."

**Decision: `reaction`.** The comment narrates a personal sequence of feelings ("I was not very impressed") rather than asserting a position about AI's current state. Evaluative words embedded in personal experience do not make it a hot take — the subject is what the commenter felt, not a claim about the technology.

---

## Models

### Baseline: Groq `llama-3.3-70b-versatile` (zero-shot)

A zero-shot prompt providing label names, one-sentence definitions, and one example per label. The model was asked to output only the label name with no explanation.

### Fine-Tuned: `distilbert-base-uncased`

Fine-tuned on the 210-example training split using the HuggingFace `Trainer` API on a Google Colab T4 GPU.

**Hyperparameters changed from defaults:**
- Epochs: **5** (default: 3) — more passes through rare classes given the imbalanced distribution
- Learning rate: **3e-5** (default: 2e-5) — slightly faster convergence on a small dataset

All other settings (batch size 16, weight decay 0.01, warmup 50 steps) were left at defaults.

---

## Evaluation Results

### Baseline — Groq `llama-3.3-70b-versatile` (zero-shot)

**Overall accuracy: 0.733**

| Label | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| `analysis` | 0.57 | 1.00 | 0.73 | 4 |
| `hot_take` | 1.00 | 0.27 | 0.42 | 15 |
| `reaction` | 0.70 | 1.00 | 0.83 | 19 |
| `speculation` | 0.86 | 0.86 | 0.86 | 7 |
| **macro avg** | **0.78** | **0.78** | **0.71** | **45** |

### Fine-Tuned — `distilbert-base-uncased`

**Overall accuracy: 0.511**

| Label | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| `analysis` | 0.00 | 0.00 | 0.00 | 4 |
| `hot_take` | 0.41 | 0.87 | 0.55 | 15 |
| `reaction` | 0.77 | 0.53 | 0.62 | 19 |
| `speculation` | 0.00 | 0.00 | 0.00 | 7 |
| **macro avg** | **0.29** | **0.35** | **0.29** | **45** |

### Comparison

| Model | Accuracy | Macro F1 |
|---|---|---|
| Zero-shot baseline (Groq) | 0.733 | 0.71 |
| Fine-tuned DistilBERT | 0.511 | 0.29 |

The fine-tuned model performs worse than the zero-shot baseline. See Error Analysis for the diagnosis.

### Confusion Matrix — Fine-Tuned Model (Test Set)

Rows are true labels; columns are predicted labels. Diagonal = correct predictions.

| | → `analysis` | → `hot_take` | → `reaction` | → `speculation` |
|---|---|---|---|---|
| **`analysis`** | 0 | 4 | 0 | 0 |
| **`hot_take`** | 0 | 13 | 2 | 0 |
| **`reaction`** | 0 | 9 | 10 | 0 |
| **`speculation`** | 0 | 6 | 1 | 0 |

The model never predicts `analysis` or `speculation`. All errors redirect to `hot_take` or `reaction`.

![Confusion Matrix](confusion_matrix.png)

---

## Error Analysis

### Dominant Failure Mode: Collapse of Minority Classes

The fine-tuned model learned to predict only `hot_take` and `reaction`, ignoring `analysis` and `speculation` entirely. This is a direct consequence of class imbalance: `analysis` had only 18 training examples (8.6%) and `speculation` had 32 (15.2%), versus 88 for `reaction` (41.9%). Without correcting for this imbalance, the model minimized loss by defaulting to the two most frequent classes.

The confusion matrix shows a clear directional bias: `speculation` was overwhelmingly predicted as `hot_take` (6/7 cases), and `reaction` was heavily pulled toward `hot_take` (9/19 misclassified). The model appears to have learned that confident or assertive language → `hot_take`, regardless of whether the comment is a prediction, a reaction, or a genuine hot take.

### Wrong Prediction 1 — `speculation` predicted as `hot_take`

> "All fast take off needs is one good model with unrestricted agentic use of the internet. When that model comes around we will know."

**True:** `speculation` | **Predicted:** `hot_take` (confidence: 0.42)

This comment is a prediction about a future condition ("when that model comes around"), squarely fitting `speculation`. The model predicted `hot_take` because the assertive framing ("All fast takeoff needs is...") reads as a confident present-tense claim. The temporal marker is subtle — the model weighted declarative sentence structure more heavily than the future-tense signal. This is a **data distribution problem**: with only 32 speculation training examples, the model never learned that confident future-tense claims belong to `speculation` rather than `hot_take`.

### Wrong Prediction 2 — `analysis` predicted as `hot_take`

> "I'll answer through the lens of an AI security engineer and web-app reviewer. My take: MachineWonder / Machine Readers is a clever literary AI-agent honeypot, not a serious alignment experiment. [...]"

**True:** `analysis` | **Predicted:** `hot_take` (confidence: 0.40)

This is a detailed technical comment from a domain expert making specific assessments. It should be `analysis`. The model predicted `hot_take` because the opinionated phrasing ("is a clever literary honeypot, not a serious experiment") looks like a confident unsupported assertion on the surface. The model cannot read past the opinion framing to the domain expertise and specific technical claims underneath. With only 18 analysis training examples, it never learned that expert-framed assessments with specific claims are `analysis`, not `hot_take`.

### Wrong Prediction 3 — `reaction` predicted as `hot_take`

> "To be clear this is NOT Fable 5, the general release, this is Mythos 5, only to the approved top US companies."

**True:** `reaction` | **Predicted:** `hot_take` (confidence: 0.45)

This comment is a factual correction in response to a news post — the commenter is clarifying a misreading, not asserting an opinion. It belongs to `reaction`. The model predicted `hot_take` because the corrective phrasing ("To be clear...") sounds like an assertive confident claim. This failure is the most common pattern in the errors: 9 of 19 test `reaction` examples were predicted as `hot_take`. The model learned that confident or corrective tone signals `hot_take`, without learning that the primary *purpose* of the comment — reacting, correcting, venting — determines the label.

---

## Sample Classifications

Five examples from the test set run through the fine-tuned model, with true label, predicted label, and confidence score:

| # | Text (truncated) | True | Predicted | Conf | Correct? |
|---|---|---|---|---|---|
| 1 | "FFS OP, if you are just going to copy people - no point making a worse version." | `reaction` | `reaction` | 0.50 | ✅ |
| 2 | "government getting first dibs on the top tier models while everyone else gets the hand me downs is exactly how it was always going to play out. honestly open source is the only thing keeping regular developers afloat..." | `hot_take` | `hot_take` | 0.42 | ✅ |
| 3 | "Something like a chained limitless task horizon. Each instance has a limit to it... One way around that may be to chain..." | `speculation` | `hot_take` | 0.43 | ❌ |
| 4 | "All fast take off needs is one good model with unrestricted agentic use of the internet. When that model comes around we will know." | `speculation` | `hot_take` | 0.42 | ❌ |
| 5 | "surely that means it's quantized to shit? unless cerebras sorted out their big model issue, cause last i knew they could only do up to like GLM 4.7" | `hot_take` | `reaction` | 0.55 | ❌ |

**Correct prediction — Example 2 (`hot_take`, confidence 0.42):** "government getting first dibs on the top tier models... open source is the only thing keeping regular developers afloat." This is a confident present-tense opinion about AI access with no evidence cited — the prototypical `hot_take`. The model correctly identifies it: bold assertion, no data, present tense. These surface features are what the model learned to associate with this label.

**Incorrect prediction — Example 4 (`speculation` predicted as `hot_take`, confidence 0.42):** "All fast takeoff needs is one good model with unrestricted agentic use of the internet. When that model comes around we will know." The true label is `speculation` — it is a prediction about a future condition. The model predicted `hot_take` because the assertive phrasing ("all fast takeoff needs is...") reads as a confident present-tense claim. The temporal signal ("when that model comes around") is subtle and the model weighted sentence structure over future tense, collapsing this into the hot_take category.

---

## Reflection: What the Model Captured vs. What Was Intended

The label taxonomy was designed to distinguish *rhetorical function* — what role a comment plays in discourse. The `hot_take`/`reaction` boundary depends on authorial intent: is the comment asserting a position or expressing a feeling? The `hot_take`/`analysis` boundary depends on evidential standard: does the claim cite verifiable data or just sound confident?

What the model actually learned was much shallower: **assertive or confident tone predicts `hot_take`; emotional or casual language predicts `reaction`**. This works for prototypical cases — obvious hot takes (bold claim, no evidence, present tense) and obvious reactions (frustration, humor) were classified correctly. But the model has no representation of evidential structure, temporal frame, or the distinction between assertion and argument.

Two structural reasons explain this gap. First, the training data was too small and too imbalanced: 18 `analysis` examples cannot teach a model what "verifiable evidence" looks like across diverse phrasings, and 32 `speculation` examples cannot teach the future-tense/assertive-present distinction reliably. Second, DistilBERT captures surface linguistic patterns well but has no built-in representation of argument structure or epistemic stance — the very things the taxonomy was designed to measure. The zero-shot LLM baseline outperforms fine-tuning here because understanding these distinctions requires background world knowledge that large-scale pre-training provides, not pattern matching over a small labeled dataset.

---

## Spec Reflection

**One way the spec helped:** The spec required choosing and justifying evaluation metrics before running any experiments (Milestone 2). This forced an explicit commitment to macro-averaged F1 as the primary metric. When the fine-tuned model collapsed to predicting only majority classes, overall accuracy (0.511) was misleadingly acceptable-looking compared to macro F1 (0.29), which correctly flagged the collapse. Having committed to macro F1 in advance made the failure unambiguous and documented.

**One way the implementation diverged:** The annotation plan specified using Groq `llama-3.3-70b-versatile` to pre-label all examples before manual review. In practice, Groq hit rate limits at row 248 of 312, leaving 63 examples unlabeled. Rather than wait for limits to reset, all 312 examples were labeled directly using Claude, which had already been used for label stress-testing. The annotation tool changed (Claude instead of Groq) but the manual review and correction step remained identical — every label was reviewed and 8 were overridden.

---

## AI Usage

**1. Full dataset annotation (Claude).**
After Groq hit rate limits at row 248 of 312, I directed Claude to label all 312 examples using the label taxonomy from `planning.md`. Claude produced a label and one-sentence justification for each example. I then manually reviewed all 312 labels, applied 8 relabels where I disagreed, and removed 12 rows for data quality issues (bot messages, off-topic meta-commentary). The final labels reflect my judgment, with Claude's output as a starting point.

**2. Annotation reasoning documentation (Claude).**
After labeling was complete, I directed Claude to generate `annotation_reasoning.md` — a document recording the reasoning behind 39 ambiguous cases. This was necessary because the original reasoning had been embedded in a script that was subsequently deleted. Claude reconstructed the justifications from the final labels and label definitions. I reviewed the document for accuracy and corrected 2 cases where the reconstructed reasoning did not match my original decision.

**3. Error pattern analysis (Claude).**
After fine-tuning, I pasted the wrong predictions into Claude and asked it to identify systematic failure patterns. Claude identified three: (a) `speculation` misclassified as `hot_take` due to assertive framing, (b) `analysis` misclassified as `hot_take` due to opinionated surface tone, and (c) `reaction` misclassified as `hot_take` due to corrective or confident phrasing. I verified all three patterns against the full wrong predictions list and confirmed they account for the majority of errors. The error analysis in this README reflects these verified patterns.
