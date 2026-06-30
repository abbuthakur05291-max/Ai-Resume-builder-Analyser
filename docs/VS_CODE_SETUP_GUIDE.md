# VS Code Setup Guide

## Recommended Extensions

- Python by Microsoft
- Pylance
- MySQL by Jun Han, optional
- SQLTools, optional

## Open Project

1. Start VS Code.
2. Select `File > Open Folder`.
3. Choose the `ai resume builder and analyser` folder.

## Select Python Interpreter

1. Press `Ctrl + Shift + P`.
2. Search `Python: Select Interpreter`.
3. Choose `.venv\Scripts\python.exe`.

## Terminal Commands

Create virtual environment:

```powershell
python -m venv .venv
```

Activate virtual environment:

```powershell
.\.venv\Scripts\activate
```

Install packages:

```powershell
pip install -r requirements.txt
```

Run Flask:

```powershell
flask --app app run
```

## Debug Configuration

Create `.vscode/launch.json` if you want one-click debugging:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Flask App",
      "type": "python",
      "request": "launch",
      "module": "flask",
      "env": {
        "FLASK_APP": "app",
        "FLASK_DEBUG": "1"
      },
      "args": ["run"],
      "jinja": true
    }
  ]
}
```

## Suggested Demo Flow

1. Register as a normal user.
2. Create a resume with all sections.
3. Switch between three templates and show live preview.
4. Open analyzer report and explain section scoring.
5. Download PDF and open print view.
6. Login as admin and show dashboard statistics.
