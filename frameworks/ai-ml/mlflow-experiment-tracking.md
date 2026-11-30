# MLflow (Experiment Tracking)

> Setup notes, examples, and practical guidance for MLflow (Experiment Tracking). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Ai Ml index](README.md)

```bash
pip install mlflow

# Start UI
mlflow ui    # http://localhost:5000
```

```python
import mlflow
import mlflow.sklearn

with mlflow.start_run():
    mlflow.log_param("n_estimators", 100)
    mlflow.log_param("max_depth", 10)

    model.fit(X_train, y_train)
    accuracy = model.score(X_test, y_test)

    mlflow.log_metric("accuracy", accuracy)
    mlflow.sklearn.log_model(model, "model")
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["AI application"]
    Topic["MLflow Experiment Tracking"]
    Model["Model or data service"]
    Eval["Evaluation"]
    Ops["Tracing and operations"]
    App -->|"integrates"| Topic
    Topic -->|"uses"| Model
    Model -->|"is checked by"| Eval
    Eval -->|"feeds"| Ops
```
