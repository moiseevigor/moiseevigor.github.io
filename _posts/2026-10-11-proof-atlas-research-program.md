---
layout: distill
title: "Proof Atlas: Compiled Proof Graphs and Article Coverage"
subtitle: >
  Can a reader trace a mathematical argument from its prose to the exact proof checked by a computer?
date: 2026-10-11 18:30:00 +0200
categories: [mathematics]
tags: [lean, formal-verification, proof-visualization, graphs, logic, mathematical-reasoning]
series: proof-atlas
series_title: "Proof Atlas"
series_part: 1
permalink: /mathematics/2026/10/11/proof-atlas-research-program/
published: true
research_timeline_milestones:
  - anchor: complete-compiled-proof-inventories
    title: Complete compiled proof inventories
    scope: two finite Lean snapshots with their counts kept separate
  - anchor: a-worked-crossing-proof
    title: A worked crossing proof
    scope: a human-readable path from the argument to the compiled proof
  - anchor: what-the-article-correspondence-establishes
    title: Article correspondence
    scope: partial coverage, not a complete formalization
  - anchor: structure-does-not-yet-explain-the-proof
    title: What structural evidence cannot yet explain
    scope: interpretation and reader benefit remain unmeasured
last_modified_at: 2026-12-24
image: /public/img/posts/proof-atlas-1.svg
result: '739 + 1,359 declarations · 1,277,896 shared nodes'
comments: false
description: >
  Measured Lean expression structure, complete compiled declaration inventories, and an audited boundary between proof coverage and mathematical explanation.
---

<div class="l-body" markdown="1">

[Part 2](/mathematics/2026/12/24/proof-atlas-article-evidence/) follows two sensitivity bounds from an admissions table to the separate construction and minimality arguments in Lean.

**Goal.** Connect the steps of a mathematical article to the exact objects checked by Lean, a computer proof checker. A reader should be able to follow a claim in the article to a proof or see precisely what remains unchecked. To get there, we first need a representation that preserves the structure of the checked proofs and records which supporting results they use.

**Measured result · 12 October 2026.** Proof Atlas represents every named definition, theorem or other declaration belonging to each of two fixed Lean code collections. It includes the full checked proof expressions where available and links to the declarations they use. This is coverage of the extracted computer proofs, not a proof of everything in the article or an explanation of how to discover its argument.

