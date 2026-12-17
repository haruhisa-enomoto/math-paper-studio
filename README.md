# math-paper-studio

Lightweight, multi-model mathematical paper drafting workflow built around
natural human exposition, role specialization across frontier models, and
zero-bloat verification.

## Philosophy

1. **Right model in the right role.**
   - **Blueprint Architect** (`Claude Fable 5.2`, or `GPT-6.3-Astra` fallback):
     distills mathematical notes into a compact, prose-free Proof Blueprint.
   - **Exposition Architect & Author** (`Gemini 4 Neon High`): owns human-facing
     storytelling—writes the Body Skeleton (Sections 2–N), polishes proofs, and
     writes the Abstract and Introduction from a **blank page** once the body is
     settled.
   - **Proof Specialist** (`GPT-6.3-Astra High`, or `Claude Fable 5.2`): fills
     only `\begin{proof}...\end{proof}` blocks without rewriting motivation.
   - **Math & Citation Auditor** (`GPT-6.3-Astra High`, read-only): verifies
     formal statements and proofs, keeping forensic citation records private.
   - **Plain Colleague Reader** (`Claude Opus`, `--disable-slash-commands`, zero
     skills, reading a compiled-number frozen copy): gives one honest human
     reaction on story, proportion, notation load, and clarity.
2. **Architecture over rule bloat.** Four structural mechanisms—role separation,
   blank-page Abstract/Introduction, compiled-number reading copies, and a
   single bounded colleague-feedback pass (Stage 4b)—replace multi-round
   defensive review ratchets.
3. **Minimal, portable principles (~35 lines).** Keep writing guidance short,
   universal, and paper-agnostic; keep host-specific formatting and phrasebooks
   in an optional ~10-line host note supplied only to writers.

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
