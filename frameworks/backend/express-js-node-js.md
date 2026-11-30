# Express.js (Node.js)

> Setup notes, examples, and practical guidance for Express.js (Node.js). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Backend index](README.md)

**Best for**: Flexible, minimal Node.js APIs, middleware ecosystem.

```bash
npm init -y
npm install express cors helmet morgan dotenv
npm install -D typescript @types/express @types/node ts-node nodemon
```

**`src/index.ts`**:
```typescript
import express from 'express'
import cors from 'cors'
import helmet from 'helmet'
import morgan from 'morgan'
import { userRouter } from './routes/users'

const app = express()

app.use(helmet())
app.use(cors({ origin: process.env.FRONTEND_URL }))
app.use(morgan('dev'))
app.use(express.json())

app.use('/api/users', userRouter)

app.get('/health', (req, res) => {
  res.json({ status: 'ok' })
})

app.listen(process.env.PORT || 8000, () => {
  console.log('Server running on port 8000')
})
```

---
