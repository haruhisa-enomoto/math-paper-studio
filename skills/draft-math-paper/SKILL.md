---
name: draft-math-paper
description: Orchestrate a clean, multi-model mathematics paper build (Fable blueprint, Neon body skeleton, Astra proof-fill, Neon polish + blank-page intro, Astra math audit, Opus plain colleague read, and one bounded colleague-feedback pass). Use when drafting or rebuilding a research paper from mathematical notes with minimal bloat and natural human exposition.
---

# Draft a mathematics paper (multi-model studio)

Act as the top-level coordinator for a clean, low-turn mathematical paper build.
Route turns between specialized workers, enforce isolation so workers never
drift into defensive bloat, verify builds and audits, and hand a clean compiled
PDF plus audit evidence to the owner. Never declare the paper finished or
owner-verified, and never push commits.

## Before starting

Read both short reference files completely:
- [writing principles](references/writing-principles.md) (~85 lines, portable)
- [stage prompts](references/stage-prompts.md) (exact templates and CLI forms)

Collect two tiny inputs before launching Stage 0:
1. **Owner Scope Brief (5–10 lines):** the main mathematical punchline (what
   makes the paper exciting in a seminar talk), locked decisions (authorship,
   scope boundaries, required viewpoints, disclosure), and rough taste on what
   to keep brief or omit. Never turn this into a list of micro-patches.
2. **Optional Host Style Note (~10 lines, writers only):** host LaTeX class and
   formatting conventions, optional author phrasebook path, and optional private
   citation-audit note/workflow path. Never pass host style notes to isolated
   readers.

## Roles and default models

| Stage / Role | Default worker | Invocation |
|---|---|---|
| Coordinator | `Gemini 4 Neon (High)` | top-level `agy` session |
| Stage 0 Blueprint | `Claude Fable 5.2` (`high`) — or `GPT-6.3-Astra` (`high`) | `claude -p --model claude-fable-5-2 --effort high --disable-slash-commands --permission-mode acceptEdits` |
| Stage 0 Private Citation Facts | `GPT-6.3-Astra` (`high`) | `codex exec` (read-only or network-enabled citation audit note) |
| Stage 1 Body Skeleton | `Gemini 4 Neon (High)` | fresh `self` subagent (`Model: "inherit"`, `Workspace: "inherit"`) |
| Stage 2 Proof-Fill | `GPT-6.3-Astra` (`high`) — or `Claude Fable 5.2` (`high`) | `codex exec -m <codex-model> -c model_reasoning_effort="high" -s workspace-write` |
| Stage 3 Polish + Blank-Page Intro | `Gemini 4 Neon (High)` | fresh `self` subagent (`Model: "inherit"`, `Workspace: "inherit"`) |
| Stage 4 Math Auditor | `GPT-6.3-Astra` (`high`, read-only) | `codex exec -m <codex-model> -c model_reasoning_effort="high" -s read-only` |
| Stage 4 Plain Colleague Reader | `Claude Opus` (`--disable-slash-commands`, ZERO skills) | `claude -p --model opus --disable-slash-commands --tools "Read" --allowedTools "Read"` |
| Stage 4b Colleague-Feedback Pass | `Gemini 4 Neon (High)` (resumed from Stage 3) + `Astra` diff re-audit | `send_message` + `codex exec resume` (`read-only`) |

Always verify the most capable Codex model slug in `~/.codex/models_cache.json`
when starting a new session. Pass prompts to shell CLIs via files
(`"$(cat prompt.txt)"`) so LaTeX backticks and `$` never expand in bash.

## The 5-stage workflow

```text
Gate 0   Owner gives 5–10 line Scope Brief (+ optional Host Style Note)
Stage 0  Fable 5.2 writes prose-free Proof Blueprint (+ Astra verified bib/citations)
Stage 1  Fresh Neon writes Body Skeleton (Sections 2–N only, [TODO] proofs, NO Abstract/Intro)
         [Optional Gate 1: quick owner skim of the skeleton if requested]
Stage 2  Astra fills ONLY \begin{proof}...\end{proof} blocks (no prose/intro rewrites)
Stage 3  Fresh Neon polishes body proofs + writes Abstract & Introduction from a BLANK PAGE
Stage 4  In parallel:
           - Astra read-only full math audit (formal statements & proofs ONLY)
             -> Neon repairs any local math slips -> Astra re-audits until CLEAN
           - Opus plain colleague read (zero skills, compiled-number reading copy)
Stage 4b ONE bounded colleague-feedback pass:
           - Neon integrates Opus's high-value clarity/proportion improvements
             (without bloating the paper or creating a multi-round loop)
           - Astra resumes read-only to re-audit the Stage 4b diff until CLEAN
Gate 2   Handoff to owner: compiled PDF, CLEAN math audit, Opus colleague read, and diff summary
```

## Non-negotiable isolation and anti-bloat rules

1. **No legacy checklist leakage.** Every stage worker runs with
   `--disable-slash-commands` (or explicit instruction not to load legacy
   paper-writing/review skills) and reads ONLY `references/writing-principles.md`,
   the Owner Scope Brief, the optional Host Style Note (writers only), and the
   explicit stage input artifacts.
2. **Never patch an Introduction across multiple review rounds.** Write the
   Abstract and Introduction **once, from a blank page** in Stage 3 after the
   body is complete and verified, and refine at most once in Stage 4b.
3. **Separate private verification from public prose.** Forensic citation
   locators, source-convention checks, and priority notes stay in private audit
   files—never copied into the manuscript.
4. **Compiled-number reading copies for readers.** Before launching Stage 4's
   Opus colleague read, run `scripts/freeze_reading_copy.py <main.tex> <reading-copy.tex> --aux <main.aux>`
   so `\ref`, `\eqref`, and `\label` resolve to exact compiled numbers while
   preserving 1-to-1 line numbers. Readers then feel the exact working-memory
   cost a human PDF reader feels.
5. **Bounded Stage 4b.** Stage 4b is strictly a **single** pass absorbing clear
   improvements from Opus's colleague read (e.g., fixing a terminology slip,
   moving a motivating example earlier, untangling symbol collisions, adopting a
   cleaner proof step), followed by Astra's read-only diff re-audit. Never turn
   Stage 4b into an open-ended review loop; escalate structural or taste choices
   to the owner at Gate 2.

## Verification at every stage

- Confirm clean `pdflatex` compilation (3 passes, zero errors, zero undefined
  references/citations, no bad overfull boxes) after Stages 1, 2, 3, and 4b.
- Confirm `Audit verdict: CLEAN` with a per-result verification record before
  Gate 2 handoff.
- Report exact metrics at Gate 2: page count, total/intro/abstract word counts,
  numbered-equation and `\eqref` counts, citation-audit coverage, and all
  uncommitted or scratch files produced. The owner's own reading decides when
  the manuscript is done.
