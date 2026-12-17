# CourtVision

### NBA Analytics & Basketball Intelligence Platform

CourtVision is a basketball analytics platform designed to help users explore NBA statistics, compare players, analyze team performance, and gain insights into the game through data.

This project combines my passion for basketball with my interest in software engineering, data analytics, and artificial intelligence. I am building CourtVision incrementally from scratch to develop a strong understanding of full-stack software development and system design.

## Project Roadmap

### Stage 1 — NBA Analytics Platform
*Currently in development*

- [ ] Terminal-based statistics explorer
- [ ] Player and team search
- [ ] Statistical leaderboards
- [ ] Player comparisons
- [ ] Historical NBA statistics
- [ ] REST API development
- [ ] Database integration
- [ ] External NBA data integration
- [ ] Interactive analytics dashboard
- [ ] User authentication
- [ ] Testing and deployment

### Stage 2 — Fantasy GM Simulator
*Planned*

- Custom roster construction
- Salary cap management
- Trade evaluation
- Lineup optimization
- Player contract management
- Season simulations

### Stage 3 — Game Prediction Engine
*Planned*

- NBA game outcome predictions
- Team win probability analysis
- Player performance projections
- Historical matchup analysis
- Machine learning model development and evaluation

## Technology Stack

| Technology | Purpose | Status |
|---|---|---|
| Python | Core application logic | In use |
| Git / GitHub | Version control | Git in use |
| Flask | Backend and REST APIs | Planned |
| SQLite / PostgreSQL | Database management | Planned |
| SQLAlchemy | Object-relational mapping | Planned |
| HTML, CSS, JavaScript | Frontend development | Planned |
| Chart.js | Data visualization | Planned |
| React / Next.js | Advanced frontend development | Planned |
| Pytest | Automated testing | In use |
| Docker | Containerization | Planned |
| scikit-learn | Machine learning | Planned |

## Project Structure

```text
courtvision/              # repo root
├── courtvision/          # application package
│   ├── __init__.py
│   ├── main.py           # terminal menu; the only place that catches DataError
│   ├── data.py           # load_players: reads JSON, raises DataError on bad data
│   ├── exceptions.py     # DataError
│   ├── models.py         # Player class with validation
│   └── stats.py          # search, top scorer, team averages, leaderboards, filters
├── data/
│   └── players.json      # sample player data
├── tests/
│   ├── test_data.py
│   ├── test_models.py
│   └── test_stats.py
├── NOTES/                # daily learning notes (D1.md, D2.md, ...)
├── requirements.txt
├── README.md
└── .gitignore
```

## Getting Started

Run every command from the repo root.

```bash
pip install -r requirements.txt   # installs pytest
python -m courtvision.main        # start the app
pytest                            # run the tests
```

If `data/players.json` is missing or invalid, the app prints one error line and exits with code 1.

## Learning Objectives

Beyond building a functional basketball analytics platform, this project serves as a hands-on opportunity to develop practical software engineering skills:

- Programming fundamentals and object-oriented design
- Backend engineering and REST APIs
- Relational database design
- Frontend development
- Full-stack application architecture
- Testing and debugging
- Software security
- System design and scalability
- Applied machine learning

## Development Philosophy

CourtVision is being developed incrementally, beginning with programming fundamentals before introducing more advanced technologies.

The priority is understanding, implementing, testing, and debugging each component independently rather than relying on AI-generated implementations. AI is used as a learning resource for explanations, guidance, and code review.

Daily learning progress, technical findings, and development challenges are documented in the `NOTES/` directory.

## Current Development Status

**Stage 1 — Phase 1: Python Fundamentals**

- [x] Project initialization
- [x] Git repository setup
- [x] Python fundamentals
- [x] Lists and dictionaries practice
- [ ] Terminal-based NBA statistics explorer

Development started November 27, 2026.

---

*Built at the intersection of basketball, software engineering, and artificial intelligence.*