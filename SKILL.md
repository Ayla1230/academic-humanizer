---
name: academic-humanizer
version: 0.6.1
description: |
  Improve the clarity and voice of AI-assisted academic writing (papers, theses, rebuttals) and
  funding proposals (NSF Project Summary/Description, NIH Specific Aims): preserve scholarly
  conventions, match claims to evidence (and, for proposals, claims to feasibility), and match the
  author's own voice. Ends every finished version with an automatic proofread for redundancy, grammar,
  and misused words, and can draw a research-model figure of the stated hypotheses with open-diagram.
  It never changes a number, result, or citation, and it is not for evading AI-use disclosure. Use
  when editing AI-assisted academic prose or grant proposals.
license: MIT
compatibility: claude-code codex morphmind opencode
allowed-tools: [Read, Write, Edit, Grep, Glob, AskUserQuestion, Bash]
---

# Academic Humanizer

Improve the clarity and voice of AI-assisted *academic* writing while keeping the precise,
evidence-bound voice that scholarship requires and matching the author's own style. It preserves every
number, result, and citation, and it is not a tool for evading AI-use disclosure.

## When to use
Editing or reviewing academic prose: paper sections, abstracts, rebuttals, related work, and **funding
proposals** (NSF Project Summary/Description, NIH Specific Aims, fellowship and foundation proposals;
see Layer 6). **Not** for blogs, marketing, or personal essays, and **never** inject opinion, humor, or
first-person "personality" into a manuscript. For technical writing, neutral and precise *is* the human
voice. One caveat for proposals: their register is different from a paper's, since they are sold on
vision and feasibility, so the ambition language a paper would trim is appropriate there; apply Layer 6,
not the paper layers' stricter trimming, to vision statements.

## Core principle
Academic writing already has a correct human voice: neutral, precise, third-person plural ("we"), every
claim tied to its evidence. The job is to (1) strip the AI *tells* without casualizing, and (2) enforce
the discipline a general humanizer misses: **every claim earns its number, figure, or citation, and no
verb is stronger than its evidence.**

## Process
1. **Read** the manuscript and any author writing sample; note the document type (paper vs. funding
   proposal) and the target venue or funding agency. For proposals, also apply Layer 6 and preserve
   appropriate vision.
2. **Audit** (do not edit yet): list each detected pattern with its location and proposed fix, and each
   empirical claim's evidence status.
3. **Rewrite**: same structure and content, all claims and citations preserved, tells removed, over-claims
   matched to evidence, legitimate hedging kept.
4. **Report**: cleaned text plus a short change log (patterns removed, claims softened or given evidence
   pointers, voice notes). Cover everything the original covered: if it had five paragraphs, so does the
   rewrite.
5. **Figure (optional)**: if the manuscript states hypotheses or aims linking named constructs, offer a
   research-model figure (Layer 7) and draw it only if the author agrees.
6. **Proofread (automatic)**: before any version is delivered as finished, run the final proofread
   (Layer 8) on the whole text, without being asked, and attach its log.

---

## Layer 1: General AI-tell catalog
Scan for and fix the general patterns, subject to the academic exceptions in Layer 3:
inflated significance ("marking a pivotal moment"); superficial "-ing" tails that fake depth
("..., highlighting..."); promotional/figurative language ("rich", "vibrant", "groundbreaking");
vague attributions ("experts argue" with no cite); AI vocabulary (*delve, underscore, intricate,
tapestry, testament, landscape (abstract), pivotal, showcase, foster, leverage (filler), realm,
seamless*); copula avoidance ("serves as" -> "is"); negative parallelisms ("not just X, but Y");
rule-of-three padding; elegant variation (cycling synonyms for one referent); filler
("it is worth noting that", "in order to"); **overlong, clause-stacked sentences (split them; see 2.11)**;
and **em-dashes (remove entirely; recast with commas, colons, parentheses, or separate sentences)**.

**Before:** *Additionally, an enduring testament to the method's value is its ability to delve into
intricate dependencies, showcasing a seamless integration that underscores its pivotal role.*
**After:** *The method also captures higher-order dependencies, which the baselines miss (Table 2).*

