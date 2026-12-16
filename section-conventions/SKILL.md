---
name: section-conventions
description: Check each section of an empirical research paper against the conventions of academic English - what information the section carries and in what order, and the tense, voice, citation form, and modal verbs that go with each move - for the introduction (setting, literature, gap, purpose, value), literature review, method, results, discussion, title, and abstract, plus tables and figures. It reports deviations and suggests sentence-level fixes; it never changes a number, result, citation, or hypothesis. Use when an author drafts or revises a section, asks whether a section is "written right", or wants a pre-submission check of structure and tense.
version: 0.2.0
license: MIT
allowed-tools: [Read, Grep, Glob, AskUserQuestion]
---

# Section Conventions

Checks a manuscript section by section against the conventions that readers and reviewers of empirical
research papers expect. It complements, and does not repeat, a writing skill such as academic-humanizer
(AI tells, claim–evidence discipline, proofreading) and the diagnostic skills hypothesis-review and
numbers-check.

## When to use
- An author drafts or revises a section and asks whether it follows the usual structure.
- A pre-submission check of section structure, tense, and citation form.
- Not for argument quality, hypotheses, or numbers; use hypothesis-review or numbers-check for those.

## Ground rules
- **Conventions, not laws.** Fields differ (for example, economics and engineering often report results in
  the present tense). Follow the target venue and the author's consistent choice over this file, and flag
  rather than force.
- **Sentence-level fixes only.** Suggest the revised sentence. Do not reorganize sections or move content
  between them unless the author asks.
- **Never change a number, result, citation, hypothesis, or defined term.** Never add a claim the paper does
  not make; never move a post hoc result next to a pre-specified one.
- **Check before suggesting an addition.** Before saying a move is missing (for example, no gap statement),
  search the whole manuscript: it may sit in another paragraph or section.
- **Respect the space budget.** State the word cost of anything added against the venue limit.
- **Keep the house style of the writing skill.** Phrases this file describes as conventional ("In recent
  years, there has been an increasing interest in ...", "to the best of our knowledge") are also frequent in
  AI drafts; prefer a content-first sentence and keep the phrase only if the author chooses it. No em-dashes.

## Process
1. Identify the paper type (empirical research paper, review paper, proposal) and the venue.
2. For each section, map every paragraph to the moves below and list missing, misplaced, or doubled moves.
3. Check the language conventions that go with each move (tense, voice, citation form, modals).
4. Report verdict first (see Output).

---

## Introduction: five moves
1. **Setting.** Generally accepted statements about the field, moving from the general area to one subarea
   and then to the topic. Generic noun phrases carry this stage (plural with no article, *a/an* + singular,
   or uncountable with no article); specific noun phrases with *the* appear as the topic narrows. Link
   sentences old-to-new. Recent development of a field: present perfect (*has expanded*), with time
   expressions such as *in recent decades* or *since 2015*.
2. **Previous research.** See Literature review below.
3. **Gap.** One or two sentences that close the review. Three kinds: an aspect ignored; an unresolved
   conflict among studies (theoretical or methodological); an extension or new question the literature
   raises. Signals: *however* followed by a present or present perfect clause with *few, little, no*
   (*However, few studies have examined ...*); or *although/while* + a clause with *some, many, much*,
   then a clause with *little, few, no*. Gap phrases: *few studies have examined*, *little is known
   about*, *little evidence is available on*, *no study has tested*; with a subordinator: *Although many
   studies have examined X, little is known about Y.*
4. **Purpose.** Follows directly from the gap and answers it.
   - Oriented to the report (*This paper examines ...*): present or future tense.
   - Oriented to the research activity (*This study examined ...*): past tense.
   - A yes/no research question: *whether/if* + a modal (*whether assurance would narrow the gap*). An open
     question: infinitive or noun phrase (*to identify the conditions under which ...*).
   - Purposive (*The purpose of this study is to ...*) and descriptive (*In this paper we show ...*) forms
     are both fine; keep one per paper. Purposive forms are more common in the social sciences, education,
     psychology, and economics; descriptive forms in engineering, computing, and methods papers.
   - Report orientation: *this paper / article / thesis* + *is to*, *aims to*, *describes*, *presents*, or
     *will discuss*. Activity orientation: *this study / the research* + *investigated, examined,
     analyzed*, or *The purpose of this study was to ...*.
   - Open questions can also be framed as *This paper reports the results of ... in order to determine ...*
     or *This paper reports on ...*.
5. **Value (optional).** Practical benefit or theoretical importance, written tentatively with *may* or
   *could*. Can share a sentence with the purpose. Check it against the evidence: a value claim must not
   promise more than the results deliver. Pattern: *This study / The framework proposed here* + modal +
   *contribute to, provide insights into, serve as a basis for, help explain, inform*.
   - **Modals by certainty** (most to least sure): *will* (no doubt about the future), *would* (no doubt,
     given stated conditions; common in a purpose statement: *whether X would improve Y*), *should* (a
     reasonable expectation), *may* (some doubt), *could* (more doubt). For value statements, *may* is the
     default; *will* overclaims.

Also expected in many social-science introductions: the contributions (each naming a specific result,
not a restatement of the abstract) and a one-sentence roadmap of the paper. Length: an introduction
introduces; flag one that runs much past two or three pages of a journal manuscript.

## Literature review (and the review stage of the introduction)
- **Purpose:** continues the background, shows command of the relevant work, and places the study as the
  next link in a line of research. Flag citations of common knowledge, very old work without a reason, or
  work outside the paper's question; editors object to reference lists dispersed in focus, time span, or
  quality.
- **Synthesis, not a list.** Summarize findings in the author's own words and group them; a run of
  "A (2010) found ... B (2012) found ..." is an annotated bibliography.
- **Citation focus.**
  - Information-prominent (*Assurance raises perceived credibility (Simnett et al., 2009).*): use at the
    start of the review and at transitions.
  - Author-prominent (*Simnett et al. (2009) found that ...*): use later, for the studies closest to the
    paper's own.
- **Order:** from the most distantly to the most closely related work; or chronological, for the history
  of a question; or grouped by approach, when citations are many.
- **Tense in citations.**
  - Information-prominent citation of an accepted finding: present (*Assurance raises ...*).
  - General statement about research activity, or a weak author-prominent citation of several authors:
    present perfect (*Several studies have examined ...*).
  - Author-prominent citation of one study: past for the reporting verb (*found, reported, showed*).
  - The verb inside the finding follows the author's stance: present if accepted as fact (*found that
    assurance improves*); past if limited to that study (*found that assured firms disclosed more*); a
    tentative reporting verb plus a modal if the authors themselves were tentative or only proposing
    (*suggested that assurance may improve*).
