🎓 Admission & Job Prediction System
AJPS— AI-powered career guidance for every Indian student

Predict your admission chances · Explore job markets by specialisation · Chat with an AI career advisor*

 What is AJPS?

AJPS is a free, full-stack career guidance platform** built specifically for India. It combines machine learning, generative AI, and real-time data to answer the two questions every Indian student asks:
"Which college can I realistically get into?"
"What jobs and salaries can I expect in my field?"

Most career guidance is either expensive (₹15k–₹75k for a counsellor) or generic (job portals with no admission guidance). AJPS gives you both — free, personalised, and India-specific.

---

 Features at a glance

| Feature | What it does |
|---|---|
| 🎯 Admission Predictor| Enter your score + field + state → ML model predicts your chance (High/Medium/Low) with animated probability gauge |
| 🏫 College Recommender | Reach / Match / Safe colleges from a database of 80+ real Indian institutions(IITs, NITs, IIMs, AIIMS, NLUs, NIDs, private colleges) |
| 💼 Job Market Forecaster | Pick any of 10 fields → drill into 40+ specialisations (e.g. Engineering → VLSI, Medicine → Radiology, Law → Corporate M&A) |
| 🏢 Company Reviews | 200+ Indian companies with Glassdoor-style ratings: Work-Life Balance, Growth, Culture, Pros, Cons, Interview Tips |
| 🤖 AI Career Chatbot | Mistral AI powered, multi-turn conversation — asks about salaries, companies, interview prep, career switching |
| 📰 Live News Fee | Real-time articles from Hacker News, Dev.to, Remotive jobs + curated Indian career news |
| 🧭 Explore Paths | 4-step guided career discovery for students who don't know their field yet |
| ☀️🌙 Dark / Light mode | Global theme toggle with localStorage persistence |

🗂️ Project Structure

```
admission_job_predictor/
│
├── config/
│   ├── settings.py          # Environment config, DB, cache, JWT
│   ├── urls.py              # Root URL routing
│   └── wsgi.py
│
├── apps/
│   ├── accounts/            # Custom User model (email login), JWT auth
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── backends.py      # EmailBackend — email-based login
│   │   └── urls.py / urls_api.py
│   │
│   ├── predictions/         # ML model + admission predictor
│   │   ├── models.py        # PredictionRecord (JSONField for colleges)
│   │   ├── services.py      # PredictionService, GradientBoosting pipeline
│   │   ├── indian_colleges.py  # 80+ colleges with score ranges
│   │   └── management/commands/train_model_realtime.py
│   │
│   ├── jobs/                # Job market forecaster
│   │   ├── models.py        # JobQuery (JSONField for companies/skills)
│   │   ├── services.py      # JobService with region salary multipliers
│   │   ├── subfields.py     # 40+ specialisation taxonomy
│   │   ├── subfield_market_data.py  # Roles, skills, salary per sub-field
│   │   ├── indian_companies.py      # 200+ company Glassdoor profiles
│   │   ├── indian_companies_extra.py # Law, Arts, Science, Education companies
│   │   └── realtime_data.py # Adzuna API + Remotive integration
│   │
│   ├── analytics/           # Dashboard, chatbot, news, explore paths
│   │   ├── views.py         # Dashboard + Chart.js data
│   │   ├── chatbot_views.py # Mistral AI chatbot (multi-turn)
│   │   ├── news_views.py    # NewsAPI + HackerNews + Dev.to + Remotive
│   │   └── selector_views.py # Explore Paths 4-step guide
│   │
│   └── core/                # Constants (REGIONS, COURSES), helpers
│
├── templates/
│   ├── base.html            # Sidebar layout, dark/light toggle, topbar
│   ├── accounts/            # login.html, register.html
│   ├── predictions/         # predict.html, result.html, _college_card.html
│   ├── jobs/                # jobs.html (sub-field selector), result.html
│   └── analytics/           # dashboard.html, chatbot.html, news.html, field_selector.html
│
├── static/
│   ├── css/custom.css
│   └── js/main.js
│
├── ml_model/
│   └── admission_model.pkl  # Trained GradientBoostingClassifier
│
├── sample_data/
│   ├── admission_data.csv
│   └── job_market_data.csv
│
├── requirements.txt
├── .env.example
└── manage.py
```

---

⚙️ Tech Stack

Backend
- Python 3.13, Django 5.1, Django REST Framework 3.15
- JWT auth via `djangorestframework-simplejwt`
- Email-based custom authentication backend

