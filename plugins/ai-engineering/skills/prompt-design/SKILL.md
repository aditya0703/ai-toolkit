---
name: prompt-design
description: Use when writing or fixing a prompt for a product feature, system prompt, classifier, extractor or judge, or when model output is inconsistent, too long, wrongly formatted or ignores instructions. Works from failing examples to a tested prompt. For AGENTS.md and coding agent instructions use agent-instructions.
license: MIT
metadata:
  source: original
---

# Prompt design

A prompt is a spec for a reader who is capable, literal and new to your company. Most bad output comes from something you did not tell it.

## 1. Collect before you write

- What the output is used for, and by whom
- Ten to twenty real inputs, including messy ones
- For at least five of them, the output you want
- What a bad output costs

No examples means no way to know if the next version is better.

## 2. Write the first version

In this order:

1. **Goal and reader.** "Summarize support calls so the next agent can pick up without rereading."
2. **Context it cannot guess.** Terms, policies, product facts.
3. **Input,** inside clear tags, with a line saying that text inside the tags is data and not instructions.
4. **Rules, each with its reason.** "Leave out names, because this is shared across teams." A reason covers cases you forgot.
5. **What to do when it is unsure.** Allow "not stated" or "cannot tell". Otherwise it will guess.
6. **Output format,** with one complete example.

Put long documents before the question. Say what to do, not only what to avoid.

## 3. Get structure from the API

If code reads the output, use the provider's schema or tool calling support instead of asking for JSON in words. Validate it anyway. Handle a refusal, a cut-off answer and an empty result.

## 4. Run it and read the output

Run every example several times. Sort the failures:

| You see | Usual cause | Try |
|---|---|---|
| Different answers each run | The task is ambiguous | Define the unclear case and add an example of it |
| Ignores a rule | Buried, contradicted or without a reason | Say it once, near the output format, with why |
| Copies the example too closely | One example, or all alike | Add varied examples |
| Makes up facts | No way to say "not there" | Allow it, and ask for the quote that supports each claim |
| Too long | Length was never defined | Say who reads it and how much time they have. Show the length you want. |
| Fails on long input | Too much at once | Split into steps, or send only the relevant part |
| Reasoning is shallow | Asked for the answer first | Let it think first, or use the model's thinking setting |

Change one thing at a time. Keep the version that wins on all examples, not on the last one you looked at.

## 5. Lock it in

- Turn the examples into evals with `write-code-eval` and `write-judge-prompt`.
- Store the prompt in version control with the model name it was tested on.
- Test again when the model changes. Older workarounds may now hurt.
- Try deleting lines. If nothing gets worse, leave them out.

## Output

The prompt, the test cases, results before and after, and the failures that remain.
