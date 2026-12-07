Grade my solution to a textbook exercise, a theorem variant (V-item, see Mode B step 3b), or my proof of a theorem from the section I'm studying, like `/check` does, then credit it to the skill trees with **placement rules** (CLAUDE.md §6, *Exercise credit*). Use `/exercises` for work done while progressing through a textbook. `/check` is for problems I come across outside that, and it keeps its own credit rules.

**Pick the mode from my input:**
- **Mode A (grade and credit):** the input contains an exercise or theorem statement together with my solution. Follow steps 1–6.
- **Mode B (plan):** the input is only a book and section/chapter (e.g. "Hogg 1.4"), or it is empty. Follow **Mode B** below. When it's empty, use the section from the most recent `/note` or `/exercises` in this chat. If there is none, use the latest `exercise` Source in the Quiz Log, and say which section you picked. Ask only if none of these exists.

## Mode A: grade and credit

1. **Get the inputs.** You need the source (book, section, exercise, theorem, or variant number), the exact statement, and my solution (text, LaTeX, or an image path). If the statement is missing, ask for it and stop. If the book or section is unclear, ask once. Several exercises in one message are graded and recorded one at a time, in the order given. Read the vault notes for the concepts involved (within CLAUDE.md §2's limits) to see which definitions, conventions, and results I have available.
2. **Grade it** exactly as `/check` steps 2–6 do (`.claude/commands/check.md`). Read line by line, then report issues labeled Error, Gap, Imprecision, or Style, with level-2 hints for errors and gaps. Give a verdict (*Correct*, *Correct with gaps*, or *Incorrect*), plus an optional perspective. I write proof sketches, so grade the ideas, not the presentation. For a theorem from the text, grade my proof against the statement. The book's proof is a valid reference, but other routes count too. For a variant that asks for a different technique, the proof must actually use that technique: a solution that falls back on the book's route is graded as a reproduction of the theorem (still creditable, but say so).
3. **Choose nodes, levels, and results.** List every node (at most 15) whose concept the solution genuinely uses in a non-routine step (CLAUDE.md §6, *Downward credit*, counterfactual test), with exact note titles. Skip notation, routine algebra, and definitions merely mentioned. For a theorem I proved, or a variant of it, the theorem's own node is always included at L3.
   - **L2**: a computation or direct application (evaluate, solve, check hypotheses, apply the result).
   - **L3**: a short proof, a counterexample, or a decision that needs one. This is the cap for nodes from the section being studied.
   - **L4 / L5**: only for a prerequisite from an *earlier* section or another tree. L4 needs the node already at L3, and the solution must combine it with other results in a genuinely multi-step argument. L5 needs the node already at L4, and the solution must connect it across topics, generalize it, or use it in research. The script raises that node to L4/L5 and its ancestors to L3.

   Each node gets **pass** if every step that uses it is right, and **fail** otherwise. A Gap or Error in a step using the node counts as a fail, and so do 2+ `/stuck` hints on that step. Errors confined to steps about other concepts don't count against it (per-part credit). Before recording, check in one batch that each candidate note exists, which tree it lives in, and its current level in `Gamification/mastery.yaml`. When a concept has no note, don't create one: credit the nodes that exist and list the missing concepts in the report.
4. **Record.** First, look at the ancestors a pass would raise. Run `python3 Scripts/skill_trees.py tree-for` as needed, or do a dry read of the tree edges. Exclude an ancestor only if the edge is wrong (offer to fix it), if the note is a genuinely different concept (e.g. the 1-form [[Differential]] vs. $dy=f'(x)\,dx$), or if I've said I don't understand it yet (e.g. [[Differential Form]]). A more general form of the same concept is fine to raise. Then record all nodes in **one** call:
   `python3 Scripts/skill_trees.py exercise-record --node "<Node>" <K> pass|fail [--node ...] [--exclude "<Ancestor>" ...]`
   - **Pass:** raises the node and every ancestor (in every tree) to $K$, and marks each raised node *provisional*. The next `/quiz` on a provisional node is a placement check at its level, and a fail there drops one level.
   - **Fail:** changes nothing.
   - Levels are never lowered, and nodes already at $K$ or above are untouched.

   Skip credit entirely if I say I worked from a solution.

   **Deferred items.** If I say to skip an item or save it for later, or to take a lemma as given and prove it later, add it to `# Deferred` in `Learning/Quiz Log.md` with its full statement (format in that section's comment; `Credit: exercise` for a textbook item, variant, or generated problem, `Credit: quiz` for a lemma). `/quiz` and `/place` will ask it later. If I submit an item that is in `# Deferred`, grade and record it here as usual, then remove it from `# Deferred`.
5. **Log.** Prepend one `# History` entry per exercise to `Learning/Quiz Log.md`, directly under the format comment. Read only the top of the file to Edit it.
   `- **YYYY-MM-DD** | [[Node]], ... (<Tree>) | L<K> | exercise <verdict> | Q: <problem, one line> | Source: <book> §<section>, Ex./Thm <n> | Result: <script output, including the raised line>`
   For a variant or generated problem, the Source is `<book> §<section>, variant Ex. V<n> (of Thm <m>)` or `<book> §<section>, generated Ex. G<n>`, and the `Q:` field holds the full problem statement so the record stands on its own.
   For each Error or Gap that reflects a real misunderstanding, prepend a Stuck Log entry (source "exercise: <book § Ex. n>") and run `python3 Scripts/skill_trees.py archive-logs`. Exercise credit never lowers a level, so there is no recalibration. A genuine concept error goes through `/stuck` if I want it applied.
6. **Report.** Append a `## Exercise: <book> <§> Ex. <n>` section to `Learning/Session.md` with three parts: the referee report and verdict, the nodes with pass/fail, and what the script raised. Then offer (don't do without a yes) a re-do card for any Error. The chat reply is 1–3 sentences: the verdict, the headline raises, and any missing notes.

## Mode B: plan the minimal exercise set for a section

Don't grade or credit anything in this mode. Only the recommendation is produced.

1. **Find the PDF.** Get the Zotero key from the footnotes of notes that cite the book: `rg -o "\[<Book title>\]\(zotero://open-pdf/library/items/[A-Z0-9]+" Notes`. The PDF is in `~/Documents/PKM_System/Zotero/storage/<KEY>/`. Footnote `page=` values are PDF page numbers. Find the section's page range from its heading and the next section's heading. Extract the text with `pdftotext -layout -f <a> -l <b>` into the scratchpad, and read the whole section: the definitions, the theorems with their proofs, and the exercise set.
2. **Direct nodes.** These are the notes whose footnotes cite pages in the section (`rg -l "<KEY>?page=(a|...|b)\b" Notes`), plus any notes `/note` created from the section in this chat. Read their current levels and `provisional` flags from `Gamification/mastery.yaml`, and their ancestors from the tree edges (a short Python script over the `skilltree` blocks).
3. **Candidates**, in two priority tiers:
   - **Tier 1 (preferred, weighed equally):**
     - every exercise in the section's set;
     - **theorem variants** (step 3b) for the section's theorems, propositions, and lemmas.
   - **Tier 2 (fallback):** reproducing a section theorem's proof as the book gives it, a candidate at L3 for its node. Use one only when no tier-1 candidate reaches that node at its target: no good, relevant exercise and no good variant exists.
   - **What to drop:** anything already done or deferred. That means items graded in this chat, items with a Quiz Log `exercise` entry for this source, and items in the Quiz Log's `# Deferred` section (`rg -F "Source: <book> §<section>" Learning/` finds both).
   - **What each candidate would credit:** the direct nodes it would pass, at L2 (application or computation) or L3 (proof, counterexample, or a decision needing one), judged as Mode A step 3 would grade the expected solution. Skip exercises that need software (e.g. "write R code") unless they also contain a pen-and-paper part, and count only that part.
   - **No exercise set** (e.g. *Foundations of Computer Vision*): the tier-1 candidates are theorem variants (step 3b) plus a **generated set** (step 3a); reproducing the section's derivations and proofs stays tier 2.
3a. **Generated set** (only when the section has no exercises). Write the set in the spirit of a textbook set such as Hogg's. Optimize for efficiency, not completeness: aim for the **core ideas** of the section at L2/L3, not every node. Peripheral nodes (e.g. a definition like [[Random Variable]]) need no dedicated problem; ancestor raises, `/quiz`, and `/place` cover them later.
   - **Size:** 2–4 problems per section, fewer if theorem variants (step 3b) already cover the core. Each problem is one short paragraph and should take about 10–30 minutes.
   - **Level: L3 first.** Make every problem a *prove* problem (short proof, or a counterexample showing why a hypothesis is needed → L3), since an L3 pass also raises the node and its ancestors past L2. Use an *apply* problem (L2) only for a core idea that has no good L3 problem, e.g. a purely computational concept. Optionally add one *connection* problem to the core toolkit (CLAUDE.md §4), only when the link is genuine.
   - **Theory only** (CLAUDE.md §5): no coding, no benchmarks, and no exercises for architecture or empirical sections.
   - **Pitch at the book's level:** use only the section's material, its prerequisites, and the book's own hypotheses. Don't ask for a more general version that needs tools I haven't reached.
   - **Verify:** solve each problem yourself before listing it (well-posed, true, a solution of about the intended length). Don't show the solutions.
   - **Number them** `G1, G2, …`. When I submit one, Mode A records it with source `<book> §<section>, generated Ex. G<n>`, and logs the problem statement in the Quiz Log `Q:` field so the record stands on its own.
3b. **Theorem variants.** For each theorem, proposition, or lemma of the section, consider one or two variants of these two kinds:
   - **Extension or variant:** a statement the book doesn't prove that changes a hypothesis or the conclusion. Examples: drop a hypothesis and say what survives (with a counterexample for what doesn't), prove the converse or a corrected converse, strengthen the conclusion, prove a corollary that needs the theorem's idea rather than just its statement, or treat the case the book leaves out. A relabelling (e.g. the symmetric $X \leftrightarrow Y$ version) or a plug-in special case doesn't count.
   - **Different technique:** the same theorem, proved by a route the book doesn't take. Name the tool to use (e.g. "via the [[Law of Total Variance]]" or "via the joint mgf"), not the steps, so the problem is well-posed.
   Rules:
   - **Good only:** propose a variant only when it makes me think about *why* the theorem holds, has a clean statement, and isn't a padded version of an end-of-section exercise. No variant is better than a forced one.
   - **Pitch and verify** as in step 3a: book level, the section's material and its prerequisites, about 10–30 minutes. Solve it yourself first and don't show the solution.
   - **Credit:** the theorem's node at L3, plus the nodes the expected solution uses (judged as in Mode A step 3). A different-technique variant can also earn L4 for an earlier-section prerequisite already at L3 when the new route combines it with other results in a multi-step way; list that under optional extras if it isn't needed for the cover.
   - **Number them** `V1, V2, …`, each saying which theorem it varies.
4. **Targets.** A direct node's target is the highest level any candidate reaches for it, capped at L3. For a generated set, only the core nodes chosen in step 3a get targets; the other direct nodes are left to `/quiz` and `/place`, and the report lists them as deferred rather than as unreachable. A node already at its target (provisional or not) needs nothing.
5. **Minimal cover.** A pass at $K$ also raises every ancestor to $K$, so the cheapest cover takes the **deepest** node of each chain at its target level. Choose the smallest set of candidates that brings every direct node to its target, counting the ancestor raises. Solve it exactly when it's small (it usually is); otherwise use greedy max-coverage and say so. Build the cover from tier-1 candidates first. Add a tier-2 reproduction only for a node that no tier-1 candidate reaches at its target, even if that makes the set larger. Among equal-size sets, prefer:
   - sets with fewer tier-2 items,
   - then whichever tier-1 items cover more nodes or exercise the section's central theorem (textbook exercises and variants are weighed equally),
   - then shorter ones.
6. **Report** in a `## Exercise plan: <book> §<section>` section of `Learning/Session.md`:
   - **The set:** a table with one row per chosen item: the exercise, variant, or theorem number, a one-line description, the level, and the nodes it settles, both directly and through ancestors. The full statements of variants and generated problems go below the table. Mark any tier-2 reproduction and say why no tier-1 item covered its node.
   - **Unreachable:** direct nodes no candidate reaches, with their current level. Suggest `/place` at the end of the book, or `/quiz`.
   - **Optional extras:**
     - exercises that would also raise an earlier-section prerequisite to L4 (if it's already at L3) or to L5 (if it's already at L4), kept separate from the minimal set;
     - one or two interesting exercises the cover doesn't need, if any stand out.

   The chat reply is 1–2 sentences: how many items, and how many nodes they settle.

Input:
$ARGUMENTS
