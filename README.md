# Janani — Its for Mom-to-be

A lightweight pregnancy companion (Python / Streamlit) that helps expectant parents calculate due dates, track gestational age and view curated week-by-week milestones and culturally relevant quotes.

This README documents the project structure as of feature/phase1, how to run the app and tests locally, and the planned roadmap (phase descriptions and next steps).

---

## What this repository contains (top-level)

The project runtime lives in the `janani-app/` directory. Key files and folders:

```
janani-app/
├── .github/                        # CI/CD pipelines
│   └── workflows/
│       └── deploy.yml              # Automated testing and Streamlit deployment
├── .streamlit/                     # Streamlit environment configuration
│   └── config.toml                 # Theme settings, fonts, and server configs
├── data/                           # Static data used by the app
│   ├── milestones.json             # Week-by-week milestone data
│   └── vedic_quotes.json           # Curated vedic/inspirational quotes
├── src/                            # Core application source code
│   ├── __init__.py
│   ├── components/                 # Modular, reusable UI elements
│   │   ├── __init__.py
│   │   ├── card.py                 # Canvas card rendering logic
│   │   └── navigation.py           # Header and tab navigation components
│   ├── utils/                      # Pure Python helper functions
│   │   ├── __init__.py
│   │   ├── data_loader.py          # JSON caching and fetching logic
│   │   └── date_calc.py            # Due date and gestational week calculations
│   └── styles/                     # UI styling files
│       └── main.css                # Injectable custom CSS
├── tests/                          # Automated test suites
│   ├── __init__.py
│   ├── test_data_loader.py         # JSON schema & load verification tests
│   └── test_date_calc.py           # Unit tests for pregnancy week calculations
├── .gitignore                      # Git exclusion rules
├── README.md                       # Project documentation & setup guide (this file)
├── app.py                          # Lean main entry point for Streamlit
└── requirements.txt                # Locked Python dependencies
```

Notes:
- The Streamlit app's main entry point is `app.py` (run with `streamlit run app.py`).
- Static content (milestones and quotes) is stored in `janani-app/data/` to make it easy to update without changing code.

---

## Quick start — run locally (development)

Requirements:
- Python 3.9+ (3.10 recommended)
- git

Commands (from repo root):

```bash
# 1. Change into the app directory
cd janani-app

# 2. Create and activate a virtual environment
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows (Powershell)
# .\.venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 4. Run tests (recommended before running)
pytest -q

# 5. Run the app locally (Streamlit)
streamlit run app.py
```

Development tips:
- If you change `src/styles/main.css`, the Streamlit app reads the injected CSS on start; restart the Streamlit process to load CSS changes.
- Use the loader helpers in `src/utils/data_loader.py` to access milestones and quotes in code and tests.

---

## Tests

- Unit tests live in `janani-app/tests/` and are plain pytest tests.
- Useful commands:

```bash
# Run all tests
pytest -q

# Run a single test module
pytest -q tests/test_date_calc.py
```

---

## What's included in feature/phase1

The feature/phase1 branch implements the core MVP features for a single-user, privacy-friendly pregnancy companion:

- Due date and LMP inputs with robust parsing and calculations (see `src/utils/date_calc.py`).
- Gestational age computation and an easy-to-read weeks+days display.
- Static milestone and quote data files (`data/milestones.json`, `data/vedic_quotes.json`) and cached JSON loading utilities (`src/utils/data_loader.py`).
- Reusable UI components in `src/components/` (card and navigation) to keep presentation logic modular.
- A small CSS theme in `src/styles/main.css` to provide a consistent look and feel.
- Basic tests for date calculations and data loading.
- CI/workflow in `.github/workflows/deploy.yml` used to run tests and (optionally) deploy the Streamlit app.

Design choices for phase1:
- Keep user data local/default: the app does not require sign-up; data is not sent to external services by default.
- Provide a single, accessible view: calculator, milestones, and daily quote.
- Design components to be small and testable (pure functions where possible).

---

## File responsibilities (concise)

