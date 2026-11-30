# Supabase (PostgreSQL + Auth + Storage)

> Setup notes, examples, and practical guidance for Supabase (PostgreSQL + Auth + Storage). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Databases index](README.md)

```bash
npm install @supabase/supabase-js
```

```typescript
import { createClient } from '@supabase/supabase-js'

const supabase = createClient(
  process.env.NEXT_PUBLIC_SUPABASE_URL!,
  process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!
)

// Query
const { data, error } = await supabase
  .from('users')
  .select('*, posts(*)')
  .eq('role', 'admin')
  .order('created_at', { ascending: false })

// Realtime subscription
const subscription = supabase
  .channel('users')
  .on('postgres_changes', { event: '*', schema: 'public', table: 'users' }, payload => {
    console.log('Change received:', payload)
  })
  .subscribe()

// Auth
const { data: { user } } = await supabase.auth.signInWithPassword({
  email: 'user@example.com',
  password: 'password'
})
```
