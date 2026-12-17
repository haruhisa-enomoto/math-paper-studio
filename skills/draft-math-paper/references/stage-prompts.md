# Stage Prompts and Verified Command Forms

Write every shell-CLI prompt to a scratch file and pass it via
`"$(cat <prompt-file>)"` so LaTeX backticks and `$` never expand in bash.

## Stage 0 — Proof Blueprint (Fable 5.2, high; or Astra fallback)

```sh
claude -p --model claude-fable-5-2 --effort high --disable-slash-commands \
  --permission-mode acceptEdits \
  --tools "Read,Write,Edit,Grep,Glob" --allowedTools "Read,Write,Edit,Grep,Glob" \
  --output-format json "$(cat <work-dir>/stage0-prompt.txt)" \
  </dev/null > <work-dir>/stage0.json 2> <work-dir>/stage0.err
```

Prompt template (`stage0-prompt.txt`):

```text
You are creating the Proof Blueprint (Stage 0). Do NOT load any skills.

Read ONLY:
- <owner scope brief path>
- <mathematical thread notes / verified sources>
- <private verified bibliography / citation facts path, if available>

Write a compact, PROSE-FREE, mathematically sharp Proof Blueprint to
<work-dir>/blueprint.md. Organize the cleanest definitions, theorem/proposition/
lemma hierarchy, exact hypotheses (explicitly noting which assumptions—e.g.
characteristic, finiteness—are needed in each part), standing conventions, and
key proof mechanisms. Also follow these structural rules:
- Include a small motivating toy example (e.g., the simplest or degenerate
  specialization, even if it fails a later hypothesis) right alongside each
  major general construction.
- Keep global standing conventions minimal; assign specialized notation,
  cochain conventions, or auxiliary machinery to the exact section where it is
  first used (just-in-time, not in an upfront dump), and avoid reusing the same
  symbol for unrelated objects across sections.
- Keep every theorem and proposition well-proportioned: avoid both long flat
  single-paragraph statements and overstuffed 4–5 part jumbo statements by
  splitting distinct or heavy claims into focused results.
Keep external comparisons strictly citation-only (do not
reconstruct other papers' constructions). End with:
1. Clean verified bibliography entries (standard human citations, no forensic
   locators);
2. Brief factual provenance summary if an AI-usage disclosure is requested.

Do NOT write paper prose, Abstract, or Introduction. Do NOT touch any file
outside <work-dir>/. Do NOT commit anything.
```

## Stage 1 — Body Skeleton ONLY (Fresh Neon High `self` subagent)

Invoke a fresh `self` subagent (`Model: "inherit"`, `Workspace: "inherit"`):

```text
You are the Exposition Architect (Stage 1: Body Skeleton ONLY).
Do NOT load any skills. Read ONLY:
1. <path>/writing-principles.md
2. <owner scope brief path>
3. <optional host style note path, if any>
4. <work-dir>/blueprint.md

Write <work-dir>/main.tex containing:
1. Clean LaTeX preamble matching the host style note (or standard amsart),
   title, authorized author metadata, and table of contents if requested.
2. Short placeholders for Abstract and Section 1 (Introduction):
   "[TODO: to be written from a blank page after the body is complete.]"
3. The COMPLETE Body Skeleton (Sections 2 through the final section) plus
   \begin{thebibliography}:
   - Write all section/subsection openings, conceptual motivations and
     analogies (starting from the concrete source picture), natural Definitions,
     Settings, Examples, Remarks, transitions, and exact Theorem/Proposition/
     Lemma/Corollary statements.
   - For every proof, write ONLY a concise placeholder:
     `\begin{proof}\emph{[TODO for proof-filler: <1–2 line summary from blueprint.md>]}\end{proof}`
   - Follow writing-principles.md strictly (sparse `[...]` theorem captions,
     minimal equation numbering, clean human citations, no throwaway aliases).

Compile <work-dir>/main.tex in <work-dir>/ with pdflatex (zero errors, zero
undefined citations). Do NOT touch files outside <work-dir>/ or commit.
```

## Stage 2 — Proof-Fill ONLY (Astra High; or Fable 5.2 fallback)

```sh
codex exec -C <repo> -s workspace-write \
  -m <codex-model> -c model_reasoning_effort="high" --json \
  -o <work-dir>/stage2-fill.log.md "$(cat <work-dir>/stage2-prompt.txt)" \
  </dev/null > <work-dir>/stage2-fill.jsonl 2> <work-dir>/stage2-fill.err
```

Prompt template (`stage2-prompt.txt`):

```text
You are the Proof-Filler (Stage 2). Do NOT load any skills.
Read ONLY:
1. <work-dir>/main.tex (the Body Skeleton)
2. <work-dir>/blueprint.md (the Proof Blueprint)
3. <optional underlying math notes if needed to verify a sign/calculation>

Replace every `\begin{proof}\emph{[TODO for proof-filler: ...]}\end{proof}` in
<work-dir>/main.tex with a complete, rigorous, self-contained proof.
- Do NOT edit the Abstract or Introduction placeholders.
- Do NOT rewrite section openings, motivations, remarks, or transitions, and
  do NOT add defensive external comparison proofs.
- Keep numbered equations minimal, avoid throwaway local aliases, and display
  exact sequences, distinguished triangles, or commutative diagrams where
  diagram chasing is clearer than prose map descriptions.
- If a skeleton statement has a missing hypothesis or sign mismatch that makes
  the proof fail, make the minimal exact mathematical fix in that statement and
  list it in your summary for Stage 3.
- Compile <work-dir>/main.tex in <work-dir>/ with pdflatex (3 passes, zero
  errors/undefined refs). Do NOT touch files outside <work-dir>/ or commit.
```

