# WeatherGPT

Conversational weather intelligence for India — live conditions, forecasts, and disaster-aware advice in everyday language, not a dump of percentages.

Replies are grounded in fetched weather data. If live data is missing, the system should refuse to invent a forecast.

[![Live Demo](https://img.shields.io/badge/Live_Demo-weathergpt--20--seven.vercel.app-0284c7?style=for-the-badge)](https://weathergpt-20-seven.vercel.app)
[![React](https://img.shields.io/badge/React-18-61DAFB?style=flat&logo=react&logoColor=61DAFB)](https://react.dev)
[![Node.js](https://img.shields.io/badge/Node.js-Express-339933?style=flat&logo=nodedotjs&logoColor=white)](https://nodejs.org)
[![Python](https://img.shields.io/badge/Python-FastAPI-3776AB?style=flat&logo=python&logoColor=white)](https://fastapi.tiangolo.com)
[![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?style=flat&logo=google&logoColor=white)](https://ai.google.dev)

**Live demo:** [https://weathergpt-20-seven.vercel.app](https://weathergpt-20-seven.vercel.app)

[Features](#features) · [How it works](#how-it-works) · [Architecture](#architecture) · [Stack](#stack) · [Roles](#persona-roles) · [Languages](#languages) · [Quick start](#quick-start) · [API](#api) · [CLI](#cli-chatbot)

---

## Why WeatherGPT

Weather over the Indian subcontinent is not one forecast. Monsoon pulses, Bay of Bengal cyclones, heatwaves, and winter fog all need different advice depending on who is asking.

WeatherGPT is built so that:

- Answers stay tied to **live observations and forecasts**, not model memory
- A farmer, fisher, pilot, and commuter can ask the **same sky** and get **role-shaped** guidance
- Risk is shown in the **IMD / MoES four-colour** language people already know
- Chat works in **English and Indian languages**, with optional voice on the web app

---

## Features

| | What you get | Why it matters |
| --- | --- | --- |
| Current conditions | Temperature, feels-like, humidity, wind, visibility, pressure | One glance at what is happening now |
| Hourly + 7-day | Spline / cards for temperature, rain chance, and amounts | Plan a commute, a spray window, or a trip |
| Disaster colours | Green / Yellow / Orange / Red mapped to IMD-style thresholds | Early warning in language used by MoES / IMD |
| Role chat | Farmer, marine, aviation, disaster, citizen, and more | The same weather, different decisions |
| Maps | Leaflet radar / overlays | See rain and wind, not only numbers |
| Agromet | Crop calendar, spray windows, export | Timing for field work |
| NWP compare | GFS vs ECMWF-style ensemble view | Where models agree vs disagree |
| Climate view | Longer baseline vs today | Anomaly, not only the next 24 hours |
| Voice | Mic in, spoken reply out (web) | Hands-free in the field |
| CLI | Terminal chatbot in `cli/` | Same live-data + Gemini loop without a browser |

---

## How it works

```text
User question (typed, voice, or a role chip)
    → client POST /api/chat with location (GPS, city, or place in the sentence)
    → Express gateway extracts intent and location
    → live weather / forecast / alerts (Open-Meteo, OpenWeatherMap, IMD-style rules)
    → Python FastAPI agent may add risk, advisory, or NWP context
    → Gemini writes a short reply bound to that data
    → UI or CLI shows the reply
```

If weather fetch fails, the reply should not invent a forecast. If the Python service times out, the Node gateway can still answer with a grounded Gemini fallback.

```mermaid
flowchart LR
  U[User — chat, voice, or role] --> C[client/ React + Vite]
  C -->|HTTP / WebSocket| S[server/ Express :5001]
  S --> W[OpenWeatherMap / Open-Meteo]
  S --> M[ML-model/ FastAPI :8000]
  M --> G[Gemini]
  S --> G
  S --> DB[(MongoDB or in-memory)]
  C --> CLI[cli/ terminal chatbot]
```

---

## Architecture

```text
┌─────────────┐     HTTP / WS      ┌─────────────┐         ┌─────────────┐
│  client/    │ ─────────────────► │  server/    │ ──────► │  ML-model/  │
│  React+Vite │                    │  Express    │         │  FastAPI    │
│  :5173      │                    │  :5001      │         │  :8000      │
└─────────────┘                    └─────────────┘         └─────────────┘
                                          │
                                          ▼
                         Open-Meteo / OpenWeatherMap / Gemini
```

| Layer | Folder | Role |
| --- | --- | --- |
| Frontend | `client/` | Home, Weather, Alerts, Dashboard, About, chat, map. Deployed on Vercel. |
| API gateway | `server/` | `/api/weather`, `/api/chat`, auth, alerts, Socket.IO. Local or Render. |
| AI / ML | `ML-model/` | FastAPI tool-calling agent, risk, advisory, NWP. |
| CLI | `cli/` | Terminal chatbot (Open-Meteo + Gemini). |

Longer notes: [`ARCHITECTURE.md`](ARCHITECTURE.md)

---

## Stack

**Client** — React 18, Vite, React Router, Leaflet, Web Speech API, CSS design tokens (light / dark).

**Gateway** — Node.js, Express, Socket.IO, MongoDB (or in-memory fallback), JWT, Nodemailer for alert mail.

**Intelligence** — Python, FastAPI, Gemini, Open-Meteo / OpenWeatherMap, IMD-style rule thresholds.

---

## Disaster colours (IMD-style)

| Tier | Meaning | Typical idea |
| :---: | --- | --- |
| Green | Normal | Routine work and travel |
| Yellow | Watch | Stay updated; conditions can worsen |
| Orange | Alert | Prepare; avoid flood-prone / exposed areas |
| Red | Warning | Take action; follow official directions |

Exact numeric thresholds live in the services; the UI surfaces the colour, not a raw model guess.

---

## Persona roles

Pick a role in the dock. The same location is interpreted for a different job.

| Role | Focus | Example |
| --- | --- | --- |
| Farmer | Spray windows, sowing, heat on crops | “Is it safe to spray wheat this morning?” |
| Marine | Swell, squalls, trawler safety | “Wave height off Visakhapatnam tonight?” |
| Aviator | Ceiling, crosswind, visibility | “Brief IGI — ceiling and crosswinds.” |
| Disaster | Flood / cyclone colour and actions | “Flash-flood risk on the lower Brahmaputra?” |
| Citizen | Commute, umbrella, UV | “Will it rain in Mumbai this evening?” |
| Researcher | Synoptic / dew point / pressure | “Dew-point depression over the Gangetic plains.” |
| Urban planner | Drain strain, heat island | “Stormwater risk in Chennai centre.” |
| Climate | Baseline vs this season | “July rain vs the 10-year average.” |

---

## Languages

Chat and UI copy cover English plus major Indian languages (Hindi, Bengali, Telugu, Marathi, Tamil, Gujarati, Kannada, Malayalam, Odia, Punjabi, and others depending on the locale pack). Speech uses the matching `*-IN` recognition codes where the browser supports them.

---

## Quick start

**Need:** Node.js 18+, Python 3.10+, Git. MongoDB is optional (in-memory fallback).

### 1. Clone

```bash
git clone https://github.com/Ridaaa-Khan/WeatherGPT2.git
cd WeatherGPT2
```

### 2. Install

```bash
npm run install:all

cd ML-model/gpt-aiml
pip install -r requirements.txt
cd ../..
```

### 3. Environment

```bash
copy .env.example .env
```

On macOS / Linux use `cp .env.example .env`.

Fill at least:

| Variable | Used by |
| --- | --- |
| `GEMINI_API_KEY` (or `GEMINI_API_KEY_1`) | Node + Python LLM |
| `WEATHER_API_KEY` | OpenWeatherMap geocoding / observations |
| `MONGO_URI` | Users and cache (optional) |
| `JWT_SECRET` / `JWT_REFRESH_SECRET` | Auth |
| `ML_SERVICE_URL` | Gateway → FastAPI (`http://localhost:8000`) |
| `VITE_API_URL` | Frontend → gateway (empty in production for same-origin `/api`) |

Do not commit `.env`.

Optional: copy `ML-model/gpt-aiml/.env.example` to `ML-model/gpt-aiml/.env` if you run the Python service with its own keys.

### 4. Run three terminals

```bash
# Terminal 1 — UI  →  http://localhost:5173
cd client && npm run dev

# Terminal 2 — gateway  →  http://localhost:5001/health
cd server && npm start

# Terminal 3 — Python agent  →  http://localhost:8000/docs
cd ML-model/gpt-aiml
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Open [http://localhost:5173](http://localhost:5173).

Docker: `docker-compose.yml` at the repo root. Render blueprint: `render.yaml`.

---

## CLI chatbot

Same live weather + Gemini loop, no browser.

```bash
cd cli
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

---

## API

**Gateway** (`http://localhost:5001`)

- `GET /health`
- `POST /api/chat`
- `GET /api/weather/...` — current / forecast for the UI

```http
POST /api/chat
Content-Type: application/json

{
  "message": "Will it rain this evening in Lucknow?",
  "role": "citizen",
  "lang": "en",
  "lat": 26.8467,
  "lon": 80.9462
}
```

**Python service** (`http://localhost:8000`)

- `GET /health`
- `POST /chat` — natural-language Q&A with tool calling
- Interactive docs: `/docs`

---

## Project layout

```text
WeatherGPT2/
  client/              React + Vite frontend
  server/              Express API gateway
  ML-model/            Python weather intelligence
  cli/                 Terminal chatbot
  ARCHITECTURE.md
  docker-compose.yml
  render.yaml
  vercel.json
```

---

## Troubleshooting

**Port 5173, 5001, or 8000 already in use**

```powershell
Get-NetTCPConnection -LocalPort 5001 -ErrorAction SilentlyContinue |
  ForEach-Object { Stop-Process -Id $_.OwningProcess -Force }
```

**MongoDB connection failed — server continues in-memory**  
Expected if Atlas / local Mongo is down. Auth, chat, and weather still run; data is not persisted.

**Gemini 503 or quota**  
Wait and retry, or set backup keys (`GEMINI_API_KEY_2`, `GEMINI_API_KEY_3`). The gateway rotates when a key is exhausted.

**Frontend chat fails in production**  
Leave `VITE_API_URL` empty so the app uses same-origin `/api`, and proxy `/api` to the gateway (see `vercel.json`).

---

Originally built in collaboration as part of a team project. Deployed and maintained here by ** Rida Khan**  for this submission, with handling the python CLI chatbot, meteorological and weather API integration and LLM tool calling. 
