---
name: repetition-trim
description: After every revision of a manuscript, find descriptive words and phrases that are repeated more than they need to be - the same hedge, intensifier, or adverb in nearby sentences, stacked modifiers, redundant pairs, the same phrase restated across sections, and doubled words - delete the ones whose removal changes nothing in the paper's meaning, scope, evidence, or hedging, and then smooth the sentences around each deletion so the passage reads well again. Deletions and repairs are made as sentence-level tracked changes; nothing is moved across paragraphs and no number, citation, defined term, result, or hypothesis is touched. Use automatically on each new version of a paper or proposal, when an author asks to cut repetition or wordiness, or when a word limit is tight.
version: 0.1.0
license: MIT
allowed-tools: [Read, Grep, Glob, Bash, Edit, Write, AskUserQuestion]
---

# Repetition Trim

Each revision tends to add words: a hedge here, an "also" or "largely" there, a phrase copied from the
introduction into the discussion. This skill runs on every new version. It finds repeated description,
deletes what the paper does not need, and then repairs the sentences around each deletion.

It is separate from academic-humanizer (AI tells and the final proofread), section-conventions (what each
section says and in which tense), hypothesis-review, and numbers-check. Run it before the humanizer's
Layer 8 proofread, because the proofread should see the trimmed text.

## When to use
- Automatically, on every finished version of a manuscript or proposal (with the other end-of-version checks).
- When an author asks to cut repetition, redundancy, or wordiness.
- When a word or page limit is tight: the words saved are reported.

## Core rule: delete only what changes nothing
A repeated word or phrase may be deleted only if **all** of these stay the same after the deletion:
1. **Meaning and scope.** The claim says the same thing about the same firms, years, and conditions.
   "only" and "even" often carry scope: "only among assured firms" is not decoration.
2. **Strength of evidence and hedging.** A hedge tied to a result (Layer 3 of academic-humanizer) stays.
   Delete a second hedge on the same claim, never the only one. Do not turn "may be associated" into
   "is associated".
3. **Defined terms and key terms.** A construct is called the same thing every time; repeating it is
   correct (no elegant variation). Never delete or swap a defined term to avoid repetition.
4. **Numbers, citations, results, and hypotheses.** Never change them. Hypothesis wording is frozen
   (HARKing guard), even when hypotheses repeat each other's phrasing.
5. **Signposting the reader needs.** "Developed after the main results were known" each time a post hoc
   analysis is reported keeps post hoc work apart from planned work. That repetition stays.
6. **Grammar.** If the sentence cannot be repaired in place (step 3 of the process) without rewriting it,
   leave the word and report it instead.

If any test fails or is uncertain, keep the word and list it as "kept, with reason".

## What to look for
| Kind | Example | Usual action |
|---|---|---|
| Same modifier in nearby sentences (within two) | "largely ... largely", "also ... also", "only ... only" | Delete the one that adds least; keep the one that carries scope or a hedge |
| Same modifier twice in one sentence | "how completely a firm reports ..., completely ..." | Delete one, or replace one with nothing rather than a synonym |
| Stacked modifiers | "especially likely", "only slightly", "very largely" | Keep one if one suffices; keep both if each changes the claim |
| Redundant pair | "future plans", "may possibly", "end result" | Delete the redundant half (see humanizer 8.1) |
| Same phrase restated (5+ words) across sections | "changed little in the short run" in the introduction and the discussion | Keep it where it does work; shorten the restatement or replace it with a back-reference ("this pattern", "as reported above") |
| Same point restated in adjacent sentences, or in a paragraph's first and last sentences | | Delete the restatement unless the last sentence draws a new implication |
| Doubled word | "the the" | Always delete (an error) |

**Usually keep:**
- Key terms and parallel wording that is intentional (hypotheses, a set of matched results, a list).
- A summary that the section's convention expects: abstract, introduction preview, and conclusion may
  repeat findings in different words. Flag only word-for-word copies of a whole sentence.
