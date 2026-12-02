# FOODiE Staff Dashboard Diagnostic Update

## What changed

- The `/staff` dashboard now logs a staff-specific traceback if dashboard rendering or one of its database queries fails.
- The HTTP 500 handler now explicitly logs the original exception traceback together with the request method, path, endpoint, and authenticated user ID.
- No credentials, passwords, session tokens, or database contents are written to these new log messages.
- No database reset, account deletion, schema rewrite, or change to ordering rules was made.

## Important limitation

This update improves error visibility; it does **not** claim to fix the unknown production exception. The Render log excerpt previously supplied did not contain a staff dashboard request or its traceback. The precise underlying cause must be identified from the new traceback after this version is deployed.

## Deploy to Render through GitHub

1. Back up the current repository and production database using your normal Render persistent-disk backup procedure.
2. Extract this project and copy its contents into your existing local repository, replacing matching source files. Keep the repository's `.git` directory and your local `.env` file; do not upload either.
3. In VS Code terminal run:

   ```powershell
   git status
   git add -A
   git status
   git commit -m "Add staff dashboard exception diagnostics"
   git push origin main
   ```

4. Confirm Render deploys the new commit successfully. Do not clear the Render disk or replace the production database.
5. Log in using the affected staff account and open the staff workspace once.
6. In Render Logs, search for `Staff dashboard failed` or `Unhandled FOODíE server error`. Copy the complete traceback and share it for the actual code correction.

If your default branch is `master`, use `git push origin master` instead.

## Local validation

Run from the project root:

```powershell
python -m compileall -q .
python -m pytest -q
```

The bundled test suite passed 34 tests in the build environment. Flask is listed in `requirements.txt`; route-level Flask tests were not run in the build environment because Flask was not installed there.
