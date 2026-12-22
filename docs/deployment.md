# Deployment checklist — not yet verified

## Local demonstration

From the repository root with Python 3.11, run:

```powershell
python -m pip install -r requirements.txt
python -m unittest discover -s app/tests -v
python run.py
```

Visit `http://127.0.0.1:5000`. Stop with Ctrl+C. Do not expose the development server.

## Hosted demonstration

1. Choose a Python WSGI host with persistent writable storage. Install dependencies in its environment.
2. Set the repository root as working directory and expose the Flask object through `from app import app as application`. Verify database initialization under WSGI, not just via run.py.
3. Disable debug mode and restrict access before sharing. Use fictional records only.
4. Verify HTTPS, create a quiz, submit a response and confirm the report survives a restart. Record the URL and results only after verification.
5. Before real use, enforce authentication, role checks and form protection. Back up data before upgrades.
