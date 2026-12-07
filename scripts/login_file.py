"""Writes this persona's test login to briefs/login.local.md, from the MAXIMUS_TEST_ACCOUNTS secret.

The secret holds one account per line: "<letter> <email> <password>". The file is created on the
runner only, never committed, and the values are masked in the job log.
"""
import json, os, pathlib

persona = os.environ["PERSONA"]
lines = [l.split(None, 2) for l in os.environ.get("TEST_ACCOUNTS", "").splitlines() if l.strip()]
accounts = {a[0].upper(): a[1:] for a in lines if len(a) == 3}
login = next(p for p in json.load(open("personas.json", encoding="utf-8")) if p["id"] == persona).get("login", "")
out = pathlib.Path("briefs/login.local.md")
letter = login.split()[-1].upper() if login.startswith("account") else None
if letter and letter in accounts:
    email, password = accounts[letter]
    print(f"::add-mask::{email}"); print(f"::add-mask::{password}")
    out.write_text(f"# Your test login (account {letter})\n\nE-mail: {email}\nPassword: {password}\n", encoding="utf-8")
    print(f"Test login written for {persona} (account {letter})")
else:
    out.write_text("# No test login\n\nThis persona has no test account: use guest mode, or try sign-up as the brief says.\n", encoding="utf-8")
    print(f"No test login for {persona}")