[Read the article with synchronized proof views](/projects/proof-atlas/article/) · [Coverage and evidence](/projects/proof-atlas/coverage/) · [Research timeline](#research-timeline)

Lean treats a proposition as a type and checks whether a proof expression, called a *proof term*, has that type. In a context of assumptions $\Gamma$,

$$\Gamma \vdash p : T$$

means that the term $p$ has type $T$. An exact structural representation must retain the parts of each expression, the named results it refers to, and where each variable is introduced. A drawing's layout is an additional choice, not a mathematical invariant of the proof.

## Complete compiled proof inventories

The extracted inventory includes every owned declaration in two separately identified snapshots:

| Extracted corpus | Modules | Declarations | Theorems | Available bodies | Shared expression nodes | Expanded occurrences |
|:--|--:|--:|--:|--:|--:|--:|
| Published snapshot | 15 | **739** | **561** | 715 | **549,509** | **49,693,046** |
| Working snapshot | 26 | **1,359** | **1,083** | 1,335 | **1,277,896** | **670,018,056** |

Both inventories include complete types, available bodies, and eight reduction rules for recursors, Lean’s means of defining functions or proofs by cases or induction on a type. References to declarations within the project are exact. References to external libraries name the objects without bringing all of their proofs into the inventory. The published and working snapshots are different corpora; their counts must not be combined as independent samples.

**Structural sharing.** The working corpus's 670,018,056 expanded occurrences are represented by 1,277,896 shared nodes. Sharing retains binder names, annotations and typed metadata. It does not identify proofs up to mathematical equivalence. A bound variable's meaning follows its root-to-node path: a shared node may occur under several different enclosing binders.

A private check used Lean’s kernel, its core proof checker, to check every extracted type, available body and reduction rule and compare the inferred types. The public data packages let readers reproduce checks of graph structure, included objects, and file fingerprints. Original source projects and tactic scripts remain private, so these public audits are not an independent project-source kernel rebuild. The [coverage report](/projects/proof-atlas/coverage/) links the exact inventories and checks.

<span id="the-crossing-benchmark"></span>

## A worked crossing proof

The first measured object is `CrossingData.crossing`, a counting lemma in the $\mathrm{SE}(2)$ formalization. Its exported type and proof contain the counts below. An occurrence counts one appearance of an expression, even if its structure is reused; a child edge connects an expression to one of its immediate parts.

| Measured quantity | Value |
|:--|--:|
| Expression occurrences | **7,288** |
| Structural child edges | **7,286** |
| Bound-variable-to-binder links | **431** |
| Constant-use occurrences | **2,892** |
| Distinct directly referenced declarations | **42** |
| Maximum expression depth | **49** |

The type has 203 occurrences and the proof 7,085. The complete term payloads retain declaration names and occurrence paths. For example, [occurrence 1852](/projects/proof-atlas/app/#expr-1852) has 105 occurrences and decodes to `C.branch σ p = ψ + (2 : Real) * C.K * (↑n : Real)`. It is an equality proposition; selecting it does not itself supply a proof of that equality.

A declaration reference reveals its supporting argument only when that declaration’s body is included. Repeated syntax is not by itself mathematical redundancy or proof equivalence.

## What the article correspondence establishes

The [web article](/projects/proof-atlas/article/?view=lean) preserves the published mathematical manuscript. Its Lean comparison audits **all nine numbered statements**, using 49 declaration headers and 107 original statement lines:

| Article coverage | Audited result |
|:--|:--|
| Numbered statements | **Five partial, conditional counterparts; four unformalized** |
| Proof blocks | **Five of six link to complete supporting compiled proofs** |
| Floquet proof | **Unformalized in the published snapshot** |

Complete declaration coverage is not complete article formalization. The checked counting statements retain assumptions about finitely many tangencies, where curves touch without a transverse crossing (`hfin`, `hL/hR`). They do not establish all the article's claims about first-root continuity and extrema, quartic zero order, Floquet asymptotics, late folds or separatrix limits. The [statement-by-statement review](/research/proof-atlas/article-coverage-review.md) records the exact boundaries.

Article links are curated correspondences with source hashes, labels and expression paths. Several expressions can inherit the same enclosing passage; a small kernel node need not have an individual article sentence. The links record provenance. They do not certify equivalence between prose and Lean.

## Structure does not yet explain the proof

For the crossing lemma, `exists_branch` and `unique_branch` expose the mathematical mechanism:

$$
\underbrace{\text{continuity + endpoint coverage}}_{\text{existence}}
\quad + \quad
\underbrace{\text{monotonicity + endpoint identification}}_{\text{uniqueness}}
\quad\Longrightarrow\quad
\text{exactly one crossing}.
$$

Intermediate-value reasoning supplies existence. Strict branch monotonicity and identification of glued endpoints supply uniqueness. A degree-one winding argument alone would not prove injectivity. The compiled library contains both supporting proofs, but this concept map is still a human interpretation anchored to them.

**Not established:** that graph clusters isolate mathematical ideas, that repeated subtrees admit certified semantic compression, or that the diagrams improve reader comprehension. No reader-comparison result or automatic explanation result is reported.

The kernel and source language also remain distinct. The pinned Lean 4.33.1 reference covers all **12 `Expr`**, **6 `Level`** and **4 `Syntax`** constructors. Surface terms, tactics, commands, macros and elaborator structures are curated families, not an exhaustive inventory of Lean extensions. A final compiled term does not recover the original tactic script or source-to-term trace. The [language reference](/projects/proof-atlas/grammar/) and [methodology record](https://github.com/moiseevigor/moiseevigor.github.io/tree/master/research/proof-atlas) document that scope.

{% include research-program-timeline.html %}


## References and nearby work

- [Lean 4: Expressions](https://lean-lang.org/doc/api/Lean/Expr.html) and [Theorem Proving in Lean](https://lean-lang.org/theorem_proving_in_lean4/Propositions-and-Proofs/) — the underlying term language and proof typing.
- [Paperproof](https://github.com/Paper-Proof/paperproof) — visualizing Lean goals, contexts and proof development.
- [Independent ProofAtlas](https://proof-atlas.vercel.app/) — Lean-based proof hypergraphs and structural metrics; a separate project with a closely related name and research questions.
- [Lean Atlas](https://github.com/NyxFoundation/lean-atlas) — declaration dependency exploration.
- [Peter Selinger, *A Survey of Graphical Languages for Monoidal Categories*](https://arxiv.org/abs/0908.3347) — formal compositional diagram syntax.
- [Proof-net research](https://arxiv.org/abs/1802.03224) — removing sequential bureaucracy in particular logical systems, not all dependent type theory.
- [The interactive benchmark](/projects/proof-atlas/) — the current measured structural visualization and its public-data limitations.

</div>
