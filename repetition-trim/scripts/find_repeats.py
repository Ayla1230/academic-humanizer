#!/usr/bin/env python3
"""List candidate repetitions in a manuscript's plain text.

It only finds candidates; a person or the skill decides what to delete.

Checks
  near     the same modifier (hedge, intensifier, -ly adverb) twice within a
           window of sentences
  stack    two modifiers in a row ("only slightly", "very largely")
  pair     redundant pairs ("each and every", "future plans")
  ngram    the same 5- to 12-word phrase used two or more times in the body
  dup      a word typed twice in a row ("the the")

Usage
  python3 find_repeats.py paper.txt [--window 2] [--min-ngram 5]
                          [--skip-before "INTRODUCTION"] [--stop-at "REFERENCES"]
  python3 find_repeats.py new.txt --changed-from old.txt   # only report
                          candidates in sentences that changed
Standard library only. Extract text first, e.g.
  pandoc --track-changes=accept paper.docx -t plain --wrap=none -o paper.txt
"""
import argparse, re, sys
from collections import defaultdict

MODIFIERS = set('''
largely mostly generally somewhat slightly substantially considerably relatively
particularly especially clearly strongly highly also still even further rather
quite very often typically usually mainly primarily partly partially modestly
broadly closely directly explicitly essentially actually really merely simply
notably importantly indeed only fully entirely markedly sharply consistently
increasingly potentially possibly likely apparently arguably necessarily
critically fundamentally significantly crucially readily overall
'''.split())
MULTI = ['in fact', 'at least', 'in the short run', 'in the long run', 'to some extent',
         'in particular', 'more broadly', 'by contrast', 'in turn', 'as a result',
         'in other words', 'on the other hand', 'at the same time']
PAIRS = ['each and every', 'future plans', 'past history', 'end result', 'basic fundamentals',
         'first introduced', 'combine together', 'repeat again', 'still remain',
         'completely eliminate', 'current status', 'close proximity', 'final outcome',
         'new innovation', 'join together', 'may possibly', 'could potentially',
         'seems to suggest', 'appears to indicate', 'absolutely essential', 'brief summary',
         'collaborate together', 'exact same', 'general consensus', 'mutual cooperation']
STOP = set('''the a an of and or to in on for with by at from as is are was were be been
that this these those which who whom its their it they we our than then also not no'''.split())
NOT_MOD_LY = {'only', 'family', 'apply', 'supply', 'reply', 'early', 'italy', 'july',
              'rely', 'imply', 'comply', 'multiply', 'assembly', 'anomaly', 'monopoly',
              'quarterly', 'yearly', 'monthly', 'daily', 'weekly', 'firmly'}


def is_mod(w):
    w = w.lower()
    if w in MODIFIERS: return True
    return w.endswith('ly') and len(w) > 4 and w not in NOT_MOD_LY


def drop_headers(text):
    """Blank short lines that recur 3+ times (running heads, page footers)."""
    lines = text.splitlines()
    count = defaultdict(int)
    for l in lines:
        k = l.strip()
        if 0 < len(k.split()) <= 15: count[k] += 1
    return '\n'.join('' if count.get(l.strip(), 0) >= 3 else l for l in lines)


def tablelike(s):
    if len(re.findall(r'\d', s)) > 0.25 * len(s): return True          # numeric rows
    return bool(re.search(r'\S {3,}\S', s)) and len(s.split()) < 25   # column layout


def sentences(text):
    """Return (line_no, sentence). Wrapped lines of one paragraph are joined
    first, so PDF text and one-paragraph-per-line text both work; table-like
    lines and lines with no letters are skipped."""
    out, para = [], []

    def flush():
        if not para: return
        # join the paragraph, remembering where each source line starts
        joined, marks = '', []
        for ln, st in para:
            if joined.endswith('-') and re.match(r'[a-z]', st):
                joined = joined[:-1]                       # re-join a hyphenated break
            elif joined:
                joined += ' '
            marks.append((len(joined), ln))
            joined += st
        pos = 0
        for sent in re.split(r'(?<=[.!?])\s+(?=[A-Z(])', joined):
            pos = joined.index(sent, pos)
            ln = max(l for off, l in marks if off <= pos)
            if len(sent.split()) >= 4: out.append((ln, sent))
            pos += len(sent)

    for ln, line in enumerate(text.splitlines(), 1):
        st = line.strip()
        if not st or tablelike(st) or not re.search(r'[^\W\d_]', st):
            flush(); para = []; continue
        para.append((ln, st))
    flush()
    return out