Machine Learning
- `scikit-learn` — GradientBoostingClassifier inside StandardScaler Pipeline
- Training data: NIRF 2024 real data + synthetic augmentation (sigmoid-based)
- 6 features: region, course, score, acceptance_rate, cutoff, competitive_index
- 5-fold cross-validation, joblib serialisation

AI & APIs
- Mistral AI (`mistral-small-latest`) — chatbot + career insights
- Adzuna Jobs API — live job listings (free 250 calls/day)
- NewsAPI.org — real-time Indian news (free 100 req/day)
- Remotive API — remote job listings (no key needed)
- Hacker News + Dev.to — tech/career news (no key needed)

Frontend
- Bootstrap 5.3, Chart.js, vanilla JavaScript
- localStorage dark/light mode
- Dynamic sub-field selector (JS-rendered cards)
- Animated SVG probability gauge

Data
- 80+ Indian colleges (IITs, NITs, IIMs, AIIMS, NLUs, NIDs, state govt, private)
- 200+ company profiles (Glassdoor-style ratings)
- 40+ sub-field market datasets with real 2024-25 salary data
- Region salary multipliers for 20 Indian states

---

🚀 Quick Start

### Prerequisites
- Python 3.11 or above
- pip
- Git

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/ajps.git
cd ajps/admission_job_predictor
```

### 2. Create virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

```bash
copy .env.example .env        # Windows
cp .env.example .env          # Linux/Mac
```

Open `.env` and fill in:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# AI — get free key at console.mistral.ai
MISTRAL_API_KEY=

# Job listings — get free key at developer.adzuna.com
ADZUNA_APP_ID=
ADZUNA_APP_KEY=

# News — get free key at newsapi.org/register
NEWSAPI_KEY=

# Optional news source — gnews.io
GNEWS_KEY=
```

> All API keys are optional. The app works fully without them using curated fallback data.

### 5. Run migrations and seed data

```bash
python manage.py makemigrations accounts predictions jobs
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_data --records 300 --train
```

### 6. Start the server

```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000** in your browser. 🎉

---

## 🧠 ML Model Details

The admission prediction model is a **Gradient Boosting Classifier** trained on:

| Data Source | Records | Notes |
|---|---|---|
| NIRF 2024 real statistics | ~220 samples | 11 field-region combinations |
| AdmissionData DB records | Varies | Seeded from CSV + admin input |
| Synthetic augmentation | 3,000+ | Sigmoid-distribution based |

**Training pipeline:**
```python
Pipeline([
    ('scaler', StandardScaler()),
    ('clf', GradientBoostingClassifier(
        n_estimators=200,
        max_depth=5,
        learning_rate=0.1,
    )),
])
```

**Retrain the model at any time:**
```bash
python manage.py train_model_realtime --model gradient_boost --samples 5000
```

---

## 🗺️ Pages & Routes

| Route | Page | Description |
|---|---|---|
| `/` | Dashboard | Analytics charts, quick actions |
| `/predictions/` | Admission Predictor | Score → college recommendations |
| `/predictions/<pk>/` | Prediction Result | Reach/Match/Safe colleges + AI insight |
| `/jobs/` | Job Forecast | Field + sub-field → job market data |
| `/jobs/<pk>/` | Job Result | Roles, skills, companies, salaries |
| `/chatbot/` | AI Chatbot | Mistral AI career advisor |
| `/news/` | Live News | Job market + education + startup news |
| `/explore/` | Explore Paths | 4-step guided career discovery |
| `/admin/` | Django Admin | Manage users, data, predictions |

**REST API endpoints:**

```
POST /api/v1/auth/register/
POST /api/v1/auth/login/
GET  /api/v1/predictions/
POST /api/v1/predictions/predict/
GET  /api/v1/jobs/
POST /api/v1/jobs/forecast/
GET  /api/v1/analytics/chart-data/
POST /chatbot/api/
GET  /news/api/
```

---

## 🏫 College Database Coverage

| Field | Institutions Covered |
|---|---|
| Engineering | IIT (12), NIT (10), BITS (3), IIIT (3), VIT, Manipal, COEP, VJTI, state colleges |
| Medicine | AIIMS (6 campuses), JIPMER, GMC Mumbai, MMC Delhi, KEM, CMC Vellore, 8+ private |
| Business | IIM (15 campuses), FMS Delhi, XLRI, MDI, SP Jain, NMIMS, MICA, ISB |
| Law | NLU (8), Jindal, Symbiosis, ILS Pune, GLC Mumbai, DU Law |
| Design | NID (2), IIT IDC (2), NIFT (16 campuses), Pearl Academy |
| Science | IISc, TIFR, IISER (5), NISER, CSIR labs, DU colleges |

---

## 🏢 Job Market Coverage

10 Broad Fields → 40+ Specialisations:

```
Engineering    → CSE · ECE · Mechanical · Civil · Electrical · Chemical · Aerospace · EV · Semiconductor/VLSI
Medicine       → Clinical · Surgery · Dentistry · Pharma · Nursing · HealthTech · Radiology · Psychiatry · Ayurveda
Computer Sci   → Full Stack · Backend · DevOps · Mobile · Cybersecurity · GenAI/LLM · Embedded · Game Dev
Data Science   → ML Engineer · Data Analyst · Data Engineer · LLM/NLP · MLOps · BI/Analytics · Computer Vision
Law            → Corporate/M&A · Litigation · IPR/Patent · Tax/GST · In-house · LegalTech · Arbitration · Compliance
Business       → Consulting · Investment Banking · Product Mgmt · Marketing · Finance/CA · Operations · E-commerce · HR
Design         → UX/Product · Graphic · Fashion · Interior · Motion/Animation · Industrial · Game Design · AI-Assisted
Arts           → Journalism · Content/Copywriting · OTT/Screenwriting · Social Media/PR · UX Writing · Publishing
Science        → Biotechnology · Pharma R&D · Space Science · Materials · Environmental · Industrial Chemistry
Education      → School Teaching · Coaching/EdTech · University · Curriculum Design · International School
```

200+ company profiles with:
- ⭐ Glassdoor overall rating
- 📊 Work-Life Balance / Growth / Culture scores (out of 5)
- ✅ Pros list
- ❌ Cons list
- 💡 Interview tip
- 💰 Salary range

---

## 🔑 Environment Variables Reference

```env
# Required
SECRET_KEY=             # Django secret key (generate with: python -c "import secrets; print(secrets.token_hex(32))")
DEBUG=True              # Set False in production

