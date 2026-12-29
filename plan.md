# To-Do App Plan

Language: Python 3.15
Interface: command-line menu (CLI)
Storage: tasks.txt (plain text, one task per line)

Features (build in this order):
1. Add task + list tasks in memory
2. Save/load tasks in tasks.txt
3. Mark task done + delete task

Constraints:
- Standard library only (no pip packages)
- No API keys or secrets
- Keep each feature under 60 lines
- Handle bad menu choices without crashing

## Future ideas (not in this version)
- Reminders with real clock (datetime + tkinter messagebox)
- Windows system notifications (package like plyer/winotify)
- Phone notification via Telegram bot or ntfy (needs API token — store safely)