## 🤱 Janani - Little One's Journey

An enterprise-grade, glassmorphic Streamlit web application designed for expecting mothers. It combines real-time gestational milestone tracking with dynamic, mood-based Vedic wisdom and practical guidance.

### 📁 Directory Architecture

```text
janani-app/
├── .github/                        # CI/CD pipelines
│   └── workflows/
│       └── deploy.yml              # Deployment & automated test workflow
├── .streamlit/                     # Streamlit environment configuration
│   └── config.toml                 # Dark theme colors, typography, & server settings
├── data/                           # Data storage layer
│   ├── milestones.json             # Fetal size, developmental milestones, and visuals
│   └── vedic_quotes.json           # Compact JSON schema for multi-emotion sacred wisdom
├── scripts/                        # Administrative and dataset scripts
│   └── seed_quotes.py              # Seeding engine for multi-emotion quote dataset
├── src/                            # Application source code
│   └── styles/
│       └── main.css                # External CSS stylesheet (glassmorphic styling)
├── app.py                          # Lean main controller & routing entry point
├── README.md                       # Project documentation & execution guide
└── requirements.txt                # Dependency locking file
```
### 🚀 Execution & Setup Guide

#### 1. Prerequisites
Ensure you have Python 3.9+ installed on your system.

#### 2. Clone Repository & Setup Virtual Environment

```bash
# Clone the repository
git clone https://github.com/your-username/janani-app.git
cd janani-app

# Create a virtual environment
python3 -m venv venv

# Activate the virtual environment
# macOS / Linux:
source venv/bin/activate
# Windows (PowerShell / CMD):
venv\Scripts\activate
```

### Module Responsibilities

- `app.py`  
  Lean application controller handling Streamlit session state, navigation tabs, due-date logic, and UI rendering.

- `src/styles/main.css`  
  Isolated CSS stylesheet decoupling aesthetics (glassmorphism, typography, glow animations) from Python logic.

- `scripts/seed_quotes.py`  
  Programmatic generator that populates `data/vedic_quotes.json` with multi-emotion, double-digit quote records using a compact JSON schema.

- `data/`  
  Static data layer housing structured JSON assets for fetal development and sacred wisdom (milestones, quotes).

---

### Install Dependencies

```bash
# from repository root
python3 -m venv venv
# Activate virtualenv:
# macOS / Linux
source venv/bin/activate
# Windows (PowerShell)
venv\Scripts\Activate.ps1

pip install --upgrade pip
pip install -r requirements.txt
```
---
### Seed the Double‑Digit Quote Dataset

Run the generator to create or refresh `data/vedic_quotes.json` with 60 quotes (10 per emotion). The script is designed to be idempotent and safe to run multiple times.

### Command

```bash
# from repository root (virtualenv activated)
python scripts/seed_quotes.py
```
---
#### Emotional categories & descriptions

- **😥 Overwhelmed**  
  Bhagavad Gita wisdom focusing on surrendering outcomes, duty without anxiety, and self-restoration.

- **😰 Anxious & Fearful**  
  Verses on fearlessness, the transient nature of anxiety, and cosmic protection.

- **😴 Exhausted & Tired**  
  Wisdom on honoring rest, temperance, and the sacred nature of biological pause.

- **🥰 Blessed & Grateful**  
  Verses highlighting divine joy, unity, and the abundance of life.

- **🌀 Restless & Impatient**  
  Guidance on patience in natural growth, stilling the mind, and trusting time.

- **✨ Hopeful & Inspired**  
  Vedic mantras celebrating dawn, intention, and auspicious new beginnings.

#### Example JSON entry (compact schema)

```json
{
  "text": "Wherever the mind dwells, there the person follows.",
  "author": "Atharva Veda",
  "emotion": "Hopeful"
}
```
---

### The way forward (roadmap)

#### Phase 1 — MVP (complete on `feature/phase1`)
- Due date / LMP inputs and robust parsing.
- Gestational age display (weeks + days) and progress bar to 40 weeks.
- Milestone and quote data loaded from JSON with caching.
- Reusable components and basic styling; unit tests for core logic.

#### Phase 2 — Trust & polish (near-term)
- Clinician-reviewed content and short citations for clinical claims.
- Localization (at least one additional language + date format options).
- Accessibility improvements (keyboard focus, ARIA labels, color contrast).
- Export/print-friendly summary (PDF or HTML) for clinic visits.

#### Phase 3 — Engagement & personalization (medium)
- Optional user profiles (opt-in), with secure local or cloud storage.
- Light trackers: fetal movement (kick counter), weight, mood entries.
- Scheduled reminders (calendar export / email opt-in) and weekly highlight cards.

#### Phase 4 — Integrations & scaling (higher effort)
- Clinic/EMR export (FHIR or clinician-friendly PDF).
- Analytics and A/B testing (privacy-first, opt-in).
- Moderated community features or clinic partnerships.

#### Phase 5 — Advanced features (long-term)
- AI-assisted contextual summaries and next-step recommendations (clinician-in-the-loop).
- Research / partnership programs (strictly opt-in, anonymized).

Notes on prioritization:
- Prioritize clinician-reviewed content and privacy controls early (Phase 2).
- Any feature involving PHI/cloud sync must be opt-in and reviewed for regulatory compliance (GDPR/HIPAA as applicable).

---

### Contributing

We welcome contributions. Please follow these steps:

1. Fork the repo and create a feature branch from `feature/phase1`:
   ```bash
   git fetch origin
   git checkout -b feat/<your-feature> origin/feature/phase1