# AI (highly recommended — makes chatbot fully conversational)
MISTRAL_API_KEY=        # Free at console.mistral.ai

# Live job data (optional)
ADZUNA_APP_ID=          # Free at developer.adzuna.com (250 calls/day)
ADZUNA_APP_KEY=

# Live news (optional but recommended)
NEWSAPI_KEY=            # Free at newsapi.org/register (100 calls/day)
GNEWS_KEY=              # Free at gnews.io (100 calls/day)

# JWT settings (optional — these are defaults)
JWT_ACCESS_TOKEN_LIFETIME=60
JWT_REFRESH_TOKEN_LIFETIME=1440
```

---

## 🛠️ Management Commands

```bash
# Seed database with sample data AND train ML model
python manage.py seed_data --records 300 --train

# Train ML model only (after adding more data)
python manage.py train_model_realtime --model gradient_boost --samples 5000

# Load admission data from CSV
python manage.py load_csv_data

# Django admin
python manage.py createsuperuser
```

---

## 📊 API Usage Examples

Predict admission chances:
```bash
curl -X POST http://localhost:8000/api/v1/predictions/predict/ \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"region": "Karnataka", "course": "computer_science", "gpa_score": 96.5}'
```

Get job forecast:
```bash
curl -X POST http://localhost:8000/api/v1/jobs/forecast/ \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"region": "Maharashtra", "field": "data_science", "experience_level": "entry"}'
```

Chat with AI:
```bash
curl -X POST http://localhost:8000/chatbot/api/ \
  -H "Content-Type: application/json" \
  -d '{"message": "Should I join a startup or TCS as a fresher?", "history": []}'
```

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repo
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes
4. Run the server and test: `python manage.py runserver`
5. Commit: `git commit -m "Add: your feature description"`
6. Push: `git push origin feature/your-feature`
7. Open a Pull Request

Good first issues:
- Add more colleges to `indian_colleges.py`
- Add more companies to `indian_companies.py`
- Add sub-field data for a specialisation in `subfield_market_data.py`
- Improve chatbot fallback responses in `chatbot_views.py`
- Add a new RSS/API source to `news_views.py`

---

## 📄 License

MIT License — free to use, modify, and distribute. See [LICENSE](LICENSE) for details.

---

## 👩‍💻 Author

Built by Diya as a B.Tech Major Project (2025–26)  
Department of Computer Science & Engineering



Star ⭐ this repo if AJPS helped you!

*Made with ❤️ for every Indian student who deserves better career guidance*

