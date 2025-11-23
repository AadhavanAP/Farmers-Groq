# Copilot / Agent Instructions

This project is a small Flask-based farmer advisory app (crop price prediction, expense tracker, loan recommender) that mixes a web frontend, ML models, and small offline notebooks. Use these notes to get productive quickly.

High-level architecture
- **Web app:** `code_1/app_new.py` — Flask app exposing UI pages and JSON endpoints. Runs on port `5001` by default (`app.run(..., port=5001, debug=True)`).
- **Crop price models:** `code_1/crop_price.py` — loads several pickle models and a `preprocessor` and exposes `predict_price(commodity, month, year, rainfall)` used by the web routes.
- **Loan recommender:** `code_1/loan_recommender.py` — wrapper that looks for a trained model under `farmer_Loan_recommender-main/loan_model.pkl` and `label_encoders.pkl`. If not present, it falls back to rule-based recommendations defined in `_get_default_recommendations()`.
- **Expense tracker:** `code_1/exp_budget.py` (instantiated in `app_new.py`) — persists to `farmer_expenses.csv` and loads category hints from `farmer_categories.json` in the repo root.
- **Notebooks & artifacts:** `code_1/jupyter_files/` contains dataset CSVs and trained artifacts (`*.joblib`) from experimentation. These are not necessarily in the file names that runtime code expects.

Important runtime / dev commands
- Create & activate venv (macOS/Linux):
  - `python3 -m venv venv`
  - `source venv/bin/activate`
- Install dependencies: `pip install -r code_1/requirements.txt`
- Run local dev server: `python code_1/app_new.py` (serves at `http://0.0.0.0:5001/`).
- Notebook exploration for ML: open `farmer_Loan_recommender-main/loan_recomm.ipynb` and notebooks in `code_1/jupyter_files/`.

Secrets / environment
- `code_1/app_new.py` uses `python-dotenv`. Place keys in a `.env` (root or `code_1`), e.g.:
  - `GOOGLE_API_KEY=...` (used by `google.generativeai` in `app_new.py`)

Model / data file expectations (critical)
- `crop_price.py` expects local pickle files named `jmodel.pkl`, `wmodel.pkl`, `cmodel.pkl`, `smodel.pkl`, `bmodel.pkl`, and `preprocessor.pkl` in the same directory as the script. However, the repository has `code_1/jupyter_files/*.joblib` — these may need conversion or renaming/copying to match the expected names.
- `loan_recommender.py` expects `farmer_Loan_recommender-main/loan_model.pkl` and `label_encoders.pkl`. If absent, `LoanRecommender` returns rule-based defaults.
- Expense tracker files: `farmer_expenses.csv` and `farmer_categories.json` are used by `exp_budget.py` and are present at repo root (`code_1/`).

Key endpoints to test (examples)
- POST `/predict-price` — JSON payload example:
  ```json
  {"crop":"jowar","month":3,"year":2024,"rainfall":120}
  ```
  Returns `{predicted_index,min_price,max_price,avg_price}`.
- POST `/get-loan-recommendations` — JSON payload example:
  ```json
  {"crop_type":"Jowar","land_type":"Irrigated","location":"DistrictX","land_size":2.5,"income":40000}
  ```
  Returns `{"recommendations": [...]}`. If model files are missing, fallback recommendations are returned.

Project-specific patterns & gotchas
- Mixed artifact formats: notebooks produce `.joblib`/`.pkl` files; runtime code expects pickle files with specific filenames. Search `code_1/jupyter_files/` when a model load fails.
- Relative paths matter: many modules open files by simple name (e.g., `'jmodel.pkl'`) so ensure the working directory when running the server has those files available or update code to use absolute paths.
- `loan_recommender.py` prepends `farmer_Loan_recommender-main` to `sys.path`. Treat that folder as an external model artifact directory.
- Generative API usage: `app_new.py` calls `google.generativeai` and expects `GOOGLE_API_KEY`. Responses are returned as raw text and rendered with `markdown()` in the templates.

Quick start checklist for an agent
1. Inspect `code_1/app_new.py` and `code_1/crop_price.py` to identify missing model files. Look in `code_1/jupyter_files/` and `farmer_Loan_recommender-main/` for artifacts.
2. Ensure `.env` or env vars include `GOOGLE_API_KEY` when testing the financial-advice flows.
3. If crop models are `.joblib`, either convert or update `crop_price.py` to load `joblib.load()` from `code_1/jupyter_files/` and map names (`Jowar.joblib` -> `jmodel.pkl` equivalent).
4. Run `python code_1/app_new.py` and exercise these pages: `/`, `/financial-advice`, `/price-form`, `/expense-form`, `/loan-recommendations`.

If you need more detail about a component, ask which area to deep-dive (models, routes, or data ingestion). When updating runtime code, prefer small, explicit changes: fix missing file paths or add defensive checks and clear warnings when models are absent.
