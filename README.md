**Email & SMS Spam Classifier — Amazon ML School Submission**

This repository contains a simple NLP pipeline and web app to classify messages as Spam or Not Spam. It's prepared as a submission/example for Amazon ML School.

**Contents & quick links**

- **App:** [app.py](app.py) — Streamlit web interface for live predictions
- **Notebook:** [sms-spam-detection.ipynb](sms-spam-detection.ipynb) — EDA, preprocessing, and model training
- **Data:** `spam.csv` — dataset used for experiments
- **Dependencies:** [requirements.txt](requirements.txt)

## Quick start (run locally)

1. Clone the repo (if you haven't already):

```bash
git clone <your-clone-or-forked-repo-url>
cd sms-spam-classifier
```

2. Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
.
# On PowerShell
.venv\Scripts\Activate.ps1
# On cmd
.venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Streamlit app:

```bash
streamlit run app.py
```

Open the URL shown by Streamlit in your browser to try predictions.

You can also open and run the notebook `sms-spam-detection.ipynb` to reproduce preprocessing and model training steps.

## Dataset

The `spam.csv` file included in the repository is the data used for training and evaluation. Check the notebook for preprocessing details and how the model and vectorizer were saved.

## Push this repo to your GitHub (for submission)

If you cloned this repository and want to push your copy to a new GitHub repository for Amazon ML School, follow these steps:

1. Create a new empty repository on GitHub (do not initialize with README).

2. In your local repo, set the remote and push:

```bash
# If you have no remote yet:
git remote add origin https://github.com/<your-username>/<your-repo>.git
git branch -M main
git add .
git commit -m "Prepare project for Amazon ML School submission: update README and metadata"
git push -u origin main

# If a remote named 'origin' already exists and you need to replace it:
git remote set-url origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

Include a clear commit message and optionally create a branch like `amazon-ml-school` for the submission.

## Notes for reviewers / graders

- Mention which files you changed and any customizations (for example, if you updated the model or retrained it).
- If the project is large, include a short `SUMMARY.md` describing where to find results.

## Author & Attribution

Prepared for Amazon ML School. Original project scaffold adapted from the original repository.

---
If you want, I can commit these changes and push them to a repo URL you provide, or walk you through creating the GitHub repo and pushing interactively.
