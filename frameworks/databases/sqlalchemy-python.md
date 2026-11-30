# SQLAlchemy (Python)

> Setup notes, examples, and practical guidance for SQLAlchemy (Python). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Databases index](README.md)

```bash
pip install sqlalchemy asyncpg alembic
# OR with sync
pip install sqlalchemy psycopg2-binary
```

**Models**:
```python
from sqlalchemy import Column, String, Boolean, ForeignKey, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid

Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, nullable=False, index=True)
    name = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    posts = relationship("Post", back_populates="author")

class Post(Base):
    __tablename__ = "posts"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False)
    published = Column(Boolean, default=False)
    author_id = Column(String, ForeignKey("users.id"))

    author = relationship("User", back_populates="posts")
```

**Async with FastAPI**:
```python
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy import select

engine = create_async_engine(DATABASE_URL, echo=True)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

# Usage in FastAPI route
async def get_users(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).order_by(User.created_at.desc()))
    return result.scalars().all()
```

**Alembic migrations**:
```bash
alembic init alembic
alembic revision --autogenerate -m "create users table"
alembic upgrade head
alembic downgrade -1
```

---

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    App["Application"]
    Client["Driver or ORM"]
    Topic["SQLAlchemy Python"]
    Data["Persistent data"]
    Ops["Backup and monitoring"]
    App -->|"uses"| Client
    Client -->|"connects to"| Topic
    Topic -->|"stores"| Data
    Data -->|"requires"| Ops
```
