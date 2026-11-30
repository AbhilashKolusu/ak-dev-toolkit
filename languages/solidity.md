# Solidity

> A contract language for Ethereum Virtual Machine-compatible blockchains.

## Set up on macOS

Use the official Solidity compiler or Foundry installation instructions. Do not deploy experimental contracts with real funds.

```bash
# Follow the official Solidity compiler or Foundry macOS installation guide.
```

## Verify the toolchain

```bash
solc --version
```

## First program

```solidity
pragma solidity ^0.8.0;

contract Hello {
    function greet() external pure returns (string memory) {
        return "Hello, world!";
    }
}
```

## Project guidance

Use local test chains, static analysis, and independent review before any production deployment. Keep versions and dependencies project-local where practical.

## Official documentation

- [Solidity documentation](https://docs.soliditylang.org/)
- [Language catalog](README.md)
