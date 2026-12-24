---
title: Run your own server
description: >-
  Run the Glitnir server on your own computer and connect it to Claude Code, Claude Desktop or another app.
---

# Run your own server

Most players don't need this page: see [Play with Claude](play.md). It is for running the server
on your own computer.

For now, the server's code lives in the repository of
[Doomring](https://github.com/tapestria/doomring), the 5e rules engine for Python. It runs from a
copy of that repository. Install [uv](https://docs.astral.sh/uv/) and Git first.

```bash
git clone https://github.com/tapestria/doomring
```

In the commands below, replace `/path/to/doomring` with the folder you cloned.

**Claude Code**

```bash
claude mcp add glitnir -- uv run --directory /path/to/doomring --package glitnir-mcp glitnir-mcp
```

**Claude Desktop**, and other apps that read the same settings file (Settings, Developer, Edit
Config)

```json
{
  "mcpServers": {
    "glitnir": {
      "command": "uv",
      "args": [
        "run",
        "--directory", "/path/to/doomring",
        "--package", "glitnir-mcp",
        "glitnir-mcp"
      ]
    }
  }
}
```

If the app can't find `uv`, give its full path as the command.

Started like this, your server has no accounts. Each campaign has a code instead. Keep it: it is the
only way back to the campaign, and anyone who has it can play. The two tools that list and delete
campaigns need accounts, so they are missing. Campaigns are saved in `~/.glitnir-mcp`.

The full guide, with search by meaning, HTTP, accounts and how to delete a campaign, is in the
[server's README](https://github.com/tapestria/doomring/blob/main/packages/glitnir-mcp/README.md).
