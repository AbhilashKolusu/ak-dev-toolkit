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