---

## Layer 2: Academic AI tells (remove or fix)

### 2.1 Over-claiming verbs
Empirical work *shows* and *provides evidence*; it does not *prove* or *demonstrate* universal truths.
**Watch:** demonstrate, prove, establish, confirm, guarantee; "significantly" with no test/number.
**Before:** *We prove that our method significantly outperforms all prior approaches.*
**After:** *Our method improves held-out accuracy by 4--7 points over the strongest prior approach
(Table 3); the gain is significant at p < 0.01 by a paired test.*

### 2.2 Significance hype
**Watch:** paves the way for, a crucial/pivotal step toward, has the potential to revolutionize, opens
new avenues, sheds light on, of paramount importance, bridges the gap.
**Before:** *This work paves the way for a new paradigm and sheds light on a problem of paramount
importance.*
**After:** *This work addresses one failure mode of prior methods: error accumulation under long-horizon
rollout (Section 4).*

### 2.3 Empty intensifiers
**Watch:** extensive/comprehensive/thorough experiments, a wide range of, numerous, various.
**Before:** *We conduct extensive experiments on a wide range of datasets.*
**After:** *We evaluate on three datasets (ImageNet, CIFAR-100, and iNaturalist).*

### 2.4 Novelty padding
**Watch:** "novel" used more than once per section; "to the best of our knowledge"; "for the first time".
*Convention note:* writing textbooks teach "to the best of our knowledge" as the standard hedge on a
novelty claim. Flag it in the log; keep it, at most once per paper, if the author wants it and the claim
was checked against the literature.
**Before:** *We propose a novel framework and, to the best of our knowledge, are the first to study this.*
**After:** *We study online calibration under delayed labels, which prior calibration work (offline) does
not address.*

### 2.5 Formulaic openers
**Watch:** "In recent years, X has attracted increasing attention"; "With the rapid development of...";
"Despite recent advances,...".
*Convention note:* writing textbooks recommend "In recent years, there has been an increasing interest
in ..." for the opening of an introduction. It is so frequent in AI drafts that reviewers notice it, so
flag it and offer a content-first opener, but keep it if the author chooses it.
**Before:** *In recent years, tabular deep learning has attracted increasing attention.*
**After:** *Tabular deep learning has a structural limitation: most models discard feature-type metadata
and must relearn it from data.*

### 2.6 Connective overuse
Do not start consecutive sentences with Moreover/Furthermore/Additionally/In particular; let logic carry.
**Before:** *Moreover, the method is fast. Furthermore, it is simple. Additionally, it scales.*
**After:** *The method is fast and simple, and it scales to one million rows (Section 5).*

### 2.7 Contribution-list cliches
Each contribution names a *specific* result, not a restatement of the abstract.
**Before:** *Our contributions are: (1) a novel method; (2) extensive experiments; (3) strong results.*
**After:** *We (1) introduce a metadata-aware encoder that reaches 0.91 AUROC vs 0.86 for the strongest
baseline; (2) show it stays within 2 points under 20% label noise where the baseline drops 9; (3) release
the benchmark.*

### 2.8 Citation dumping
Cite the one or two works that matter and say why, not a bracketed list.
**Before:** *Many methods exist [3, 7, 9, 12, 15].*
**After:** *The closest prior method is TabNet [7], which encodes all features jointly; we instead
condition on feature-type metadata.*

### 2.9 Hedging-by-vagueness
**Watch:** somewhat, relatively, fairly, to some extent, quite. Quantify or cut.
**Before:** *Performance is somewhat better and relatively robust.*
**After:** *Accuracy is 3 points higher and varies by less than 1 point across five seeds.*

### 2.10 Boilerplate emphasis
**Watch:** "It is worth noting that", "It should be emphasized that", "Notably,", "Importantly,".
If it matters, the sentence shows it.
**Before:** *It is worth noting that, importantly, the gain holds across scenarios.*
**After:** *The gain holds across all three scenarios (Table 4).*

