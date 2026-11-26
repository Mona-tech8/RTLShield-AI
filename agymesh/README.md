# RTLShield AI — `agymesh` Five-Agent Team Setup

This folder holds the project-local `agymesh` configuration for **RTLShield AI** (Group `zai-mona`), powered by Dr. Yoram Segal's `agymesh` 1.11 installation at `C:\Users\ASUS\agy-multi-agent-mesh` without modifying any of the professor's original files.

## Files

- [team.json](./team.json) — Single source of truth for our five-agent team (`master` + `researcher`, `writer`, `detector`, `fixer`).
- [config/setup.json](./config/setup.json) — Project-local hub settings (dedicated localhost port `9878`, journal at `../qa_evidence/agymesh_logs/journal.jsonl`, merged results at `../qa_evidence/agymesh_logs/results`, and `command_prefix` binding all spawned agents to this project's config).
- [config/rate_limits.json](./config/rate_limits.json) — Hub per-sender rate-limiting rules (`version: "1.00"`).

> **Note on `AGY.md` files:** In `agymesh`, per-agent `AGY.md` files (`agymesh/master/AGY.md`, `agymesh/researcher/AGY.md`, `agymesh/writer/AGY.md`, `agymesh/detector/AGY.md`, `agymesh/fixer/AGY.md`) are automatically generated from `team.json` whenever you run `agymesh init` or `agymesh up`. Always edit `team.json`, never hand-edit generated `AGY.md` files.

## Commands (Run From Your Own PowerShell Window)

> **Important:** Per `agymesh` documentation, run `up` / `launch` from a normal PowerShell window (not from inside an `agy` tool shell, which closes child processes when a command exits).

### 1. Start the Hub + Generate `AGY.md` + Launch All 5 Agent Windows
```powershell
C:\Users\ASUS\agy-multi-agent-mesh\.venv\Scripts\agymesh.exe --config-dir C:\Users\ASUS\RTLShield-AI\agymesh\config up --with-master
```

### 2. Optional: Generate `AGY.md` Files Only (Without Starting Hub or Windows)
```powershell
C:\Users\ASUS\agy-multi-agent-mesh\.venv\Scripts\agymesh.exe --config-dir C:\Users\ASUS\RTLShield-AI\agymesh\config init
```

### 3. Check Mesh Status & Verify All 4 Workers Joined
```powershell
C:\Users\ASUS\agy-multi-agent-mesh\.venv\Scripts\agymesh.exe --config-dir C:\Users\ASUS\RTLShield-AI\agymesh\config status
```

### 4. First Health Check (Type Inside the `master` `agy` Window)
- `"check the mesh"` → runs `ping-all --name master` (verifies `researcher`, `writer`, `detector`, `fixer` all answer `PONG` with their live `agy` PIDs).
- `"run the full mesh-check"` → runs `mesh-check --name master` (verifies full peer-to-peer connectivity matrix).

### 5. Stop the Mesh
Close the five `agy` windows, then stop the hub:
```powershell
C:\Users\ASUS\agy-multi-agent-mesh\.venv\Scripts\agymesh.exe --config-dir C:\Users\ASUS\RTLShield-AI\agymesh\config down
```

## Safety & Project Access Notes

- **No auto-bypass permissions:** `--dangerously-skip-permissions` is intentionally omitted from `config/setup.json` (`agy_args: ["--effort", "low"]`), so each agent window prompts for approval on sensitive actions.
- **Accessing `RTLShield-AI` files & `.agents/skills/`:** Each agent starts in `agymesh/<agent>/`. Antigravity discovers `.agents/skills/` by walking upward from the working directory to the repository root containing `.git`. Make sure `git init` is run at `C:\Users\ASUS\RTLShield-AI` (so `.git` exists at the project root) and `.agents/skills/` is created before starting QA work. Note also that `agymesh`'s built-in `worker.md` template includes a generic "Do NOT explore the disk" guardrail; our `team.json` instructs workers to read only explicitly named `RTLShield-AI` target files (`../..`), and when needed you can also pass excerpts directly in `master`'s dispatch prompt or approve access interactively.

## Portability Note for Student B
If the second student clones `agy-multi-agent-mesh` or `RTLShield-AI` into a different folder path (e.g., `C:\Users\<OtherUser>\...`), update `"command_prefix"` in `agymesh/config/setup.json` (or pass `--config-dir`) to match their local path, then re-run `init` / `up`.
