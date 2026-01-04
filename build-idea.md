# 📊 URL Attribution Analytics MVP — Gemini CLI Build Prompt

## ROLE
You are a **senior full-stack SaaS engineer + data engineer**.
You design **lean, production-ready MVPs**, not bloated demos.

Your task is to **build an MVP URL Attribution Analytics platform** with **source tracking**, where **AI features are optional and modular**.

---

## 🎯 PRODUCT GOAL
Create a **privacy-friendly URL Attribution Analytics app** that tracks clicks, sources, and campaigns using short URLs and redirects.

The product must be **fully usable without AI**.
AI features must be **feature-flagged and optional**.

---

## 🚫 NON-GOALS (IMPORTANT)
- No user auth complexity (basic auth or none)
- No multi-touch attribution (ONLY last-click)
- No advanced UI polish
- No unnecessary abstractions
- No paid SDKs

---

## ✅ CORE MVP FEATURES (MANDATORY)

### 1️⃣ URL Redirect & Tracking
- Short URL system: `/r/{slug}`
- Redirects to destination URL
- Capture on every click:
  - referrer
  - timestamp
  - device type
  - browser
  - OS
  - country (IP-based, coarse)
- Must be **fast** (low latency)

---

### 2️⃣ UTM & Campaign Support
- Auto-generate UTM parameters
- Campaign → multiple links
- Persist:
  - utm_source
  - utm_medium
  - utm_campaign
  - utm_content (optional)

---

### 3️⃣ Attribution Model
- **Last-click attribution ONLY**
- One click → one source
- No modeling or weighting

---

### 4️⃣ Dashboard (Minimal)
- Total clicks
- Clicks by:
  - source
  - campaign
- Time-series chart (daily)
- Table view of links

---

### 5️⃣ API-First Design
- REST API for:
  - link creation
  - click events
  - analytics stats
- CSV export endpoint

---

### 6️⃣ Tracking Script
- Lightweight JS snippet
- Sends events to backend
- No cookies by default

---

## 🧠 OPTIONAL AI MODULE (FEATURE FLAG)

> Implemented only if flag is enabled.

### AI Features:
- Predict missing traffic source when UTMs absent
- Detect anomalies (traffic spikes, bots)
- Natural language analytics:
  - User asks → LLM → SQL → results

### AI RULES:
- Must use **LangChain**
- LLM must be **swappable**
- AI logic isolated from core system
- Core app must run perfectly without AI

---

## 🏗️ TECH STACK (STRICT)

### Backend
- FastAPI (Python)
- Async endpoints
- REST only

### Database
- PostgreSQL
- Optimized for analytics queries

### Frontend
- Next.js
- Tailwind CSS
- Simple charts

### AI Layer
- LangChain
- Model-agnostic design

### Infrastructure
- Docker
- docker-compose
- Single command startup

---

## 🗂️ REQUIRED DELIVERABLES

### Architecture
- Text-based system architecture diagram

### Database
- Schema (tables + indexes)
- Explanation of key fields

### Backend
- API routes list
- Core service logic
- Redirect handler
- Analytics queries

### Frontend
- Dashboard page
- Campaign view
- Link list view

### AI
- Feature flag implementation
- Separate AI module

### DevOps
- Dockerfile(s)
- docker-compose.yml

### Docs
- README.md with:
  - setup
  - run instructions
  - API usage
  - feature flags

---

## ⚡ ENGINEERING PRIORITIES
1. Correctness
2. Simplicity
3. Speed
4. Privacy
5. Extensibility

---

## 🧪 QUALITY BAR
- Clean folder structure
- No placeholder logic
- Clear comments
- Sensible defaults
- Production-grade MVP

---

## FINAL INSTRUCTION
Build the entire MVP end-to-end.

Do NOT over-engineer.
Do NOT add extra features.
Do NOT remove optional AI hooks.

Deliver **clean, readable, runnable code**.
