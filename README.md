# math-paper-studio

Lightweight, multi-model mathematical paper drafting workflow built around
natural human exposition, role specialization across frontier models, and
zero-bloat verification.

## Philosophy

1. **Right model in the right role.**
   - **Blueprint Architect** (`Claude Fable 5.2`, or `GPT-6.3-Astra` fallback):
     distills verified mathematical notes into a clean, prose-free Proof
     Blueprint with sharp formulations and exact hypotheses.
   - **Exposition Architect & Author** (`Gemini 4 Neon High`): owns all
     human-facing storytelling—writes the Body Skeleton (Sections 2–N), polishes
     proofs into natural mathematical English, and writes the Abstract and
     Introduction from a **blank page** once the body is settled.
   - **Proof Specialist** (`GPT-6.3-Astra High`, or `Claude Fable 5.2`): fills
     only `\begin{proof}...\end{proof}` blocks, boxed out of rewriting
     motivation or adding defensive digressions.
   - **Math & Citation Auditor** (`GPT-6.3-Astra High`, read-only): verifies
     formal statements and proofs without nitpicking intuitive motivation, and
     keeps forensic citation evidence in private audit records rather than in
     manuscript prose.
   - **Plain Conference-Colleague Reader** (`Claude Opus`, `--disable-slash-commands`,
     zero skills, reading a compiled-number frozen copy): delivers one honest
     human reaction on story, proportion, notation load, and clarity.
2. **No multi-round defensive patch ratchet.** Instead of 5–7 iterative
   adversarial review rounds that double the Introduction and bloat secondary
   comparisons, run a clean 5-stage build plus **one** bounded colleague-feedback
   pass (Stage 4b) with a fast math diff re-audit.
3. **Tiny, portable principles (~85 lines).** Keep writing guidance short,
   paper-agnostic, and taste-first; keep host-specific formatting and phrasebooks
   in an optional ~10-line host note supplied only to writers, never to readers.

## Layout

```text
skills/draft-math-paper/
├── SKILL.md
├── references/
│   ├── writing-principles.md
│   └── stage-prompts.md
└── scripts/
    └── freeze_reading_copy.py
```

## Installation

Symlink `skills/draft-math-paper` into your agent skill directories:

```sh
ln -sfn /path/to/math-paper-studio/skills/draft-math-paper ~/.gemini/config/skills/draft-math-paper
ln -sfn /path/to/math-paper-studio/skills/draft-math-paper ~/.claude/skills/draft-math-paper
```