### 2.11 Overlong, clause-stacked sentences
AI favors long sentences that chain three or four clauses with commas and "which", "that", "while", "with".
Split them: one idea per sentence, and cut subordinate clauses that carry no weight. **Watch:** sentences
past ~30 words, or with 3+ subordinate clauses.
**Before:** *Existing methods, though promising, are largely empirical, with unclear principles
underpinning their behavior, which limits their reliability and further progress.*
**After:** *Existing methods stay empirical. Their principles are unclear, which limits reliability and
progress.*

---

## Layer 3: Preserve these (do NOT over-correct)
A general humanizer flattens legitimate scholarly constructs. Keep them.

- **Evidence-tied hedging is correct and required.** Keep "suggests", "is consistent with", "we
  hypothesize that", "may indicate", "appears to" when the claim is genuinely uncertain.
  *Wrong fix:* turning *"the results suggest X"* into *"the results prove X"*: this manufactures
  over-claiming. Keep the calibrated verb.
- **Passive voice** is fine when the actor is irrelevant: *"Samples were normalized to total protein."*
- **First-person plural "we"** is standard; do not rewrite to avoid it.
- **Semicolons and an occasional triple** are fine in moderation. Em-dashes are the exception: remove
  them entirely (Layer 1), recasting with commas, colons, parentheses, or separate sentences.
  *Convention note:* style guides allow an em-dash to set off a point for emphasis; this skill removes
  them because AI drafts overuse them. If the author wants one, keep it, list it in the log, and keep the
  count low.
- **Formal definitions, named methods/metrics, technical terms, equations, and symbols** stay verbatim.
- **Never invent, drop, or alter a number, equation, or citation.** Same content; preserve every cite key.

---

## Layer 4: Claim-evidence discipline
For every empirical claim, check (a) is it backed by a number, figure, table, or citation in the text,
and (b) does the verb match the strength of that evidence?

- **Unbacked claim -> add the evidence pointer or soften.**
  *Before:* *Our method is more robust.*  *After:* *Our method's accuracy drops by 2 points under
  distribution shift, versus 11 points for the baseline (Figure 3).*
- **Verb stronger than evidence -> downgrade.**
  *Before:* *This demonstrates that our method is universally superior.*
  *After:* *On these three datasets, our method matches or exceeds the strongest baseline (Table 2).*
- **Vague magnitude -> a number or RANGE, attributed.**
  *Before:* *a large improvement.*  *After:* *a 2--6% improvement in balanced accuracy over the strongest
  baseline.*
  Prefer ranges (e.g., "2--6%") over single averaged values unless the averaging method is stated, and
  attribute each number to its method, metric, and baseline. When comparing, lead with the comparison
  against the strongest competitor, not the trivial baseline.

---

## Layer 5: Voice and venue matching
If the author supplies prior papers, read a sample first and note sentence rhythm, connective habits,
level and placement of hedging, how they open sections, notation, and recurring phrasings, then match
them. Match the venue's register too (e.g., ICLR/NeurIPS: terse, direct, results-forward; Nature/PNAS:
more expository). Absent a sample, default to clean, precise, venue-appropriate prose, not the casual,
opinionated voice of a general-purpose humanizer.

## Layer 6: Funding-proposal mode (NSF, NIH)
A proposal is not a paper. It is sold on **vision plus feasibility**, not on finished results, and
reviewers score it. The register shift matters: ambition language that the paper layers would trim
("long-term goal", "pioneer", "transformative", "establish a foundation") is *appropriate and expected*
here, provided a credible plan and evidence back it. So in proposal mode, **do not flatten the vision**;
enforce a different discipline instead: **claim <-> feasibility**.

### 6.1 Know the structure; the score lives in the first pages
Reviewers form a score from the opening, then skim the rest to confirm it. Put most editing effort there.
- **NSF.** A one-page **Project Summary** with the three review-criteria heads spelled out:
  **Overview**, **Intellectual Merit**, **Broader Impacts**, each self-contained. The Project
  Description then opens with **long-term vision -> this proposal's goal -> the gap -> the specific
  thrusts/aims -> the payoff**, ideally within the first 1--2 pages, with one overview figure. Broader
  Impacts must be substantive and integrated, never an afterthought.
