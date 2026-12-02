# FOODíE v10.6 – Update through VS Code and GitHub

1. Download and extract the v10.6 update ZIP.
2. Open your existing `FOODiE_Responsive_Web_Application` folder in VS Code.
3. Copy the extracted project files into that existing folder and choose **Replace** when asked.
4. Do **not** replace or delete your existing `database/canteen.db`, `.git` folder, or your local `.env` file. The update archive intentionally omits the SQLite database so your existing records are preserved.
5. In the VS Code terminal, activate your existing virtual environment if you use one, then run:

   ```powershell
   pip install -r requirements.txt
   python app.py
   ```

6. Open `http://127.0.0.1:5000` and test customer, staff, and admin flows before pushing.
7. In VS Code, open **Source Control**. Review the changed files. Do not stage `database/canteen.db` if it appears as modified; keep your local database out of the update commit.
8. Stage the source changes, enter a commit message such as `Implement flexible ordering and queue management`, and click **Commit**.
9. Click **Sync Changes** or use the terminal:

   ```powershell
   git add app.py model.py multi_stall.py frontend tests V10_6_ORDERING_AND_QUEUE_UPDATE.md V10_6_VS_CODE_GITHUB_UPDATE.md
   git commit -m "Implement flexible ordering and queue management"
   git push origin main
   ```

10. In Render, open `foodie-school-demo` → **Events** and wait for the deployment to show **Live**. Then refresh the website with Ctrl+F5.

The project retains SQLite and local uploads as requested. Render's local filesystem may be ephemeral on the free service; do not treat its SQLite data as durable production storage without a persistent disk and backups.
