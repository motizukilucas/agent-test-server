# agent-test-server

A sandbox repo for testing AI agent development, where an agent writes the code and guard rails decide what can be merged.

The app is a minimal Python web server. The point of the repo is the workflow around it.

## How the agent works

1. A human puts a Trello card in **Approved**.
2. A scheduled Claude Code agent picks it up, moves it to **In Progress**, and works on a branch from `main`.
3. The agent opens a PR and moves the card to **Review**.
4. A human reviews and merges.

The agent's rules (branch naming, commit format, what it may and may not do) are in [AGENTS.md](AGENTS.md).

## Guard rails

Nothing reaches `main` without passing these checks:

| Guard rail | What it does | Blocks merge |
|---|---|---|
| Branch protection | `main` only accepts PRs, no direct or force pushes | Yes |
| Automated tests (`CI`) | Lint with ruff, run unit tests | Yes |
| Dependency review | Fails PRs that add dependencies with high or critical CVEs | Yes |
| CodeQL code scanning | Finds security issues in the code; high or critical findings block | Yes |
| Dependabot | Alerts and opens update PRs for vulnerable dependencies | No |
| Copilot code review | Reviews PRs and leaves comments | No |

## Run it

```sh
python3 server.py            # http://127.0.0.1:8000
python3 server.py --port 9000
```

Endpoints: `/` returns a greeting, `/health` returns `{"status": "ok"}`.

## Test it

```sh
python3 -m unittest discover -s tests -t .
python3 -m ruff check . && python3 -m ruff format --check .
```
