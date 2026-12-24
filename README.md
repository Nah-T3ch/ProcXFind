# ProcXFind
ProcXFind is an advanced Windows utility combining process management, real-time system monitoring, and high-speed file search in one modern desktop application. Built with Python and PySide6.
# ProcXFind

**Find everything. Understand everything.**

ProcXFind is an advanced Windows desktop utility that combines process management, system monitoring, and high-speed file search into one unified application.

Built with Python and PySide6, ProcXFind aims to provide a modern, lightweight, and powerful alternative to using multiple Windows utilities.

---

## Features

### Process Manager
- View running processes.
- Monitor CPU and RAM usage.
- Inspect process IDs and executable paths.
- View parent-child process relationships.
- Search and filter processes.
- Inspect individual process information.
- Safely manage processes.

### System Monitor
- Real-time CPU monitoring.
- RAM usage monitoring.
- Disk activity monitoring.
- Network throughput.
- System uptime.
- Resource usage history.

### FindR Search Engine
- Fast file and folder search.
- Persistent file indexing.
- Search by filename and extension.
- Filter by file size and modification date.
- Search specific directories.
- Sort and filter search results.
- Open file locations.
- Copy file paths.

### Storage Analyzer
- Drive usage overview.
- Free and used storage.
- Largest files.
- Folder size analysis.
- File extension statistics.

### Additional Features
- Startup application manager.
- Process inspector.
- Activity history.
- Configurable settings.
- Dark professional interface.

---

## Requirements

- Windows 10 or Windows 11 (64-bit).
- Internet connection for initial dependency installation.
- No manually installed Python required when using the launcher.

## Installation & Launch

### Recommended: Automatic Launcher

1. Download or clone this repository.
2. Open the extracted `ProcXFind` folder.
3. Double-click:

   `START.bat`

4. Wait for the initial setup to finish.
5. ProcXFind will launch automatically.

The launcher is designed to:
- Detect an existing Python installation.
- Bootstrap a compatible Python runtime if necessary.
- Create a dedicated virtual environment.
- Install required dependencies.
- Start ProcXFind.
- Reuse the installed environment on subsequent launches.

**Important:** The first launch requires internet access to obtain the runtime and dependencies if they are not already available.

### Manual Installation (Developers)

If Python 3.12+ is already installed:

```bash
git clone https://github.com/YOUR_USERNAME/ProcXFind.git
cd ProcXFind

python -m venv .venv

.venv\Scripts\activate

pip install -r requirements.txt

python main.py
```

---

## Project Structure

```text
ProcXFind/
│
├── START.bat
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── core/
├── process/
├── system/
├── search/
├── filetools/
├── ui/
├── workers/
├── assets/
└── tests/
```

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main application |
| PySide6 | Desktop interface |
| psutil | Process and system monitoring |
| SQLite | Persistent indexing and storage |
| watchdog | Filesystem monitoring |
| Windows API | Windows-specific functionality |
| pytest | Automated testing |

---

## Performance

ProcXFind is designed with performance in mind.

- Background indexing.
- Asynchronous search operations.
- Non-blocking GUI.
- Efficient database queries.
- Configurable monitoring intervals.
- Incremental filesystem updates.

---

## Safety

ProcXFind respects Windows security boundaries.

- No automatic termination of critical processes.
- Confirmation before destructive actions.
- No automatic deletion of user files.
- No silent privilege escalation.
- Filesystem access respects user permissions.

---

## Screenshots

Screenshots and demonstrations will be added as the interface develops.

---

## Development

Contributions, bug reports, and feature suggestions are welcome.

Before submitting changes:
1. Test the affected functionality.
2. Follow the existing project architecture.
3. Keep modules organized.
4. Document significant changes.

---

## License

This project is distributed under the MIT License.

See [LICENSE](LICENSE) for details.

---

**ProcXFind — Find everything. Understand everything.**
