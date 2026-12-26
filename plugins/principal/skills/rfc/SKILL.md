---
name: rfc
description: Use when a proposal needs agreement from several teams, when the user asks for an RFC or technical strategy, or when a debate keeps going round without a decision. Structures the proposal, the review and the decision, with a named decider and a date.
license: MIT
metadata:
  source: original
---

# RFC

An RFC buys agreement. Its cost is everyone's reading time, so keep it short and make the decision easy to find.

Use `design-doc` for one team's design and `adr` to record a decision already made.

## Before writing

1. Name the decider. One person. If nobody can be named, solve that first.
2. Talk to the two or three people most likely to object. Put their best argument in the document in words they would accept.
3. Write the one-sentence ask. If you cannot, you are not ready for an RFC.

## Write it

Use [the template](assets/template.md). Aim for three pages. Put supporting detail in appendices.

- **Open with the decision needed**, from whom, by when.
- **Show the cost of doing nothing**, with evidence.
- **Offer real options**, including doing nothing. One that nobody would choose is not an option.
- **Say who has to do work** they did not ask for. That is where resistance comes from. Meet them before they read it here.
- **Say how it can be undone** and at what point it cannot.
- **Say what would prove you wrong**, and when you will check.

## Run the review

- Set a closing date, normally one to two weeks. Silence after that is consent, and say so at the top.
- Sort comments: blocking, needs an answer, opinion. Answer the blocking ones in the document, not in the thread.
- When two people disagree for more than a few comments, talk. Write the result back.
- Do not count votes. The decider decides, and writes why.

## Close it

Update the status, write the decision and the reasons at the top, note who disagreed and why, and open the follow-up work with owners. Record lasting decisions with `adr`.

## Warning signs

- The proposal is already built
- The problem section describes the absence of your solution
- Every trade-off favors one option
- It has been open for a month
