# Ulanzi System Monitor operating notes

- Keep both agents dependency-light: Node uses built-ins; the Linux Python agent stays stdlib-only.
- Preserve the JSON contract: `host`, `platform`, `cpu`, `mem.pct`, `mem.usedGB`, `mem.totalGB`, `cores`, `temp`, `uptime`, `ts`.
- Remote agents bind to a Tailnet address in production; do not expose port 9888 on public or untrusted LAN interfaces.
- Temperature selection must prefer CPU/package sensors (`x86_pkg_temp`, `coretemp`, `k10temp`) over generic ACPI/board readings and return `null` when no valid sensor exists.
- Run both suites after agent/plugin changes: `node test/test-sysmon.mjs` and `python3 -m unittest -v test/test_agent.py`.
- Do not commit Ulanzi Studio profile/settings or runtime switch-state files. Host lists and selected-source state belong to the local Studio profile.