- **Sentence patterns.**
  - Information-prominent: topic + present verb + fact + (reference).
  - Research activity: level (*little research, few studies, several studies*) + present perfect + topic.
  - Weak author-prominent: topic + present perfect passive + *by several authors* (references); or
    *Several researchers have examined* + topic (references).
  - Author-prominent: author + (year) + past reporting verb + *that* + finding. Reporting verbs for
    findings: *found, showed, reported, noted, observed*; for proposals: *hypothesized, suggested,
    proposed, argued*.
- **Funnel:** the review starts with information-prominent, weak author-prominent, and general statements
  in the present and present perfect, and moves to author-prominent citations in the simple past as it
  reaches the closest studies.

## Method
- **Purpose:** let a reader in the field judge how the method shaped the results and replicate the study.
  State, do not argue; interpretation belongs elsewhere. Explain why a model or estimator was chosen.
- **Elements** (order not fixed): overview of the design; population and sample; setting; restrictions;
  sampling technique; procedure; materials or data sources; variables; statistical treatment.
- **Procedure:** step by step, in order. Past tense for what this study did; present tense for standard
  procedures others use (*Event studies typically ...*).
- **Voice:** the passive keeps the focus on the procedure; choose the voice that puts old information
  first. Short passives are fine: with the same subject, drop the second subject and *be* (*The data were
  collected and analyzed*); with different subjects, drop only the second *be* (*The data were collected
  and correlations calculated*); in a which-clause, drop *which* and *be* (*The data obtained were ...*).
  Check linked passives for ambiguity (*the selected firms were interviewed*, not *firms were selected and
  interviewed* if they are the same firms).
- **Samples and populations:** the sample this study drew, past tense (*The sample comprised ...*); the
  population it represents, present tense (*Listed firms in Taiwan file ...*).
- **Materials and data:** well-known sources or instruments are named only, in the present tense; a
  specially built instrument, index, or dataset is described in three steps (what it is and why; its main
  parts in a logical or functional order; how the parts work together), usually in the past tense.
  Integrate materials with the step that uses them.
- **Transitive verbs:** passive when the researcher acts on the material (*The index was standardized
  within year*); active when the material acts by itself (*The database records each event*); passive with
  a stated non-human agent when needed (*Ratings are provided by ...*).

## Results
- **Three elements:** where the results are (*Table 2 reports ...*), the most important findings, and a
  short comment. Short form: the finding with the table in parentheses, then the comment.
- **Order of comments:** alternating (a comment after each result) when results need separate comments;
  sequential (comments after all results) when one comment covers several results.
- **Functions of a comment:** generalize from the results, give a possible explanation, or compare with
  other studies. Keep extended interpretation for the discussion.
- **Tense:** location, present (*Table 2 presents*); findings, past (*the coefficient was positive*) unless
  the field reports results in the present, as economics often does, in which case keep one tense
  throughout; comments, present or a modal (*may reflect*, *is consistent with*); comparison with other
  studies, present.
- **Kinds of findings and their verbs:**
  - Comparisons among groups: *higher than, lower than, more likely than, the greatest among*.
  - Change over time (variable + verb + time period): up, *increase, rise, grow by, expand, reach a peak,
    jump, double, multiply*; down, *decrease, decline, fall, drop, halve, plunge*; flat, *level off,
    flatten out, remain, stop rising*. Degree: *sharply, rapidly* > *considerably, substantially* >
    *steadily, gradually, moderately* > *slightly*. Use *significantly* only for a statistical test.
  - Relationships among variables (X + verb + Y): *is associated with, is positively/negatively related
    to, correlates with, predicts*, with the controls named (*after controlling for size*).
  - Keep causal verbs (*affects, increases, leads to*) for designs that support them.

