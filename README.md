# TITAN | Specialized AI Instruction Development

**Project status:** Active independent research and development. Initial research completed; expanded research and auditing underway. Commercial products and platform planned.

TITAN is an independent, self-funded AI research project developing a foundation for specialized prompts and instruction products. Instead of treating AI systems as interchangeable, the project investigates differences between providers, model generations, reasoning settings, application environments, supported tools and instruction mechanisms.

The original research phase produced preliminary working results, as reported by the project owner. The current phase addresses uneven research coverage across systems, expands the evidence base and prepares for systematic product development and validation. AI assists with research, auditing and development under human direction.

## Explore the project

| Component | Purpose |
| --- | --- |
| [TITAN-DOM](TITAN-DOM.md) | Model and environment research, configuration profiles and evidence gaps, including [Grok](TITAN-DOM.md#grok-47). |
| [TITAN-SYN](TITAN-SYN.md) | Public overview of the specialized instruction development process. |
| [TITAN-ARC](TITAN-ARC.md) | Evaluation protocol, recorded benchmark evidence, limitations and open comparisons. |
| [TITAN-WORKFLOW](TITAN-WORKFLOW.py) | Python utility for local evidence records, SHA-256 file hashes, reference checks and open questions. |
| [Workflow checks](docs/WORKFLOW-CHECKS.md) | Reproducible local software checks and their scope. |
| [Planned products](prompts/README.md) | Numbered product placeholders; no products or validation results are implied. |
| [Roadmap](ROADMAP.md) | Research, prompt testing and the proposed commercial platform. |

The research documents are curated materials, with a source research cutoff of **November 24, 2026**. Provider claims, publisher observations and reported replays are retained from the research. They have not all been independently reverified for this release. The documents distinguish evidence from untested conditions; they are not claims of universal prompt performance.

## Building with Grok

Grok is one of the systems covered by the research. TITAN's next steps include using Grok for research synthesis, coverage audits, authorized task evaluations, prompt development and software implementation. Planned Grok evaluations will compare instruction configurations on supported tasks, record the selected route and available settings, and use observable acceptance checks. Reproducible feedback on performance, instruction adherence, reliability, tool behavior and limitations could be shared with the Grok team when appropriate.

## Commercial direction

The intended products are specialized AI prompts and instruction packs for legitimate research, reasoning, task execution, productivity and authorized evaluation workflows. Products will be developed and tested for their intended models, settings and environments before release. A future website is planned to combine a private development and testing environment with a public storefront for individual purchases and potentially subscriptions.

The storefront, validated commercial catalog and subscription system are not yet built. Unpublished prompts, confidential research and detailed proprietary development methods remain private.

## Run the workflow utility

Requires Python 3.10+; no third-party packages are needed.

```sh
python TITAN-WORKFLOW.py --help
python -m unittest discover -s tests -v
```

See [Workflow checks](docs/WORKFLOW-CHECKS.md) for a local example and the limits of the checks. Use only evidence you are authorized to handle. Keep sensitive inputs and work records out of public repositories.