## Stage 3 — Body Polish & Blank-Page Abstract + Introduction (Fresh Neon High `self` subagent)

Invoke a fresh `self` subagent (`Model: "inherit"`, `Workspace: "inherit"`):

```text
You are the Final Author & Polisher (Stage 3).
Do NOT load any skills. Read ONLY:
1. <path>/writing-principles.md
2. <owner scope brief path>
3. <optional host style note path, if any>
4. <work-dir>/blueprint.md (only for factual provenance/bib if needed)
5. <work-dir>/main.tex (body-complete manuscript with [TODO] Abstract/Intro)

Tasks:
1. Polish Sections 2–N with fresh eyes: smooth compressed or robotic proof
   prose into natural human mathematical English, convert dense prose
   map-chasing into clean `tikz-cd` commutative diagrams or displayed exact
   sequences/triangles where clearer, eliminate throwaway aliases and notation
   collisions, and preserve 100% of mathematical validity (including any Stage 2
   statement fixes).
2. Write the Abstract and Section 1 (Introduction) COMPLETELY FROM A BLANK
   PAGE, knowing the exact finished body: seminar-talk opening leading with the
   central idea, clean main-theorem statements matching the body, concise
   context, Organization, Conventions and notation, and any authorized
   disclosure.
3. Compile <work-dir>/main.tex in <work-dir>/ with pdflatex (3 passes, zero
   errors, zero warnings, zero undefined refs/citations, no bad overfull boxes).
   Do NOT touch files outside <work-dir>/ or commit.
```

Keep this Stage 3 subagent alive for Stage 4 math repairs and Stage 4b!

## Stage 4 — Dual Final Check (in parallel)

First freeze a compiled-number reading copy:

```sh
python3 <skill-dir>/scripts/freeze_reading_copy.py \
  <work-dir>/main.tex <work-dir>/reading-copy.tex --aux <work-dir>/main.aux
```

### 4a. Astra Full Math Audit (read-only)

```sh
codex exec -C <repo> -s read-only -m <codex-model> -c model_reasoning_effort="high" \
  --json -o <work-dir>/math-audit.md "$(cat <work-dir>/audit-prompt.txt)" \
  </dev/null > <work-dir>/math-audit.jsonl 2> <work-dir>/math-audit.err
```

Prompt (`audit-prompt.txt`):

```text
Do a full mathematical audit of <work-dir>/main.tex, TeX only. Do NOT load any
paper-writing or review skills. Check every formal definition, lemma,
proposition, theorem, and proof step for mathematical correctness (signs,
hypotheses, quantifiers, exactness, actions, grading shifts, duality, dimension
counts).
IMPORTANT: Ignore harmless intuitive simplifications in motivational prose
unless a formal theorem or proof actually breaks. Report ONLY genuine
mathematical errors, missing hypotheses, sign errors, or proof gaps.
For each numbered result give one line: the result, the key step you checked,
and any gap. End with exactly one line:
"Audit verdict: CLEAN" or "Audit verdict: DEFECTS".
```

If `DEFECTS`: send the surgical list to the Stage 3 Neon subagent via
`send_message`, recompile, and resume the same Astra session (`codex exec resume
<tid> ... -c sandbox_mode="read-only"`) until `Audit verdict: CLEAN`.

### 4b. Opus Plain Colleague Read (zero skills, compiled numbers)

```sh
claude -p --model opus --disable-slash-commands \
  --tools "Read" --allowedTools "Read" \
  --output-format json "Do not load any skills, repository documents, notes, or history. Read <work-dir>/reading-copy.tex as a fellow research mathematician reading a new preprint (or listening to a seminar talk turned into a paper). Write your honest, human impressions: Does the abstract and introduction excite you and make the main idea clear? Does the paper feel natural, well-proportioned, and readable, or bloated/rushed? Where did you actually feel lost, bored, or notice a real mathematical gap? Free form; cite locations." \
  </dev/null > <work-dir>/opus-colleague.json 2> <work-dir>/opus-colleague.err
```

## Stage 4b — One Bounded Colleague-Feedback Pass + Diff Re-Audit

Send `<work-dir>/opus-colleague.md` to the Stage 3 Neon subagent via
`send_message`:

```text
Read the plain colleague review at <work-dir>/opus-colleague.md. Make ONE clean,
bounded pass integrating its highest-value improvements (fixing any terminology
or sign slips, untangling major notation collisions, improving motivation/
example placement, or adopting clearly cleaner proof simplifications)—while
strictly respecting writing-principles.md and the Owner Scope Brief (fix
confusion at the root—merge, restructure, or delete the trigger rather than
bolting on floating defensive sentences; do NOT bloat the paper, do NOT add
defensive comparisons, and leave major scope choices for the owner). Recompile cleanly with pdflatex (3 passes, zero errors/
warnings) and list exactly what you changed and what you left for owner judgment.
```

Then resume the Stage 4 Astra read-only math auditor on the Stage 4b diff until
`Audit verdict: CLEAN`, and hand off to the owner at Gate 2.