## Tables and figures
- Use a table only for repetitive data that text cannot carry; never present the same data in text, a table,
  and a figure. The text points to the key numbers; it does not repeat the table.
- Report only meaningful digits; extra digits give false precision and make comparison harder.
- Like elements read down a column, not across. Words align left; numbers align right or on the decimal.
- Three horizontal rules, no vertical rules.
- Labels must be clear without the text: name groups by what they are, not *Group 1/Group 2*; define every
  abbreviation in the note.
- Graphs: one message each; axes no longer than the data need; graphs in one paper share one design;
  readable without the text.

## Discussion
- **Order:** first what refers to the study itself (the purpose or hypotheses; the main findings, whether or
  not they support the hypotheses and how they compare with other studies; possible explanations; limitations),
  then what reaches beyond it (implications; recommendations for practice and future research).
- **Position statements:** the author's stance sits in the main clause and the information in a noun clause
  (main clause + *that* + noun clause).
  - Restating the hypothesis: *It was anticipated that ...*; *The theory led us to expect that ...*; *In
    line with this hypothesis, we expected that ...*; *The results appear inconsistent with our hypothesis
    that ...*.
  - Explaining a finding: *These results can be explained by assuming that ...*; *One reason could be that
    ...*; *It is unlikely that ...*.
  - Suggesting implications: *These findings suggest / imply / lend support to the view / provide evidence
    that ...*.
  - Recommending: *It is recommended that ... be ...* (subjunctive).
- **Tense:** purpose, hypotheses, and findings, past (*This study examined ...*; *We expected that ...*);
  explanations and limitations, past if specific to this study, present if general, or a modal for
  speculation (*may not generalize*); comparisons with other studies, present (*These results agree with
  ...*); implications and recommendations, present with modals or tentative verbs (*appears, should be
  replicated*).
- **Hypotheses not supported:** say so plainly, then explain; do not reword the hypothesis (HARKing). Any
  alternative view added after the results is labeled as such.

## Title
- Shows the topic and the scope (neither overstating nor understating), and is clear to readers in the
  area; optionally names the design (*a panel study*, *evidence from ...*).
- Has room for at least two search keywords: main variables, population, setting.
- Common forms: topic + population or setting; X and Y (a relationship); a colon title, which reads best
  when the two parts differ in length.
- Traps: a reference too topical to age well, a reference too obscure to recognize, and special characters
  (sub- and superscripts, symbols).

## Abstract
- **Moves, in order:** background (B), purpose and scope (P), method (M), main results (R), conclusion or
  implication (C). A reduced abstract keeps P, M, and R, with the emphasis on results, and may drop B.
- **Length:** the venue's limit (most journals ask for 150 to 250 words).
- **Structured abstracts:** some journals require labeled parts (for example Background, Aims, Sample,
  Method, Results, Conclusions); the same moves and tenses apply under each label.
- **Keywords:** include the terms and synonyms a database search would use, even at some cost to style.
- **Tense:** background, present; purpose, past or present perfect (or present for the paper itself);
  method and results, past; conclusion, present with tentative verbs or modals (*suggest*, *may*).
- **Consistency:** every number and direction in the abstract must match the body (numbers-check can
  verify).

## Review papers (if the manuscript is one)
- A review synthesizes, evaluates, and points to future research; it is not an annotated bibliography.
  Compared with a research paper: its purpose is to summarize, evaluate, and synthesize existing work
  rather than present new data; its structure is thematic, conceptual, or chronological rather than IMRD;
  its tone is integrative and critical; its outcome is a new perspective or framework.
- No fixed structure: start from an outline, and confirm a journal's interest and scope before writing.
- Write for a broader audience than a research paper.
- A systematic review states its question and its methods (databases, search terms, dates, languages,
  inclusion and exclusion criteria) and follows the PRISMA 2020 reporting guideline, with a flow diagram.

---

## Output
1. **Verdict** in one line: for example, "Sections follow the conventions; 3 tense inconsistencies in
   Results; no gap sentence found in the Introduction (it sits in Section 2.3; consider moving one
   sentence)."
2. **By section:** each deviation with the quoted sentence, the convention, the suggested sentence, and
   whether it is an error (grammar, inconsistency) or an optional improvement.
3. **What was checked**, and anything left to the author (field conventions, venue style).

## Sources
Rules are paraphrased from the graduate course "English Writing" (9163), 2026, and the textbooks it draws
on: Swales, J. M., & Feak, C. B. (2012), *Academic Writing for Graduate Students* (3rd ed.); Weissberg, R.,
& Buker, S. (2005), *Writing Up Research*; Gastel, B., & Day, R. A. (2022), *How to Write and Publish a
Scientific Paper*; Silvia, P. J. (2018), *Write It Up*; Liao, P.-S. (2019, 2020), guides to writing research
papers in English for Chinese-speaking authors. The examples are our own.
