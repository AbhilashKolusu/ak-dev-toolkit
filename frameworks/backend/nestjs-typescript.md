# NestJS (TypeScript)

> Setup notes, examples, and practical guidance for NestJS (TypeScript). Examples may be version-sensitive; verify current official documentation before use.

**Category:** [Backend index](README.md)

**Best for**: Enterprise Node.js, Angular-like architecture, decorators, DI.

```bash
npm i -g @nestjs/cli
nest new my-api
cd my-api && npm run start:dev
```

**Module structure**:
```typescript
// users/users.controller.ts
import { Controller, Get, Post, Body, Param, UseGuards } from '@nestjs/common'
import { ApiTags, ApiBearerAuth } from '@nestjs/swagger'
import { UsersService } from './users.service'
import { CreateUserDto } from './dto/create-user.dto'
import { JwtAuthGuard } from '../auth/jwt-auth.guard'

@ApiTags('users')
@ApiBearerAuth()
@UseGuards(JwtAuthGuard)
@Controller('users')
export class UsersController {
  constructor(private readonly usersService: UsersService) {}

  @Get()
  findAll() {
    return this.usersService.findAll()
  }

  @Post()
  create(@Body() createUserDto: CreateUserDto) {
    return this.usersService.create(createUserDto)
  }
}
```

```bash
# Generate a full resource (CRUD)
nest g resource users
```

---
