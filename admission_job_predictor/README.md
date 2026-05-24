# Admission & Job Prediction System (AJPS)

AI-powered Django 5.1 app — admission prediction + job market forecasting.
**Verified: Python 3.13 · Windows · SQLite.**

---

## Setup (Python 3.13, Windows)

Open PowerShell inside the `admission_job_predictor` folder (where `manage.py` is).

### 1. Create & activate virtual environment

```powershell
python -m venv venv
venv\Scripts\activate
```

Your prompt must show `(venv)` before continuing.

### 2. Upgrade pip, then install all packages

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Verify Django installed:
```powershell
python -c "import django; print(django.__version__)"
# Expected output:  5.1.4
```

### 3. Run migrations

```powershell
python manage.py makemigrations accounts predictions jobs
python manage.py migrate
```

### 4. Create admin user

```powershell
python manage.py createsuperuser
```

### 5. Load sample data & train ML model

```powershell
python manage.py load_csv_data
python manage.py seed_data --records 300 --train
```

### 6. Start the server

```powershell
python manage.py runserver
```

Open **http://127.0.0.1:8000** — register an account and start predicting.

---

## Optional: Mistral AI

Edit `.env` and add your key (free at https://console.mistral.ai/):

```
MISTRAL_API_KEY=your_key_here
```

Without a key, the app works fully — it uses built-in fallback insights.

---

## Troubleshooting

| Error | Fix |
|---|---|
| `No module named 'django'` | venv not active **or** pip install not run inside venv. Activate venv first, then `pip install -r requirements.txt` |
| `No module named 'decouple'` | `pip install python-decouple` |
| `makemigrations` error about `apps` | Make sure you're in the folder containing `manage.py`, not the parent folder |
| `ImproperlyConfigured` | Check `.env` exists in same folder as `manage.py` |

---

## Pages

| URL | Page |
|---|---|
| `/accounts/register/` | Register |
| `/accounts/login/` | Login |
| `/dashboard/` | Dashboard (6 charts) |
| `/predictions/` | Admission predictor form |
| `/jobs/` | Job market forecaster |
| `/admin/` | Django admin |

---

## REST API (JWT)

```powershell
# Login
curl -X POST http://127.0.0.1:8000/api/v1/auth/login/ `
  -H "Content-Type: application/json" `
  -d '{"username":"you@email.com","password":"pass"}'

# Predict (use access token from login response)
curl -X POST http://127.0.0.1:8000/api/v1/predictions/predict/ `
  -H "Authorization: Bearer <token>" `
  -H "Content-Type: application/json" `
  -d '{"region":"Gujarat","course":"computer_science","gpa_score":78.5}'
```
