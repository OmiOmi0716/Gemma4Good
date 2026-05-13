# GitHub Release Steps

This project folder is GitHub-ready, but publishing requires the owner's GitHub account.

## Recommended Public Repo Name

```text
memoryguard-fsp-gemma4good
```

## Files to Publish

Publish the clean project files:

```text
README.md
requirements.txt
.gitignore
app/
data/
docs/
kaggle/
media/
outputs/
scripts/
src/
tests/
```

Do not publish private source PDFs, DOCX files, XLSX files, unredacted chats, personal financial details, or private research dumps unless intentionally redacted.

## Local Git Commands

Run these from:

```text
C:\Users\luna0\Downloads\反詐騙
```

```bash
git init
git add README.md requirements.txt .gitignore app data docs kaggle media outputs scripts src tests
git commit -m "Prepare MemoryGuard-FSP Gemma 4 Good submission"
git branch -M main
git remote add origin https://github.com/<your-account>/memoryguard-fsp-gemma4good.git
git push -u origin main
```

## Submission Links to Prepare

- Public GitHub repository URL
- Kaggle notebook URL
- Demo video URL
- Submission writeup URL or text

## Final Check Before Push

```bash
python -B app/cli_demo.py
python -B app/cli_demo.py --gemma-mode auto --case-id fake_bank_otp
python -B kaggle/kaggle_demo.py
python -B scripts/run_medium_benchmarks.py
python -B scripts/run_large_fraud_benchmark.py
python -B -m unittest tests/test_memoryguard.py
```
