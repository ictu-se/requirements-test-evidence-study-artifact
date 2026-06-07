# Cross-Model Test Evidence Summary

The paired experiment was completed on 65 use cases with annotated test evidence, using two local code models and two prompt conditions per use case.

| Model | Parse OK without | Parse OK with | Delta behavior coverage | Delta test-path accuracy | Delta unsupported rate | Delta missing-flow rate | Delta composite |
|---|---:|---:|---:|---:|---:|---:|---:|
| qwen2.5-coder:1.5b | 64/65 | 63/65 | -0.0238 | +0.8617 | +0.0323 | +0.1000 | +0.1514 |
| qwen2.5-coder:3b | 62/65 | 61/65 | -0.0018 | +0.9169 | +0.0549 | -0.0138 | +0.1782 |

## Main Reading

Across both models, adding test evidence has a large and consistent effect on test-path grounding: the model starts naming the relevant tests. The composite score rises in most pairs, with positive deltas for 51/65 pairs in the 1.5B model and 57/65 pairs in the 3B model.

The behavioral effect is weaker. Behavior coverage decreases in the 1.5B run and is nearly unchanged in the 3B run. Unsupported behavior increases in both runs. Missing flow-step rate worsens in the 1.5B run but slightly improves in the 3B run. The result supports a cautious claim: test evidence improves evidence routing and trace grounding more reliably than it improves behavior recovery.

## Manuscript Implication

The results do not show that test files directly solve requirements recovery. A stronger interpretation is that test evidence changes the recovery mode: it increases traceable evidence use, but can also anchor the model to implementation-specific test behavior and introduce unsupported claims. Tests are useful evidence, but they require evidence-aware prompting, scoring, and validation rather than naive inclusion.
