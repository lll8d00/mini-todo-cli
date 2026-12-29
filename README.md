# To-Do CLI

A command-line To-Do app built in Python on Day 10 of my personal 15-day challenge — built together with an AI coding partner (vibe coding), feature by feature, with Git commits between each step.

## Features
- Dynamic menu: shows extra options only when tasks exist
- Add several tasks in one go (empty line finishes)
- List tasks; completed tasks show with a strikethrough (rich)
- Edit a task in a pre-filled popup dialog (tkinter)
- Mark task done, delete task
- Tasks persist between runs in `tasks.txt`
- Bad input never crashes the app
- 9 commits, one per feature

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

Happy Coding!