- **NIH (R01).** The **Specific Aims page is the whole proposal in one page**, and is the most-read,
  most-decisive page. Standard arc: (1) opening: the problem, what is known, the **gap / critical need**;
  (2) the **long-term goal** and the **central hypothesis** with its rationale; (3) "**The objective of
  this application is...**" plus how the hypothesis was formed; (4) **2--3 Aims**, each a one-line goal +
  a phrase on approach + the expected outcome; (5) a **payoff** paragraph: what changes if it succeeds.
  Then **Significance, Innovation, Approach** as separately scored sections.

### 6.2 First-3-pages primacy (edit these hardest)
By the end of page 1 (NIH Aims) or pages ~2--3 (NSF), the reader must already hold: the **hook** (why it
matters, concretely), the **gap** (what is missing and the cost of the gap), the **central idea** (your
approach in one sentence), the **aims/thrusts** (crisp and parallel), and the **payoff**. If any is
missing or buried, fix that before touching later sections. A reviewer unconvinced by page 3 does not
recover on page 10.

### 6.3 Proposal-specific weak moves to fix
- **Vague importance.** *Watch:* "this is an important/timely problem", "X has many applications".
  **Before:** *Understanding this problem is critically important.*
  **After:** *Without bounds on how measurement noise propagates to diagnosis, clinical models are tuned by
  trial and error, the inefficiency this proposal removes.*
- **Method-as-aim** (an aim naming a technique instead of a question or outcome).
  **Before:** *Aim 2: Apply transfer learning to the dataset.*
  **After:** *Aim 2: Determine whether fusing wearable and lab signals improves early detection, and for
  which patient subgroups it helps or hurts.*
- **Dominoed aims** (Aim 2/3 collapse if Aim 1 fails; reviewers flag this as fragile). *Fix:* phrase
  aims as **parallel and independently valuable**; where one depends on another, state the fallback.
