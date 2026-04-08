---
sidebar_position: 2
title: Didatas Ecosystem
---

# Didatas Ecosystem

**[Didatas](https://github.com/eosphoros-ai/Didatas)** is the official community repository of reusable components for Didata — including apps, AWEL operators, workflow templates, and agents.

## What's in Didatas?

| Component Type | Description | Example |
|---|---|---|
| **Apps** | Complete applications ready to install | Data analysis app, report generator |
| **Operators** | AWEL operators for use in workflows | Text splitter, HTTP request, LLM call |
| **Workflow Templates** | Pre-built AWEL workflow DAGs | RAG pipeline, multi-agent chat |
| **Agents** | Pre-configured agent definitions | SQL analyst, code reviewer |

## Installation

The `Didatas` CLI is included when you install Didata with the `Didatas` extra:

```bash
uv sync --all-packages --extra "Didatas" ...
```

## CLI commands

### Browse available packages

```bash
# List all remote packages
Didatas list-remote

# List installed packages
Didatas list
```

### Install a package

```bash
Didatas install <package-name>
```

### Update a package

```bash
Didatas update <package-name>
```

### Uninstall a package

```bash
Didatas uninstall <package-name>
```

## Using in the Web UI

Once installed, Didatas components are automatically available in the Web UI:

- **Apps** appear in the App Store
- **Operators** appear in the AWEL Flow editor's operator palette
- **Workflow templates** can be imported into the Flow editor
- **Agents** can be selected when creating multi-agent apps

## Repository structure

The Didatas repository is organized by component type:

```
Didatas/
├── apps/           # Complete applications
├── operators/      # AWEL operators
├── workflow/       # Workflow templates
└── agents/         # Agent definitions
```

## Creating your own Didatas package

You can contribute your own components to the ecosystem:

1. Follow the package structure in the [Didatas repository](https://github.com/eosphoros-ai/Didatas)
2. Include a `manifest.json` with metadata
3. Submit a pull request

:::info
For detailed development instructions, see the [Didatas Introduction](/docs/Didatas/introduction).
:::

## Next steps

| Topic | Link |
|---|---|
| Build AWEL workflows | [AWEL Flow](/docs/getting-started/tools/awel-flow) |
| MCP tools integration | [MCP Protocol](/docs/getting-started/tools/mcp) |
| Didatas development | [Didatas Introduction](/docs/Didatas/introduction) |
