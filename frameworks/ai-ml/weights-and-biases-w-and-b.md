# Weights & Biases (W&B)

> Setup notes, examples, and practical guidance for Weights & Biases (W&B). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Ai Ml index](README.md)

```bash
pip install wandb
wandb login
```

```python
import wandb

wandb.init(project="my-ml-project", config={
    "learning_rate": 1e-3,
    "epochs": 10,
    "batch_size": 32
})

for epoch in range(10):
    train_loss = train_one_epoch()
    val_loss = validate()
    wandb.log({"train_loss": train_loss, "val_loss": val_loss, "epoch": epoch})

wandb.finish()
```

---
