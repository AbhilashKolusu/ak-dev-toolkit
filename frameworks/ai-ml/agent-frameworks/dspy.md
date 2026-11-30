# DSPy

**Category:** Programming and optimizing language-model pipelines  
**Language:** Python  
**Reviewed:** November 2026

DSPy is not primarily a multi-agent orchestration framework. It provides a programming model for composing LM calls and optimizing prompts or modules against examples and metrics.

## Good fit

- Iterating on prompt-based pipelines with a measurable task metric.
- Replacing hand-tuned prompt strings with modular, testable components.
- Optimizing model behavior against curated examples.

## Design notes

- Optimization is only as good as the examples and metric; maintain held-out evaluation data.
- Track prompts, model IDs, data versions, and results so experiments are reproducible.
- Do not use prompt optimization as a substitute for authorization, validation, or safety controls.

## Start here

- [DSPy documentation](https://dspy.ai/)
- [DSPy source repository](https://github.com/stanfordnlp/dspy)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    User["User or event"]
    Topic["DSPy"]
    Model["Model and approved tools"]
    Review["Human review"]
    Trace["Evaluation and traces"]
    User -->|"starts"| Topic
    Topic -->|"coordinates"| Model
    Model -->|"returns for"| Review
    Review -->|"records"| Trace
```