- A repeated hedge when each sits on a different claim.
- Repetition in tables, figure notes, and the reference list (out of scope).

## Process
1. **Find candidates.** Extract plain text and run the script:
   ```
   pandoc --track-changes=accept paper.docx -t plain --wrap=none -o new.txt
   python3 scripts/find_repeats.py new.txt --skip-before "INTRODUCTION"
   python3 scripts/find_repeats.py new.txt --changed-from old.txt   # what this revision introduced
   ```
   The script lists `dup`, `pair`, `stack`, `near`, and `ngram` candidates with line numbers. It finds
   candidates only; it does not decide. On every revision, read the `--changed-from` report first (new
   repetition is the usual source), then the whole-document report for anything that has built up over
   several versions. Read each candidate in its paragraph; also look for repeated points the script
   cannot see (same idea, different words).
2. **Decide.** Apply the core rule to each candidate. Record: kept (with reason) or deleted.
3. **Delete and repair.** For each deletion, fix what the deletion leaves behind in the same sentence:
   - articles and agreement ("a largely positive" -> "a positive"; a/an before the new first sound),
   - commas and conjunctions left hanging (", and", "but, rather"),
   - a sentence that now opens weakly or with a dangling connector.
4. **Recompose for flow.** After the deletions in a paragraph, read the paragraph as a whole:
   - Restore the link between sentences with old-to-new order or one connector, as in academic-humanizer
     8.9; do not add a connector the passage did not need.
   - If a restatement was cut, make sure the next sentence still connects to the one before it, using a
     back-reference such as "this pattern" or "this result" where needed.
   - Merge two adjacent sentences in the same paragraph only if the deletion left one too short to stand,
     or the author agrees. Never move a sentence to another paragraph or section; no reorganization.
   - Keep each repaired sentence close to the original wording; this pass trims, it does not rewrite.
5. **Make the edits as Word tracked changes**, author "Claude", one sentence at a time (the docx workflow:
   unpack, merge runs, tracked deletions and insertions, pack, validate). Check the accepted text with
   pandoc and a word-level diff, and compare page counts before and after.
6. **Re-run the script** on the edited text to confirm that no deletion created a new repetition (for
   example, two sentences now starting the same way), then hand over to the humanizer's Layer 8 proofread.

## Errors versus improvements
- **Error (fix in any version):** a doubled word; a word repeated in one sentence in a way that breaks
  grammar or makes the sentence ambiguous; a redundant pair that reads as a mistake ("may possibly").
- **Improvement (optional):** everything else. A version with no errors is ready; offer improvements,
  and say how many words they save, but do not hold the version for them.
- When the space budget is tight, list improvements in order of words saved.

## Output
Verdict first, then:
1. **Verdict:** ready (no repetition errors) or not, with the count of errors and improvements.
2. **Deleted:** each deletion with line, original phrase, and the error/improvement class.
3. **Recomposed:** each sentence repaired after a deletion, before and after.
4. **Kept, with reason:** candidates left in place (key term, hedge on a result, scope word, post hoc
   signpost, hypothesis wording, section convention).
5. **Words saved:** total, and the new word count if the venue has a limit.
6. **Not verified:** anything the text could not settle (for example, whether a phrase in the abstract
   must match the submission-system abstract).

Deliver the tracked-change Word file when the source was Word; otherwise give the edits as before/after
pairs.

## Script
`scripts/find_repeats.py` (Python 3, standard library only). Options:
- `--window N` sentences apart for `near` (default 2)
- `--min-ngram`, `--max-ngram` phrase length for `ngram` (default 5 and 12)
- `--skip-before TEXT` ignore the title page and abstract; `--stop-at TEXT` ignore from the references on
  (default `REFERENCES`)
- `--changed-from OLD` report only candidates near sentences that changed since the old version

It joins wrapped lines into paragraphs (PDF text works), drops running heads that recur on every page,
skips table rows, and ignores citation strings and runs of numbers in phrase matches.