def words(s):
    """Word tokens, letters of any script, digits kept (H1b, 2015, 0.12)."""
    return re.findall(r"[^\W_](?:[\w'\u2019.-]*\w)?", s)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('file')
    ap.add_argument('--window', type=int, default=2, help='sentences apart for "near"')
    ap.add_argument('--min-ngram', type=int, default=5)
    ap.add_argument('--max-ngram', type=int, default=12)
    ap.add_argument('--skip-before', default=None, help='ignore text before this line')
    ap.add_argument('--stop-at', default='REFERENCES', help='ignore text from this line on')
    ap.add_argument('--changed-from', default=None, help='previous version; report only changed sentences')
    a = ap.parse_args()

    text = drop_headers(open(a.file, encoding='utf-8').read())
    if a.skip_before and a.skip_before in text:
        head = text[:text.index(a.skip_before)]
        text = '\n' * head.count('\n') + text[text.index(a.skip_before):]
    for marker in (a.stop_at, a.stop_at.title()):
        m = re.search(r'^\s*' + re.escape(marker) + r'\s*$', text, re.M)
        if m: text = text[:m.start()]; break
    sents = sentences(text)
    changed = None
    if a.changed_from:
        old = {s for _, s in sentences(drop_headers(open(a.changed_from, encoding='utf-8').read()))}
        changed = {i for i, (_, s) in enumerate(sents) if s not in old}
    keep = (lambda i: True) if changed is None else (lambda i: any(abs(i - j) <= a.window for j in changed))
    findings = []

    # near: same modifier within the window
    seen = defaultdict(list)
    for i, (ln, s) in enumerate(sents):
        low = s.lower()
        toks = [w.lower() for w in words(s) if is_mod(w)]
        toks += [p for p in MULTI if re.search(r'\b' + re.escape(p) + r'\b', low)]
        for t in set(toks):
            for j in seen[t]:
                if i - j <= a.window and keep(i):
                    where = 'same sentence' if i == j else f'{i - j} sentence(s) apart'
                    findings.append(('near', sents[j][0], f'"{t}" repeated ({where}, lines {sents[j][0]}-{ln})'))
            if toks.count(t) > 1 and keep(i):
                findings.append(('near', ln, f'"{t}" twice in one sentence: {s[:110]}'))
            seen[t].append(i)

    for i, (ln, s) in enumerate(sents):
        if not keep(i): continue
        ws = words(s)
        # stack: a listed hedge or intensifier next to another modifier
        for x, y in zip(ws, ws[1:]):
            if x.lower() in MODIFIERS and is_mod(y) and x.lower() not in {'also', 'overall'} \
                    and not y[0].isupper():
                findings.append(('stack', ln, f'"{x} {y}": {s[:110]}'))
        # dup: same word twice with only spaces between (not "Hart, 1995; Hart")
        for m in re.finditer(r"\b([^\W\d_]+)\s+\1\b", s, re.I):
            if m.group(1).lower() not in {'that', 'had'}:
                findings.append(('dup', ln, f'"{m.group(0)}": {s[:110]}'))
        # pair
        low = s.lower()
        for p in PAIRS:
            if re.search(r'\b' + re.escape(p) + r'\b', low):
                findings.append(('pair', ln, f'"{p}"'))

    # ngram: repeated phrases across the body
    grams = defaultdict(set)
    for i, (ln, s) in enumerate(sents):
        ws = [w.lower() for w in words(s)]
        for n in range(a.min_ngram, a.max_ngram + 1):
            for k in range(len(ws) - n + 1):
                g = ws[k:k + n]
                if g[0] in STOP or g[-1] in STOP or sum(w not in STOP for w in g) < 3: continue
                grams[' '.join(g)].add(i)
    rep = {g: v for g, v in grams.items() if len(v) > 1}
    # skip citation strings and number runs ("Teece 2007 Teece et al 1997")
    rep = {g: v for g, v in rep.items()
           if not re.search(r'\b(1[89]|20)\d\d\b', g) and len(re.findall(r'\b\d', g)) < 2}
    # keep only maximal phrases: drop one contained in a longer phrase with the
    # same occurrences, then merge overlapping phrases that always co-occur
    maximal = {g for g in rep if not any(g != h and f' {g} ' in f' {h} ' and rep[h] >= rep[g] for h in rep)}
    toks = {i: ' ' + ' '.join(w.lower() for w in words(s)) + ' ' for i, (_, s) in enumerate(sents)}
    changed_any = True
    while changed_any:
        changed_any = False
        for g in sorted(maximal):
            for h in sorted(maximal):
                if g == h or rep[g] != rep[h]: continue
                gw, hw = g.split(), h.split()
                for k in range(1, len(gw)):
                    if gw[k:] == hw[:len(gw) - k]:
                        m = ' '.join(gw + hw[len(gw) - k:])
                        if all(f' {m} ' in toks[i] for i in rep[g]):
                            maximal -= {g, h}; maximal.add(m); rep[m] = rep[g]
                            changed_any = True
                        break
                if changed_any: break
            if changed_any: break
    maximal = {g for g in maximal
               if not any(g != h and f' {g} ' in f' {h} ' and rep[h] >= rep[g] for h in maximal)}
    for g in sorted(maximal, key=lambda g: (-len(rep[g]), -len(g))):
        idx = sorted(rep[g])
        if changed is not None and not any(keep(i) for i in idx): continue
        lines = ', '.join(str(sents[i][0]) for i in idx)
        findings.append(('ngram', sents[idx[0]][0], f'"{g}" x{len(idx)} (lines {lines})'))

    order = {'dup': 0, 'pair': 1, 'stack': 2, 'near': 3, 'ngram': 4}
    for kind, ln, msg in sorted(findings, key=lambda f: (order[f[0]], f[1])):
        print(f'{kind:6} line {ln:<5} {msg}')
    counts = defaultdict(int)
    for f in findings: counts[f[0]] += 1
    print('-- ' + ', '.join(f'{k} {counts[k]}' for k in order) + f'; {len(sents)} sentences scanned')


if __name__ == '__main__':
    main()
