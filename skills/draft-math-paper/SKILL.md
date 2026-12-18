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

Read both reference files completely:
- [writing principles](references/writing-principles.md) (~35 lines, portable)
- [stage prompts](references/stage-prompts.md) (templates and CLI forms)

Collect two tiny inputs before launching Stage 0:
1. **Owner Scope Brief (5–10 lines):** the central mathematical idea, locked
   decisions (authorship, scope, required viewpoints, disclosure), and rough
   taste on what to keep brief or omit.
2. **Optional Host Style Note (~10 lines, writers only):** host LaTeX class and
   formatting conventions, optional phrasebook path, and optional private
   citation-audit path. Never pass host style notes to isolated readers.

## Roles and default models

| Stage / Role | Default worker | Invocation |
|---|---|---|
| Coordinator | `Gemini 4 Neon (High)` | top-level `agy` session |
| Stage 0 Blueprint | `Claude Fable 5.2` (`high`) — or `GPT-6.3-Astra` (`high`) | `claude -p --model claude-fable-5-2 --effort high --disable-slash-commands --permission-mode acceptEdits` |
| Stage 0 Citation Facts | `GPT-6.3-Astra` (`high`) | `codex exec` (private citation-audit note) |
| Stage 1 Body Skeleton | `Gemini 4 Neon (High)` | fresh `self` subagent (`Model: "inherit"`, `Workspace: "inherit"`) |
| Stage 2 Proof-Fill | `GPT-6.3-Astra` (`high`) — or `Claude Fable 5.2` (`high`) | `codex exec -m <codex-model> -c model_reasoning_effort="high" -s workspace-write` |
| Stage 3 Polish + Blank-Page Intro | `Gemini 4 Neon (High)` | fresh `self` subagent (`Model: "inherit"`, `Workspace: "inherit"`) |
| Stage 4 Math Auditor | `GPT-6.3-Astra` (`high`, read-only) | `codex exec -m <codex-model> -c model_reasoning_effort="high" -s read-only` |
| Stage 4 Plain Colleague Reader | `Claude Opus` (`--disable-slash-commands`, zero skills) | `claude -p --model opus --disable-slash-commands --tools "Read" --allowedTools "Read"` |
| Stage 4b Colleague-Feedback Pass | `Gemini 4 Neon (High)` (Stage 3) + `Astra` re-audit | `send_message` + `codex exec` (`read-only`) |

Verify the best Codex model slug in `~/.codex/models_cache.json` at session
start. Pass shell-CLI prompts via files (`"$(cat prompt.txt)"`).

## The 5-stage workflow

```text
Gate 0   Owner gives 5–10 line Scope Brief (+ optional Host Style Note)
Stage 0  Fable 5.2 writes blueprint.md + private stage0-notes.md (+ Astra verified bib)
Stage 1  Fresh Neon writes Body Skeleton (Sections 2–N, [TODO] proofs, NO Intro)
         [Optional Gate 1: quick owner skim of the skeleton if requested]
Stage 2  Astra fills ONLY \begin{proof}...\end{proof} blocks
Stage 3  Fresh Neon polishes body proofs + writes Abstract & Intro from a BLANK PAGE
Stage 4  In parallel:
           - Astra read-only full math audit -> Neon fixes slips -> CLEAN
           - Opus plain colleague read (zero skills, compiled-number reading copy)
         [Optional Gate 1.5: owner skims Intro + Opus read + optional triage menu,
          approving/vetoing items before Stage 4b runs]
Stage 4b ONE bounded colleague-feedback pass (Neon) + Astra read-only re-audit -> CLEAN
Gate 2   Handoff: compiled PDF, CLEAN math audit, Opus read, and metrics
```

## Four architectural guardrails

1. **Strict isolation:** every worker runs without legacy paper-writing/review
   skills and reads only its explicit stage inputs. Keep `stage0-notes.md`
   private to the Coordinator and Astra—never pass it to Neon or Opus.
2. **Blank-page Abstract & Introduction:** written once in Stage 3 after the
   body is proved, and refined at most once in Stage 4b.
3. **Compiled-number reading copies:** run `scripts/freeze_reading_copy.py
   <main.tex> <reading-copy.tex> --aux <main.aux>` before Opus reads so
   `\ref`/`\eqref`/`\label` resolve to exact compiled numbers (1-to-1 lines).
4. **One bounded Stage 4b pass:** absorb high-value clarity and proportion
   improvements (incorporating Opus's approved points plus any Gate 1.5 owner
   picks and vetoes) once, re-audit with Astra until `CLEAN`, and escalate taste
   or major scope choices to the owner at Gate 2. Never loop.

## Verification

- Confirm clean `pdflatex` compilation (3 passes, zero errors, zero undefined
  refs/citations, no bad overfull boxes) after Stages 1, 2, 3, and 4b.
- Confirm `Audit verdict: CLEAN` before Gate 2 handoff.
- Report exact metrics at Gate 2 (pages, total/intro/abstract words, numbered
  equations and `\eqref`s, and scratch/uncommitted files). The owner decides
  when the manuscript is done.
