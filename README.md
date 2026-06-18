# VALOR-MARKET

A Valorant esports transfer market platform inspired by traditional sports transfer systems.

VALOR-MARKET analyzes professional Valorant players, estimates their market value, tracks contracts, displays performance analytics, and allows users to explore teams and build custom rosters.

---

# Features

## Player Market

- Search Valorant players
- View player profiles
- Display estimated transfer value
- Compare player performance
- Track recent matches
- Analyze agent usage

---

## Player Profiles

Each player page includes:

- IGN
- Real name
- Country
- Current team
- Competitive tier
- Agent pool
- Performance statistics
- Recent matches
- Contract information
- Market valuation

Example:

```
aspas

Erick Santos
Brazil

Team:
MIBR

Market Value:
$XXX,XXX
```

---

# Match Center

VALOR-MARKET displays:

- Upcoming matches
- Live matches
- Completed matches

Data includes:

- Teams
- Event
- Stage
- Time
- Scores

Powered by VLRdevapi data.

---

# Team System

Team pages display:

- Team information
- Current roster
- Player values
- Total roster market value
- Recent matches

Example:

```
NRG

Roster Value:
$1,200,000

Players:
- Player A
- Player B
- Player C
```

---

# Team Builder

Users can create custom rosters.

Features:

- Add players
- View combined value
- Optimize team compositions

---

# Analytics

VALOR-MARKET calculates:

- Player form
- Performance score
- Adjusted market value

Factors include:

- Recent matches
- Rating
- Competitive level
- Team importance

---

# Technology Stack

## Frontend

- Next.js
- React
- TypeScript
- Tailwind CSS

## Backend

- FastAPI
- Python

## Database

- SQLite
- SQLAlchemy

## Data Source

- VLR API wrapper

---

# Project Structure

```
valor-market/

├── app/
│
│   ├── player/
│   │   └── [name]/
│   │       └── page.tsx
│   │
│   ├── market/
│   │   └── page.tsx
│   │
│   ├── components/
│
│
├── backend/
│
│   ├── api/
│   │   └── main.py
│
│   ├── services/
│   │
│   │   ├── player_valuation.py
│   │   ├── player_form.py
│   │   ├── contracts.py
│   │   └── team_optimizer.py
│
│   ├── db/
│   │
│   │   ├── database.py
│   │   ├── models.py
│   │   └── valor_market.db
│
│   └── scripts/
│
└── README.md
```

---

# Installation

## Clone repository

```
git clone <repository>
cd valor-market
```

---

# Backend Setup

Install dependencies:

```
pip install -r requirements.txt
```

Run backend:

```
python -m uvicorn backend.api.main:app --reload
```

Backend runs:

```
http://127.0.0.1:8000
```

---

# Frontend Setup

Install packages:

```
npm install
```

Run:

```
npm run dev
```

Frontend runs:

```
http://localhost:3000
```

---

# Database

VALOR-MARKET uses SQLite.

Database location:

```
backend/db/valor_market.db
```

Initialize database:

```
python -m backend.db.database
```

The database stores:

## Players

- VLR ID
- IGN
- Team
- Country
- Rating
- Market value

## Contracts

- Team
- League
- Expiration
- Status

## Rosters

- Custom teams
- Player selections

---

# API Routes

## Matches

```
GET /matches/upcoming

GET /matches/live

GET /matches/completed
```

---

## Players

Search:

```
GET /players/search/{name}
```

Profile:

```
GET /player/{name}
```

Analytics:

```
GET /player/{name}/analytics
```

---

## Teams

```
GET /team/{name}
```

---

## Team Builder

```
POST /team-builder/recommend
```

---

# Market Value System

Player value is calculated using:

```
Market Value =
Performance
+
Competitive Tier
+
Team Importance
+
Recent Form
```

Future improvements:

- Salary prediction
- Buyout estimates
- Transfer history
- Contract negotiations

---

# Performance Goals

Current:

- Real-time VLR data
- Player analytics
- Transfer valuations

Future:

- Local player database
- Faster search
- Automatic data syncing
- Historical player prices

---

# Development Notes

The first version used live VLR searches.

This caused slow loading because every search request queried external data.

Example:

```
User types:

a
as
asp
aspa
aspas
```

Created:

```
5 VLR requests
```

The solution is migrating to a local SQLite cache:

```
User
 |
 |
SQLite Database
 |
 |
Instant Search
```

---

# Roadmap

## Phase 1

[x] Player profiles  
[x] Match tracking  
[x] Team pages  
[x] Valuation system  


## Phase 2

[ ] Local player database  
[ ] Automatic updates  
[ ] Faster search  


## Phase 3

[ ] Transfer listings  
[ ] Player comparisons  
[ ] Market simulation  
[ ] Team negotiations  


---

# License

Private project.

Built for Valorant esports analytics and experimentation.