# Erlang

> A concurrent language and runtime for distributed, fault-tolerant systems.

## Set up on macOS

Homebrew provides Erlang/OTP; use a version manager for projects requiring multiple OTP releases.

```bash
brew install erlang
```

## Verify the toolchain

```bash
erl -eval 'io:format("~s~n", [erlang:system_info(otp_release)]).' -s init stop
```

## First program

```erlang
io:format("Hello, world!~n").
```

## Project guidance

Use Rebar3 or the project-standard build tool and validate OTP compatibility. Keep versions and dependencies project-local where practical.

## Official documentation

- [Erlang documentation](https://www.erlang.org/doc/)
- [Language catalog](README.md)
