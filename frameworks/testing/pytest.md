# pytest

> Setup notes, examples, and practical guidance for pytest. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Testing index](README.md)

```bash
pip install pytest pytest-asyncio httpx pytest-cov
```

**`tests/test_users.py`**:
```python
import pytest
from httpx import AsyncClient
from app.main import app

@pytest.fixture
async def client():
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client

@pytest.mark.asyncio
async def test_get_users(client):
    response = await client.get("/users")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

@pytest.mark.asyncio
async def test_create_user(client):
    response = await client.post("/users", json={"name": "Alice", "email": "a@b.com"})
    assert response.status_code == 201
    assert response.json()["name"] == "Alice"

@pytest.mark.asyncio
async def test_not_found(client):
    response = await client.get("/users/nonexistent")
    assert response.status_code == 404
```

**`pytest.ini`**:
```ini
[pytest]
asyncio_mode = auto
testpaths = tests
addopts = -v --cov=app --cov-report=term-missing
```

```bash
pytest                           # run all
pytest tests/test_users.py       # single file
pytest -k "test_create"          # by name pattern
pytest --cov --cov-report=html   # with HTML coverage
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Code["Application code"]
    Topic["pytest"]
    Runner["Test runner"]
    Report["Test results"]
    Ci["CI workflow"]
    Code -->|"is checked by"| Topic
    Topic -->|"configures"| Runner
    Runner -->|"produces"| Report
    Report -->|"gates"| Ci
```
