# Stage Prompts and Command Forms

Pass every shell-CLI prompt via a file (`"$(cat <prompt-file>)"`) so LaTeX
backticks and `$` never expand in bash.

## Stage 0 — Proof Blueprint (Fable 5.2, high; or Astra fallback)

```sh
claude -p --model claude-fable-5-2 --effort high --disable-slash-commands \
  --permission-mode acceptEdits \
  --tools "Read,Write,Edit,Grep,Glob" --allowedTools "Read,Write,Edit,Grep,Glob" \
  --output-format json "$(cat <work-dir>/stage0-prompt.txt)" \
  </dev/null > <work-dir>/stage0.json 2> <work-dir>/stage0.err
```

Prompt (`stage0-prompt.txt`):

```text
You are creating the Proof Blueprint (Stage 0). Do NOT load any skills.
Read ONLY:
- <path>/writing-principles.md (for structure, pacing, and what to omit; do NOT write paper prose)
- <owner scope brief path>
- <mathematical notes / verified sources>
- <private verified bibliography / citation facts path, if available>

Write a compact, PROSE-FREE Proof Blueprint to <work-dir>/blueprint.md
containing ONLY paper-facing mathematics (clean definitions, theorem/
proposition/lemma hierarchy with exact hypotheses, key proof mechanisms, brief
illuminating examples, verified bibliography entries, and a concise factual
AI-provenance summary if requested), following writing-principles.md for
structure and what to omit.

Put ALL private notes—routine convention-switch checks, re-derived signs to
verify, claim-scope guards, internal verification-status notes, or
memory-recalled citation tags—in a separate file <work-dir>/stage0-notes.md.
That file is read only by the Coordinator and Astra, never by prose writers.

Do NOT write paper prose, Abstract, or Introduction. Do NOT touch files outside
<work-dir>/ or commit anything.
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
1. Preamble matching the host style note (or standard amsart), title, and
   authorized author metadata.
2. Short [TODO] placeholders for Abstract and Section 1 (Introduction).
3. Complete Body Skeleton (Sections 2–N) and \begin{thebibliography}:
   all section openings, motivations, examples, definitions, remarks,
   transitions, and exact theorem/proposition/lemma statements following
   writing-principles.md (omit any stray private verification or routine
   convention-switch notes from the blueprint).
   For every proof, write ONLY:
   `\begin{proof}\emph{[TODO for proof-filler: <1–2 line summary>]}\end{proof}`

Compile <work-dir>/main.tex in <work-dir>/ with pdflatex (zero errors or
undefined citations). Do NOT touch files outside <work-dir>/ or commit.
```

## Stage 2 — Proof-Fill ONLY (Astra High; or Fable 5.2 fallback)

```sh
codex exec -C <repo> -s workspace-write \
  -m <codex-model> -c model_reasoning_effort="high" --json \
  -o <work-dir>/stage2-fill.log.md "$(cat <work-dir>/stage2-prompt.txt)" \
  </dev/null > <work-dir>/stage2-fill.jsonl 2> <work-dir>/stage2-fill.err
```

Prompt (`stage2-prompt.txt`):

```text
You are the Proof-Filler (Stage 2). Do NOT load any skills.
Read ONLY:
1. <work-dir>/main.tex
2. <work-dir>/blueprint.md
3. <work-dir>/stage0-notes.md (if present, for flagged signs/conventions to verify)
4. <optional math notes if needed to verify a calculation>

Replace every `\begin{proof}\emph{[TODO for proof-filler: ...]}\end{proof}` in
<work-dir>/main.tex with a complete, rigorous proof (using diagrams or clear
displays where clearer than prose chases, and keeping numbered equations
minimal).
- Do NOT edit the Abstract/Introduction placeholders or rewrite section prose,
  motivations, or transitions.
- If a statement has a missing hypothesis or sign mismatch that breaks its
  proof, apply the minimal exact fix to that statement and list it in your log.
- Compile in <work-dir>/ with pdflatex (3 passes, zero errors/undefined refs).
  Do NOT touch files outside <work-dir>/ or commit.
```

## Stage 3 — Body Polish & Blank-Page Abstract + Introduction (Fresh Neon High `self` subagent)

Invoke a fresh `self` subagent (`Model: "inherit"`, `Workspace: "inherit"`):

```text
You are the Final Author & Polisher (Stage 3).
Do NOT load any skills. Read ONLY:
1. <path>/writing-principles.md
2. <owner scope brief path>
3. <optional host style note path, if any>
4. <work-dir>/blueprint.md (only for factual bib/provenance if needed)
5. <work-dir>/main.tex

Tasks:
1. Polish Sections 2–N following writing-principles.md (natural human voice,
   clean diagrams/displays where clearer, non-colliding notation), strictly
   preserving mathematical validity and any Stage 2 statement fixes.
2. Write the Abstract and Section 1 (Introduction) FROM A BLANK PAGE now that
   the body is complete.
3. Compile in <work-dir>/ with pdflatex (3 passes, zero errors/warnings/overfull
   boxes). Do NOT touch files outside <work-dir>/ or commit.
```

Keep this Stage 3 subagent alive for Stage 4 math repairs and Stage 4b.

## Stage 4 — Dual Final Check (in parallel)

Freeze a compiled-number reading copy first:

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
skills. Check every formal definition, lemma, proposition, theorem, and proof
step for mathematical correctness.
Ignore harmless intuitive simplifications in motivational prose unless a formal
statement or proof breaks. Report ONLY genuine mathematical errors, missing
hypotheses, sign errors, or proof gaps.
Give one line per numbered result (result, key step checked, any gap), and end
with exactly one line: "Audit verdict: CLEAN" or "Audit verdict: DEFECTS".
```

If `DEFECTS`: send the list to the Stage 3 Neon subagent via `send_message`,
recompile, and resume the same Astra session (`codex exec resume <tid> ... -c
sandbox_mode="read-only"`) until `Audit verdict: CLEAN`.

### 4b. Opus Plain Colleague Read (zero skills, compiled numbers)

```sh
claude -p --model opus --disable-slash-commands \
  --tools "Read" --allowedTools "Read" \
  --output-format json "$(cat <work-dir>/opus-prompt.txt)" \
  </dev/null > <work-dir>/opus-colleague.json 2> <work-dir>/opus-colleague.err
```

Prompt (`opus-prompt.txt`):

```text
Do not load any skills, repository documents, notes, or history. Read
<work-dir>/reading-copy.tex as a fellow research mathematician reading a new
preprint. Write your honest, human impressions: Does the abstract and
introduction excite you and make the main idea clear? Does the paper feel
natural, well-proportioned, and readable, or bloated/rushed? Where did you
actually feel lost, bored, or notice a real mathematical gap? Free form; cite
locations.
```

## Stage 4b — One Bounded Colleague-Feedback Pass + Re-Audit

Send `<work-dir>/opus-colleague.md` to the Stage 3 Neon subagent via
`send_message`:

```text
Read <work-dir>/opus-colleague.md. Make ONE bounded pass integrating its
highest-value clarity, proportion, and notation improvements following
writing-principles.md and the Owner Scope Brief—fixing confusion at the root
without bloating the paper or tacking on parentheticals to the introduction,
and leaving major scope choices for the owner.
Recompile cleanly (3 passes, zero errors/warnings) and summarize what you
changed and what you left for owner judgment.
```

Then re-run the read-only Astra audit (diff resume for small edits, or full
re-audit if statements/proofs were restructured) until `Audit verdict: CLEAN`,
and hand off at Gate 2.
