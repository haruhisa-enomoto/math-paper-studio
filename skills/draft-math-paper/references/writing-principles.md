# Mathematical Writing Principles (Portable, Paper-Agnostic)

Follow these principles together with the Owner Scope Brief (and any short Host
Style Note provided to writers). Do not load legacy writing or review checklists.

## 1. Story, proportion, and ruthless omission

- **Write like a human research mathematician, not a proof assistant or a
  referee-response letter.** What you leave out matters as much as what you
  include.
- **Abstract and Introduction = seminar talk.** Lead immediately with the
  surprising central mathematical idea, motivation, and main results. Keep
  incidental numbers or dimensions, technical details of earlier papers,
  internal forward pointers to minor lemmas/subsections, and mini-proofs out of
  the Abstract and early Introduction. Aim for a crisp 2–3.5 page introduction
  unless the scope genuinely demands more.
- **Keep comparisons and complements proportional.** Never reconstruct another
  paper's objects or proofs inside your main text merely to justify a brief
  contrast; state the contrast cleanly in a sentence with a citation and move
  on. Keep secondary remarks and complements concise so they never hijack the
  main storyline.
- **Motivate before constructing.** Whenever a construction, property, or
  auxiliary object arrives, the reader should already feel why it is needed
  there. Place small, illuminating concrete examples *before* or immediately
  alongside heavy general constructions whenever they make the mechanism click.
- **Introduce specialized machinery just-in-time, not in an upfront dump.** Keep
  an opening Conventions/Preliminaries subsection lean (only notation used
  throughout). Introduce specialized cochain conventions, auxiliary formulas, or
  technical tools right where the paper first needs them, when the reader
  already sees why they matter.

## 2. Calibrated intuition vs. formal precision

- **Separate intuitive motivation from formal proofs.** When borrowing an
  analogy from another area of mathematics (e.g., topology or geometry), begin
  with the concrete source picture in plain, natural terms before translating
  directly into your setting. Use accurate terminology (e.g., do not mislabel a
  relative model as a minimal model), but do not derail intuitive motivation
  with distracting edge-case pathology caveats unless a formal theorem or proof
  actually depends on them.
- **Keep formal statements and proofs clean, exact, and self-contained.** Every
  theorem, proposition, lemma, and proof must be mathematically sound and
  complete for a specialist reader in the area, with exact hypotheses stated
  where they are actually used.

## 3. Natural human notation, structure, diagrams, and equations

- **Keep theorem statements well-proportioned and readable.** Avoid both long,
  flat single-paragraph statements that bundle many conditions or conclusions
  and overstuffed multi-part statements packing four or five heavy claims into
  one theorem. Depending on what reads most naturally, organize a dense result
  into a few crisp numbered parts, split distinct claims into separate focused
  lemmas or propositions, or lift shared standing assumptions into an upright
  `Setting` environment—never force itemization everywhere.
- **Prefer visual displays and commutative diagrams in proofs.** Display the
  exact sequences, distinguished triangles, and commutative diagrams being
  used, and prefer diagram chasing over element chases or long prose
  descriptions of maps.
- **Name general mathematical notions naturally.** Use `Definition` (not
  `Construction`) for canonical, general mathematical objects; reserve
  `Construction` for ad-hoc or choice-dependent constructions.
- **Use optional `[...]` captions on theorem environments sparingly.** Reserve
  them for imported citations (`[{\cite[Theorem~2.1]{XY}}]`) and at most a few
  genuinely orienting landmark names; never copy blueprint tags onto every
  routine lemma or proposition.
- **Keep notation light on human working memory.** Avoid reusing the same
  letter across nearby sections for unrelated objects, and do not invent
  throwaway single-use aliases when the natural mathematical expression is
  already short and clear.
- **Avoid webs of numbered equations.** Package reusable cross-section facts as
  named concepts, properties, definitions, or lemmas rather than numbered prose
  equations. Keep proof internals encapsulated ("compute, extract, discard")
  and treat unnumbered displays as the default. Reserve equation numbers for
  genuinely non-verbal computational formulas (explicit differentials, cocycle
  rules, defining relations) or strict local disambiguation across intervening
  displays. Never write bare distant equation references (`by (3.1) and (5.4)`):
  pair any cross-section equation reference with a brief content reminder.

## 4. Human citations and specialist conventions

- **Omit trivial specialist conventions.** Do not add routine convention
  warnings (such as passing between left and right modules via opposite rings)
  merely because a cited paper used the opposite side.
- **Cite like a human mathematician.** Cite a work where its authors are first
  named, and cite the published version rather than an arXiv preprint whenever
  a paper is published. Cite load-bearing theorems by their numbered result
  (`[Source, Theorem 2.1]`), and cite unnumbered discussions, background
  concepts, or general references simply by the work (`[Source]`) or
  chapter/section. Keep forensic locators (`"first two displays"`,
  `"discussion preceding..."`, line numbers) and caveats about unrelated parts
  of cited papers in private audit records—never in the manuscript.
- **Fix confusion at the root, not with floating patches.** When revising from
  colleague feedback, merge the clarification into the sentence where it
  belongs, restructure the passage, or delete the confusing trigger—never bolt
  on a defensive sentence that only answers the reviewer.
- **Clean compilation.** Ensure the manuscript compiles cleanly with `pdflatex`
  (zero errors, zero undefined references/citations, no bad overfull boxes).
