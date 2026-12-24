# ProcXFind

ProcXFind is a local desktop dashboard for monitoring running processes and
system resource usage.

## Run

Requires Python 3.10 or newer.

```powershell
python -m pip install -r requirements.txt
python main.py
```

## Included

- Live process list with instant name, PID, and user filtering
- Dashboard cards for CPU, memory, process count, and system uptime
- Mounted-volume usage overview
- In-session activity feed and page navigation
- Browser dashboard with a Start menu, command palette, safe console, and CSV export
- Responsive navigation, live CPU chart, process details, sorting, filtering, and paging

Use **Website version** in the desktop app to open the browser dashboard at a
local `127.0.0.1` address. Its temporary server is loopback-only; it is not
available to other devices on the network. The browser dashboard includes
keyboard shortcuts (`Ctrl+K` for commands, `F5` to refresh), theme selection,
automatic refresh controls, a session activity feed, and a read-only console.

Process and resource information is read locally. The Startup page is an
informational placeholder and does not inspect or modify startup entries.

## Test

```powershell
python -m unittest discover -s tests -v
```