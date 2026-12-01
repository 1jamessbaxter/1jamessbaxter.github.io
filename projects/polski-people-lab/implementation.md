# Polski People Lab: choosing what to practice

[Overview & walkthrough](README.md) · [All projects](../../README.md)

## A session has a few useful choices

| Choice | What the interface offers |
| --- | --- |
| Material | A selected vocabulary pack |
| Skill | Recognition, written production, listening, or full coverage |
| Length | A maximum word count or the whole available set |
| Ordering | Random mix or due/weaker words first |
| Spelling | Optional exact Polish marks |

The walkthrough shows these controls, flashcards, packs, and grammar/verb practice.

## One design problem: the same word appears in several places

A vocabulary item may appear in multiple packs, a flashcard, and a quiz. Separate copies would make corrections difficult to keep consistent.

The Words & packs interface describes a shared word library with packs referencing its entries. That is the product's visible content model: edit the word centrally and reuse it across practice contexts.

This is an interface-level description. The private backend, database schema, and scoring implementation have not been audited for this public case study.

## What to look for in the demo

1. The dashboard provides a starting point for study.
2. A card can move from prompt to answer.
3. Quiz setup separates the practice skill from the selected vocabulary.
4. Packs give the same study tools different material.

The interface also describes mastery checkpoints intended to avoid inflating progress through repeated attempts. The recording demonstrates the controls; it does not independently verify the scoring rules or learning outcomes.

[Watch the walkthrough](https://1jamessbaxter.github.io/assets/polski-people-lab-trailer.mp4) · [Evidence notes](../../docs/evidence.md)

Only selected interface media is public. There is no public app login, exported study history, or downloadable application source.
