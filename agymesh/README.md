# RTLShield AI — `agymesh` Five-Agent Team Setup

This folder holds the project-local `agymesh` configuration for **RTLShield AI** (Group `zai-mona`), designed for use with Dr. Yoram Segal's `agymesh` multi-agent mesh without modifying any of the professor's original repository files.

---

## 1. Directory Structure & Files

- [team.json](./team.json) — Single source of truth for the five-agent team (`master` orchestrator + `researcher`, `writer`, `detector`, `fixer` workers).
- [config/setup.json](./config/setup.json) — Hub configuration: dedicated localhost port `9878`, journal at `../qa_evidence/agymesh_logs/journal.jsonl`, results at `../qa_evidence/agymesh_logs/results`, and portable command prefix.
- [config/rate_limits.json](./config/rate_limits.json) — Hub per-sender rate-limiting rules.
- Per-agent subfolders (`master/`, `researcher/`, `writer/`, `detector/`, `fixer/`) containing agent instructions (`AGY.md`) and response deliverables (`answer.md`).

---

## 2. Locating & Invoking `agymesh` on Windows

`agymesh` is typically installed inside a dedicated Python virtual environment rather than added to the global Windows system `PATH`.

To run `agymesh` commands, either:
1. **Specify the path to your virtual environment's executable:**
   ```powershell
   & "<path-to-agymesh-repo>\.venv\Scripts\agymesh.exe" --config-dir agymesh\config <command>
   ```
2. **Or temporarily activate the virtual environment in your PowerShell session:**
   ```powershell
   & "<path-to-agymesh-repo>\.venv\Scripts\Activate.ps1"
   agymesh --config-dir agymesh\config <command>
   ```
3. **Or add the script folder to your session `$env:PATH`:**
   ```powershell
   $env:PATH = "<path-to-agymesh-repo>\.venv\Scripts;" + $env:PATH
   agymesh --config-dir agymesh\config <command>
   ```

*(Replace `<path-to-agymesh-repo>` with the local directory where `agy-multi-agent-mesh` was cloned on your system).*

---

## 3. Verified Management Commands

Run these commands from the `RTLShield-AI/` root or `agymesh/` folder using your chosen invocation method from Section 2:

### Check Mesh Status & Active Worker Sessions
```powershell
& "<path-to-agymesh-repo>\.venv\Scripts\agymesh.exe" --config-dir agymesh\config status
```
*Expected output: Hub running on port 9878 with `detector`, `fixer`, `researcher`, and `writer` in `listening` state.*

### Health Ping (Executed by `master`)
```powershell
& "<path-to-agymesh-repo>\.venv\Scripts\agymesh.exe" --config-dir agymesh\config ping-all --name master
```

### Start the Hub & Launch All Agent Windows
> **Note:** Run `up` from an external PowerShell terminal window, not from inside an automated IDE agent shell:
```powershell
& "<path-to-agymesh-repo>\.venv\Scripts\agymesh.exe" --config-dir agymesh\config up --with-master
```

### Stop the Mesh Hub
```powershell
& "<path-to-agymesh-repo>\.venv\Scripts\agymesh.exe" --config-dir agymesh\config down
```

---

## 4. Safety & Permissions Architecture

- **No Auto-Bypass Permissions:** The `--dangerously-skip-permissions` flag is strictly omitted from [config/setup.json](./config/setup.json) (`agy_args: ["--effort", "low"]`), ensuring that tool approvals and sandbox boundaries remain enforced.
- **Scaffolded Scoping:** Workers are restricted by their role charters to access only explicit project target directories (`book/`, `prototype/`, `qa_evidence/`), preventing unbounded disk exploration.
