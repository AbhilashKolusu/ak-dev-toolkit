# FastAPI (Python) — Recommended

> Setup notes, examples, and practical guidance for FastAPI (Python) — Recommended. Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Backend index](README.md)

**Best for**: High-performance async Python APIs, ML service backends, type-safe APIs.

```bash
pip install fastapi uvicorn[standard] pydantic sqlalchemy alembic

# Create project
mkdir my-api && cd my-api
```

**Full project structure**:
```
my-api/
├── app/
│   ├── main.py
│   ├── routers/
│   │   ├── users.py
│   │   └── items.py
│   ├── models/
│   │   └── user.py
│   ├── schemas/
│   │   └── user.py
│   ├── services/
│   │   └── user_service.py
│   ├── db/
│   │   └── database.py
│   └── dependencies.py
├── tests/
├── alembic/
├── .env
└── requirements.txt
```

**`app/main.py`**:
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import users, items

app = FastAPI(
    title="My API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(items.router, prefix="/items", tags=["items"])

@app.get("/health")
def health():
    return {"status": "ok"}
```

**Router with dependencies**:
```python
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.schemas.user import UserCreate, UserResponse

router = APIRouter()

@router.get("/", response_model=list[UserResponse])
async def get_users(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return db.query(User).offset(skip).limit(limit).all()

@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = User(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
```

**Run**:
```bash
uvicorn app.main:app --reload --port 8000
# Docs: http://localhost:8000/docs
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Client["Client or event"]
    Topic["FastAPI Python - Recommended"]
    Service["Application services"]
    Data["Database or queue"]
    Ops["Logs and metrics"]
    Client -->|"calls"| Topic
    Topic -->|"routes to"| Service
    Service -->|"reads or writes"| Data
    Service -->|"emits"| Ops
```