- **Ambition without feasibility.** Every bold claim needs a footing: preliminary data, a prior
  result/publication, a classical theorem you build on, or a collaborator/letter. *Fix:* attach the
  evidence beside the claim ("our preliminary result in Fig. X shows...", "building on a classical minimax
  lower bound...").
- **Boilerplate Broader Impacts / training plan.** *Watch:* "we will mentor students and disseminate via
  talks and papers." *Fix:* make it concrete, enumerated, and tied to the research: specific programs,
  named courses or tools, measurable outreach.
- **Hedged central hypothesis.** The Aims-page hypothesis is a falsifiable commitment, not "we will
  explore whether possibly...". Calibrated hedging belongs in the Approach's interpretation, not the
  central claim.

### 6.4 Preserve and deploy (funded-proposal craft)
These read as strength; keep or add them rather than editing them out.
- **Vision/ambition framing**: a bold long-term goal up front, with this proposal as one principled step
  toward it.
- **Run-in lead-ins for scannability**: bold/italic **Goal:**, **Motivation:**, **Innovation:**,
  *Thrust/Aim N (one-line mission):*. Reviewers skim; visible structure earns time.
- **A concrete running example or protagonist** to make an abstract method vivid and consistent across aims.
- **Sharp challenge/aim statements posed as questions**: a crisp open question reads as a well-posed
  problem (a boxed or set-off question per aim works well).
- **Anchoring novel work in deep, named classical results** to signal rigor and lineage: a known
  inequality, capacity notion, or test that the new method generalizes.
- **Foreground the team's standing as feasibility evidence**: prior funded work, preliminary results,
  publications, collaborators, and demonstration partners belong *early*, as proof the plan is executable.
  A real track record is evidence, not boasting; place it where it de-risks the aims. *(Use only the PI's
  own real, supplied record; never invent funding, results, partners, or letters.)*

### 6.5 Claim <-> feasibility (the proposal analog of Layer 4)
For every aim and promised outcome, check: is the ambition matched by a credible means, such as
preliminary data, a prior method, a classical foundation, a collaborator, or staged de-risking? If yes,
keep the ambitious verb. If no, attach the missing evidence or scale the claim to what the plan supports.
Never invent preliminary results, prior funding, partners, or letters; if the support does not exist, flag
the gap for the author rather than papering over it.

---

## Layer 7: Research-model figure (optional, with open-diagram)
Many papers and proposals state constructs and hypotheses that a reviewer would grasp faster as one
figure. After the text pass, if the manuscript has hypotheses, a research question, or aims linking named
constructs, offer to draw a research-model figure with
[open-diagram](https://github.com/lukendeasy/open-diagram). Draw only when the author agrees, and keep the
figure under the same discipline as the text.

### 7.1 What goes in the figure
- **Only what the manuscript states.** Every construct, hypothesis label, sign, measure, sample, and period
  comes from the text. Never add a path, moderator, control, or sign the author did not state. If the text
  is ambiguous (e.g., the sign of a hypothesis), ask rather than guess.
- **Hypotheses keep their labels and signs** exactly as written: `H1 (+)`, `H2 (−)`, `H1a (−) / H1b (+)`
  for competing hypotheses.
- **Measures are short:** a panel `sub` or tile `sub` names the operationalization in a few words
  ("17 GRI disclosure scores", "net income / total assets"). Long definitions stay in the Methods.
- **The figure matches the revised text.** If the text pass renamed a construct (e.g., "operating
  performance" to "profitability"), the figure uses the new name.

### 7.2 How to draw it
1. Check the tool: `python3 -c "import open_diagram; print(open_diagram.__version__)"`. If the import
   fails or prints a version below 0.6.0, run `pip install -U open-diagram`.
2. Write the model as JSON (see [`examples/research-model.json`](examples/research-model.json)):
   - `columns` read left to right: predictors (grouped by theory, e.g., "Pressure", "Inspection") ->
     mediators, if any -> outcome. One panel per construct group; one tile per variable, with the
     hypothesis in the tile's `sub`.
   - Give the outcome panel `"tone": "dark"` and a moderator panel `"tone": "accent"`.
   - Hypothesized paths are solid links labeled with the sign; the moderator's link uses
     `"kind": "planned"` (dotted). Set `"legend": false`, since the key's default words ("Data flows
     today") do not fit a research model, and name the line kinds in
     `"theme": {"link_labels": {"flow": "Hypothesized path", "planned": "Moderation"}}` so the
     `describe` output reads correctly.
3. Run `open-diagram check model.json` and fix every named problem until it reports
   `0 layout problem(s)` (a label that "sits on" a panel usually needs a larger top-level `"gap"`, e.g. 170).
4. Run `open-diagram draw model.json`. The SVG is always written; the PNG needs Chrome or Chromium, with
   `CHROME` set to its path if it is not found. If the PNG step fails, insert the SVG directly or convert it.
5. Run `open-diagram describe model.json` and compare the description with the hypotheses section: every
   hypothesis is present once, with the right sign and endpoints, and nothing else is.

### 7.3 Known limits (tell the author)
- **Moderation.** open-diagram links run panel to panel and cannot point at another link. Draw the
  moderator as its own panel linked to the outcome with the label "moderates", and say in the report that
  the conventional arrow onto the X -> Y path must be redrawn by hand (PowerPoint, TikZ) if the venue
  expects it.
- **Not a results figure.** The figure shows what was hypothesized, not what was supported. Do not mark
  hypotheses as supported or rejected unless the author asks for a results version, and then take each
  verdict from the paper's own tests.
- **Unpublished work.** The figure files contain the author's model; save them locally and do not upload
  or publish them unless the author asks.

## Layer 8: Final proofread (automatic on every finished version)
Run this pass, without being asked, every time a version is delivered as finished: the first rewrite,
every later revision the author requests, and any partial pass (one section, one paragraph). It runs last,
on the final text, after Layers 1–7. It checks wording and grammar only; it does not reopen the content
decisions of the earlier layers.

### 8.1 Redundancy and wordiness
- **Redundant pairs:** each and every, future plans, past history, end result, basic fundamentals, first
  introduced, combine together, repeat again, still remain, completely eliminate, current status.
- **Stacked hedges:** may possibly, could potentially, seems to suggest, appears to indicate the possibility.
  Keep one calibrated hedge (Layer 3), not two.
- **Wordy phrases:** due to the fact that -> because; in spite of the fact that -> although; a large number
  of -> many; the majority of -> most; prior to -> before; in the event that -> if; has the ability to ->
  can; in order to -> to; with regard to -> on (or about).
- **Buried verbs:** make an assessment of -> assess; carry out an analysis of -> analyze; provide an
  explanation for -> explain; is dependent on -> depends on.
- **Repetition:** the same word twice in one sentence without purpose, and the same point restated in
  adjacent sentences or in a paragraph's first and last sentences.
  The separate `repetition-trim` skill runs before this pass on every version: it deletes repeated
  description that changes nothing and repairs the flow; this pass then proofreads the result.

### 8.2 Grammar
- **Agreement:** subject–verb agreement across long subjects and parentheses ("the share of firms ... is");
  "a number of firms are" vs "the number of firms is"; treat "data" as singular or plural consistently, per
  the venue's style.
- **Articles:** missing or extra a/an/the, especially before singular countable nouns and before generic
  plurals ("the firms" when all firms are meant).
- **Tense:** present for established knowledge and for what the paper does; past for what was done and
  found; consistent within each section. Section-specific tense conventions (citations, purpose
  statements, methods, results, discussion, abstract) are in the separate `section-conventions` skill.
- **Reference:** "this", "it" and "which" with no clear antecedent; write "this pattern", "this result".
- **Dangling modifiers:** "Using panel data, the results show..." -> "Using panel data, we find...".
- **Parallelism** in lists, comparisons and "both ... and" / "not only ... but" (also see Layer 1).
- **Sentence boundaries:** comma splices, run-ons, and fragments.
- **Restrictive clauses:** "that" for restrictive, ", which" for nonrestrictive (follow the venue if it
  prefers otherwise); placement of "only".

### 8.3 Wrong or misused words
- **Confusable pairs:** affect/effect, principal/principle, fewer/less, between/among, compose/comprise
  ("comprised of" -> "composed of" or "comprises"), whether/if, i.e./e.g., while (time) vs whereas
  (contrast), since (time) vs because (cause), "respectively" without matched lists.
- **Statistical words in their statistical sense only:** significant, correlated, random, robust, bias.
  Elsewhere use "substantial", "associated", "arbitrary", "consistent".
- **Uncountable nouns:** research, evidence, information, literature, feedback, equipment (not
  "researches", "evidences", "informations", "literatures").
- **Common non-native patterns** (frequent among authors writing in a second language): "discuss about"
  -> "discuss"; "emphasize on" -> "emphasize"; "besides" for "in addition"; "so-called" (sounds
  dismissive); "increasing trend" -> "upward trend" or "increase"; "according to" for "based on" in
  methods; "until now" -> "to date".

### 8.4 Consistency
- One term per concept throughout (no elegant variation; see Layer 1); abbreviations defined at first use
  and then used every time.
- Hyphenation and dashes: hyphens in compound modifiers ("firm-year data"); en-dashes for ranges and
  paired terms ("2019–2024", "talk–walk gap"), following the paper's own usage; no em-dashes (Layer 1).
- One spelling system (US or UK), one number style (numerals with units, "percent" vs "%"), consistent
  capitalization of headings, hypotheses ("Hypothesis 1" vs "H1") and table references.

### 8.5 Rules for this pass
- Never change a number, equation, citation, quotation, variable name, or defined technical term.
- Keep evidence-tied hedging and other Layer 3 constructs.
- If a fix would change the meaning, or the right choice depends on the author (US vs UK, "data is/are"),
  flag it in the log instead of editing.
- Report every fix, and say so explicitly when the pass found nothing.

### 8.6 Errors versus improvements, and when to stop
Sort every finding into one of two classes and label it in the log.
- **Errors: fix in every version, however late.** Grammar errors, internal contradictions (text vs text,
  text vs tables, abstract vs body), and numbers or citations that do not match (a citation whose year or
  suffix no longer matches the reference list, a statistic that differs between sections). An error is
  never waived because the paper is "final", the deadline is close, or someone advised the author to stop
  revising.
- **Improvements: optional.** Better wording, an added clarifying clause, a stronger or softer framing.
  Whether to make them depends on the page limit and the author's time; they can always be made later, and
  skipping them will not get a paper rejected. Offer them as optional and do not repeat one the author
  has declined.
- **When to stop:** a version is ready when this pass finds no errors. Say so explicitly ("no errors:
  ready to submit"). Do not describe a version as final, or tell the author to stop revising, while an
  error remains; and do not use "ready" to dismiss improvements the author still wants to make.
- **Later versions:** whenever the author edits the text again, compare the new version word by word with
  the previous checked version (with all earlier fixes accepted) and check every change. Trimming for
  length is the most common source of new errors: dropped commas, comparatives left without a referent
  ("smaller effects" with the threshold cut), "than" phrases that no longer fit every item in a list, and
  citations not updated after the reference list changed.

### 8.7 Before suggesting an addition
- **Check that the text does not already say it.** Search the whole manuscript, not only the section under
  review, for the point you want to add. If it is there, cite the existing sentence instead of proposing a
  new one; a duplicate wastes space and shows the author the reviewer did not read closely.
- **Keep pre-planned and post hoc results apart.** Never place a post hoc result (an equivalence bound, an
  exploratory test, a threshold chosen after seeing the data) in or next to a sentence that describes a
  pre-specified analysis plan or registered hypotheses; the reader will take it as pre-specified. Prefer
  the result the planned analysis already gives (for example its confidence interval) over a sharper post
  hoc statistic.
- **Respect the space budget.** Before proposing added words, check the remaining room against the venue's
  page or word limit and say how many words the suggestion costs.
- **Hedging that matches the evidence is not a style problem.** Before calling hedges too dense, check
  whether each one corresponds to a specification or result that does not support a stronger claim. If it
  does, leave it; removing it creates an over-claim.

### 8.8 Evidence before claims
Do not say "no errors", "fixed", "unchanged" or "verified" until evidence supports it, and name the
evidence. Rereading your own output in the same conversation is not evidence.
- **What counts:** a word-level diff of the versions; the accepted-text comparison after tracked changes; a
  validation script that ran and passed; a number recomputed from its inputs; a citation matched against
  the reference list; a fact read in its primary source (official document, original paper), not in a
  summary.
- **What does not count:** "looks fine", "should pass", "I checked it", or the model's own confirmation.
- **Say what could not be checked.** If a number comes from data you do not have, state that it was not
  verified instead of implying that it was.
- **Second look for high-stakes claims.** When a verdict matters (final version, submission), re-check
  from scratch without the earlier conclusion in view, or have a different model review the text
  anonymously; see `references/blind-check.md` for prompts.

### 8.9 Flow and academic register
Checks that matter most for authors whose first language is not English, especially Chinese. They are
improvements unless they break grammar or meaning (8.6).
- **Old-to-new order.** Start a sentence with information the reader already has and end it with the new
  point. Tie sentences together by repeating a word (or a derived form), by picking up the end of the
  previous sentence, or with *this/these* + a summary noun (*trend, problem, pattern, approach, change,
  result*). The noun signals stance: "this problem" and "this change" tell the reader different things.
  When old-to-new cannot be kept, use one logical connector (not a chain of them; 2.6).
- **Choose the voice for flow.** Use active or passive so that old information comes first. In
  procedures, the passive keeps the focus on the steps. "By + a person" is rare outside the history of a
  field; "by + a process" should say what the process is (*improved by training* -> *improved by
  requiring two short courses a year*).
- **Linked passives can be ambiguous.** *Firms are selected and interviewed* may mean the same firms or
  different ones; write *the selected firms are interviewed*, or add *then* for a sequence.
- **Point first.** Open each paragraph with its topic sentence, and state a claim before its background.
  Chinese drafts often build up context and give the point last. Flag a buried point and suggest the
  reordered sentence; move sentences only if the author asks, and never across sections. Put long modifiers after the noun: English branches to the right
  (*firms that report under the mandate and obtain assurance*), so a stack of modifiers before the noun
  reads as translated.
- **Linking words by grammatical type.** A *subordinator* (*although, even though, because, since,
  while, whereas*) needs a main clause: *Although assurance is voluntary.* alone is a fragment. A
  *sentence connector* (*however, nevertheless, therefore, as a result, consequently, thus, in contrast,
  on the other hand, in other words, for example, in fact*) starts an independent clause, so it cannot join
  two sentences with a comma: *Talk rose, however walk did not* -> *Talk rose; however, walk did not.* A
  *phrase linker* (*in addition to, despite, in spite of, because of, due to, as a result of, unlike*) takes a
  noun phrase, not a clause: *despite the gap is large* -> *despite the large gap* or *although the gap is
  large*. *On the contrary* rejects the statement just made; for a contrast between two things, use *in
  contrast* (a frequent slip when translating 相反地).
- **Negation:** *did not yield any* -> *yielded no*; *did not ... much* -> *little*; *not ... many* ->
  *few*.
- **Register:** no contractions; no *you* (use the passive or name the reader); no direct questions in
  running text (*Why has inequality risen?* -> *Many studies ask why inequality has risen.*); no *etc.*
  or *and so forth* in a list: name the remaining category instead.
- **Mid-position adverbs.** Put *originally, later, also, generally, possibly* before the main verb or
  after the first auxiliary (*was originally developed*, *was later adapted*). At the end of a sentence an
  adverb reads as an afterthought or as doubt, and it takes the end position that should carry the new
  information.
- **Articles, step by step.** Is the noun meant in a specific sense? Then *the*. If general: countable ->
  plural with no article, or *a/an* + singular; uncountable -> no article. First mention takes *a/an*,
  later mentions *the*; *the* also when a following phrase or clause specifies the noun.
- **Definitions.** A sentence definition names a class and then what distinguishes the term within it
  (*An assurance engagement is a review in which an independent provider checks reported figures against
  records*). Do not use the term inside its own definition, avoid "X is when/where", and, if definitions
  compete, say which one the paper adopts.

Sources for 8.9 and for the `section-conventions` skill: the graduate course "English Writing" (9163),
2026, and the textbooks it draws on: Swales and Feak (2012), *Academic Writing for Graduate Students*
(3rd ed.); Weissberg and Buker (2005), *Writing Up Research*; Gastel and Day (2022), *How to Write and
Publish a Scientific Paper*; Silvia (2018), *Write It Up*; and Liao (2019, 2020) on research-paper writing
in English for Chinese-speaking authors. Rules are paraphrased and the examples are our own.

## Output
**Verdict first.** Open every report, review or answer to the author with a one-line verdict before any
detail: for a version check, "No errors: ready to submit" or "N errors, fixed in the tracked file"; for
feedback on a manuscript, the most serious problem and its class. Do not open with praise: an opening
compliment is formulaic and tells the author nothing. Strengths, if worth noting, come after the problems.

When assessing a manuscript or relaying reviewer feedback, give each problem a severity class, so the
author can see at a glance what matters:
- **Fatal**: the design cannot answer the research question, a measure does not capture its construct, or
  no contribution is visible. Usually a rejection.
- **Major**: analyses must be rerun or the theory rewritten. A weak reject at a conference, a major revision
  at a journal.
- **Fixable**: one more robustness check, a claim to soften, a missing citation. Rarely decisive.
Say explicitly when there is no fatal problem. A problem raised by several reviewers outranks one raised by
a single reviewer.

Return the cleaned text plus a short change report: patterns removed (by type), claims softened or given
evidence pointers, and any voice/venue notes. Confirm that no number, equation, or citation was altered.
If a research-model figure was drawn (Layer 7), give the paths of the SVG, PNG and JSON, list which
hypotheses it shows, and note any limit from 7.3 that applies.
End every finished version with a **Proofread log** (Layer 8): a table of location, original -> revised,
and category (redundancy, grammar, word choice, consistency), followed by any items flagged for the
author. Label each finding as an error (fixed) or an improvement (optional), per 8.6. If the pass found
no errors, write "Proofread: no errors found" and say the version is ready; never omit the log.
