# Judge prompts

Each judge checks one thing and answers Pass or Fail, with the critique first. They follow the method in the `write-judge-prompt` skill by Hamel Husain and Shreya Shankar.

| Judge | Checks |
|---|---|
| [spec-match](spec-match.md) | The change meets every criterion and adds nothing else |
| [groundedness](groundedness.md) | Every claim is supported by the sources |
| [correctness](correctness.md) | Same meaning as an expert's reference answer |
| [concision](concision.md) | Result first, no filler, no hidden failures |
| [customer-tone](customer-tone.md) | Safe to send to a customer |
| [handoff-quality](handoff-quality.md) | The next person could start without asking |

**These have not been validated.** The examples were written by the author of the prompts, not taken from human-labeled traffic. Before you trust a score, label at least 50 of your own outputs and measure agreement with the `validate-evaluator` skill. Replace the examples with cases from your product.

Try code first. If a rule can be checked with a regex, a schema or a test, use `write-code-eval` instead.