- src/components/card.py — Presents milestone or quote cards: title, description, optional image and progress.
- src/components/navigation.py — App header and tab navigation helpers; leverages st.session_state for tab persistence.
- src/utils/data_loader.py — Safe JSON loading, caching and helpers (load_milestones, load_quotes, get_milestone_by_week).
- src/utils/date_calc.py — All date arithmetic: parse_date, due_date_from_lmp, gestational_age_from_due_date, weeks_until_due, and helpers for human-readable strings.
- src/styles/main.css — App styling injected into the Streamlit app at startup for consistent visual design.

---

## The way forward — roadmap and phases

This section describes recommended phases after phase1 to guide development and prioritization. Each phase builds on the previous one and aims to balance user value vs. implementation effort.

Phase 1 (MVP) — COMPLETE (feature/phase1)
- Core calculator, milestone display, quotes, basic styling and tests.
- Local-first data model and basic accessibility considerations.

Phase 2 (Trust & polish) — next (low to moderate effort)
- Clinician review and citation: attach short, verified notes and references to week-specific, clinical recommendations.
- Localization: support at least one additional language (labels/text) and allow date format preferences.
- Improve accessibility: run an accessibility audit and fix keyboard navigation/ARIA as needed.
- Add a simple export (PDF / print-friendly summary) for clinic visits.

Phase 3 (Engagement & personalization) — medium effort
- Add user profiles (opt-in) with secure storage options for long-term tracking.
- Add light trackers: fetal movement (kick counter), weight, mood — data stored locally by default, cloud-sync opt-in.
- Scheduled reminders (email/calendar) and weekly highlights.

Phase 4 (Integrations & scaling) — higher effort
- Clinic/EMR integrations (FHIR export or PDF summary format for clinicians).
- Analytics and A/B testing for content effectiveness (privacy-first defaults, opt-in required).
- Community/peer features (moderated, opt-in groups) or partnerships with clinics.

Phase 5 (Advanced features) — long-term
- AI-assisted personalized content (summaries and tailored next steps), with clinician-in-the-loop signoff.
- Research partnerships (opt-in, anonymized dataset) and advanced health analytics.

Prioritization notes:
- Phase 2 items increase trust and adoption (clinician review, export). Prioritize clinician-reviewed content and clear sourcing early.
- Features that involve personal health data should be opt-in and GDPR/HIPAA-aware depending on target markets. Consult legal/compliance when adding cloud storage or analytics.

---

## Contributing

Contributions are welcome. Suggested workflow:

1. Fork the repo and create a topic branch from `feature/phase1` (or from `main` if instructed):

```bash
git checkout -b feat/your-feature feature/phase1
```

2. Implement your changes and add tests where appropriate.
3. Push and open a PR targeting `feature/phase1` (or the branch indicated by maintainers) with a clear description and link to any related issue.

Coding guidelines:
- Keep business logic in `src/utils/` and UI code in `src/components/` or `app.py`.
- New features that touch personal data must include a short privacy note and tests for expected behavior.
- Update the README or `docs/` when adding user-facing functionality.

---

## Troubleshooting & tips

- If Streamlit fails to start, confirm that your virtualenv is activated and packages are installed.
- If data files don't load, check `janani-app/data/` permissions and ensure `load_json()` paths are resolving to the repository `data/` folder.
- Use `pytest -q -k <expr>` to run a subset of tests during development.

---

## Maintainers / Contact

- Repo: s-eswar/littleone
- Maintainer: s-eswar (GitHub handle)

---

## License

Please add a LICENSE file at the repository root if you intend to publish or share the project publicly. Choose an appropriate open-source license (MIT/Apache-2.0) or a private license as required by your organization.


---

If you'd like, I can:
- Add a small `docs/` folder with a short architecture diagram and usage examples.
- Create `CONTRIBUTING.md` and `CODE_OF_CONDUCT.md` templates.
- Open issues or TODOs for Phase 2 items (clinician review, localization, export) as GitHub issues.

Tell me which of those you'd like me to prepare next and I'll create the files on feature/phase1.