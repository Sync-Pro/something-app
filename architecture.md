# URL Attribution Analytics - Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Next.js      │    │   FastAPI       │    │  PostgreSQL     │
│   Frontend     │◄──►│   Backend       │◄──►│   Database      │
│   Dashboard    │    │   - Redirects   │    │   - Links       │
│   - Analytics   │    │   - Tracking    │    │   - Clicks      │
│   - Campaigns   │    │   - Analytics   │    │   - Campaigns   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │  Tracking JS    │
                       │  - Client Events│
                       │  - Device Data  │
                       └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │  Optional AI    │
                       │  - LangChain    │
                       │  - Feature Flag │
                       └─────────────────┘

Data Flow:
1. User clicks /r/{slug} → FastAPI redirects → stores click data
2. Frontend requests analytics → FastAPI queries → displays dashboard
3. Tracking script captures events → FastAPI endpoints
4. AI module (optional) enhances analytics when enabled
```