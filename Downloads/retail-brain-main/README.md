# Retail Brain OS

**The AI Operating System for Retail** — An end-to-end intelligent platform that transforms raw retail data into autonomous decisions, real-time insights, and explainable AI recommendations.

Built for **FreshMart India** — 50 stores across 16 Indian cities, 100K+ customers, 2M+ transactions.

---

## Table of Contents

1. [Overview](#overview)
2. [Architecture](#architecture)
3. [Quick Start](#quick-start)
4. [All 17 Screens](#all-17-screens)
5. [Backend Services](#backend-services)
6. [API Reference (90+ Endpoints)](#api-reference)
7. [Data Pipeline & ML Models](#data-pipeline--ml-models)
8. [Data Sources — Complete Reference](#data-sources--complete-reference)
9. [Real-Time Engine](#real-time-engine)
10. [Project Structure](#project-structure)
11. [Tech Stack](#tech-stack)
12. [Design System](#design-system)
13. [Configuration](#configuration)
14. [Key Innovations](#key-innovations)

---

## Overview

Retail Brain OS is not a dashboard — it is an **autonomous operating system** that:

- **Watches** — Monitors 50 stores in real-time (sales, inventory, sentiment, competitors, weather)
- **Thinks** — Generates explainable reasoning chains for every recommendation
- **Acts** — Produces executable action cards (purchase orders, promotions, price changes) that require human approval
- **Learns** — RL-based pricing agent that improves with every transaction (14,200+ training episodes)
- **Speaks** — Voice-first interface with browser speech recognition and text-to-speech responses

### What Makes It Different

| Traditional Dashboard | Retail Brain OS |
|----------------------|-----------------|
| Shows data | Generates decisions |
| Static charts | Live-updating metrics every 3-15 seconds |
| Manual analysis | Autonomous action cards with reasoning chains |
| Text-only interface | Voice input + spoken responses |
| Fixed data | Time-aware simulation (revenue grows through the day) |

---

## Architecture

```
┌──────────────────────────────────────────────────────────────┐
│  FRONTEND — React 18 + TypeScript + Tailwind                 │  :5173
│  17 Screens │ TanStack Query (auto-polling) │ Framer Motion  │
│  Web Speech API │ Leaflet Maps │ Recharts                    │
├──────────────────────────────────────────────────────────────┤
│  BACKEND — FastAPI (async) + WebSocket                       │  :8000
│  90+ endpoints │ 12 services │ 18 routers │ Pydantic v2      │
├──────────────┬───────────────┬───────────────────────────────┤
│  Data Layer  │  Real-Time    │  Intelligence                 │
│  CSV + SQLite│  Sim Clock    │  Action Engine                │
│  2,000 prods │  Live Engine  │  Anomaly Detection            │
│  50 stores   │  Event Buffer │  Competitor Tracking          │
│  101 promos  │  WebSocket    │  Sentiment Analysis           │
├──────────────┴───────────────┴───────────────────────────────┤
│  ML PIPELINES (pre-trained, served from data/)               │
│  NBEATSx Forecast │ K-Means RFM │ Random Forest Churn        │
│  OLS Elasticity │ Q-Learning RL │ Isolation Forest Anomaly    │
└──────────────────────────────────────────────────────────────┘
```

### Data Flow

```
                        ┌─────────────┐
                        │  Sim Clock  │ ← Wall-clock time drives
                        │  (sim_clock)│   revenue, footfall, events
                        └──────┬──────┘
                               │
  ┌────────────┐    ┌──────────▼──────────┐    ┌──────────────┐
  │  CSV Data  │───>│  Backend Services    │───>│  API Routers │
  │  (static)  │    │  (cached + seeded)   │    │  (+ jitter)  │
  └────────────┘    └──────────┬──────────┘    └──────┬───────┘
                               │                       │
                    ┌──────────▼──────────┐    ┌──────▼───────┐
                    │  Live Engine        │    │  Frontend    │
                    │  (auto-generates    │    │  (polls every│
                    │   events on poll)   │    │   3-15 sec)  │
                    └─────────────────────┘    └──────────────┘
```

---

## Quick Start

### Prerequisites

- **Python 3.11+**
- **Node.js 18+**
- No database needed (SQLite fallback)
- No API keys needed (all data is synthetic)

### Step 1: Clone and Install

```bash
git clone <repo-url>
cd retail-brain-main

# Backend dependencies
pip install -r requirements.txt

# Frontend dependencies
cd frontend && npm install --legacy-peer-deps && cd ..
```

### Step 2: Start the Backend

```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

Verify at **http://localhost:8000/docs** — you'll see 90+ endpoints.

### Step 3: Start the Frontend

```bash
cd frontend
npm run dev
```

You should see:
```
  VITE v6.0.5  ready in 400ms
  ➜  Local:   http://localhost:5173/
```

### Step 4: Open the App

Navigate to **http://localhost:5173** — all 17 screens are live with synthetic data.

### Run with Docker (Alternative)

```bash
cp .env.example .env.local
docker-compose -f infra/docker-compose.yml up --build
```

This starts 5 services: backend, frontend, PostgreSQL, Redis, Celery worker.

---

## All 17 Screens

### 1. Command Center (`/`)
**The nerve center.** Real-time KPIs that update every 8 seconds — today's revenue (grows through the day following an S-curve), active alerts (accumulate hourly), forecast accuracy, RL agent savings. Includes alert feed pulling from live engine, model health metrics, regional snapshot, and interactive sales trend chart with today's live data point.

**Key data:** `useDashboardKPIs` (8s refresh), `useDashboardAlerts` (15s), `useSalesTrend` (10s)

### 2. Action Engine (`/actions`)
**AI-generated autonomous actions.** Each card contains a 4-step reasoning chain showing exactly why the AI recommends this action. Types: purchase orders, promotion drafts, price changes, replenishment, staff allocation, store alerts. Approve or reject with one click — state updates instantly via query invalidation. New cards spawn every ~90 seconds.

**Key data:** 11+ action cards, each with `reasoning_chain[4]`, `expected_impact`, `affected_stores`, `affected_products`

### 3. Forecasting (`/forecast`)
**30-day demand predictions by category.** NBEATSx deep learning model (60-day lookback → 30-day horizon). Shows weekly forecast, category drilldown, accuracy metrics (MAPE 14.7% overall), and external signals (weather, promotions, holidays, weekends).

**Key data:** 5 categories × 30 days = 150 forecast data points

### 4. Customer Intelligence (`/customers`)
**RFM segmentation + churn prediction.** Three customer clusters visualized with segment distribution, churn risk heatmap, category affinity matrix (which segment buys what), CLV calculations, and personalized re-engagement recommendations per segment.

**Key data:** 3 segments, churn AUC 0.87, category affinity matrix

### 5. Pricing Optimization (`/pricing`)
**Price elasticity + RL agent.** Arc elasticity and OLS log-log regression for 2,000 products. Discount sensitivity curves by category. Q-learning RL agent (14,200 episodes) recommending optimal discounts. Cannibalization risk analysis. RL training status updates every 5 seconds.

**Key data:** 2,000 product elasticities, 51 discount recommendations, RL epsilon/reward curves

### 6. Narrative Intelligence (`/narrative`)
**News-driven retail signals.** Extracts actionable signals from news (infrastructure projects, regulatory changes, weather events, competitor moves). Each signal has a causal chain, impact magnitude, time horizon (up to 240 days), and an AI-generated preparation plan.

**Key data:** 5-8 narrative signals with NLP extraction

### 7. Simulation Studio (`/simulation`)
**Monte Carlo what-if engine.** Pre-built scenarios: run a promotion campaign, change prices, open a new store, face a supply disruption, or handle a competitor entry. Each simulation runs 1,000 iterations and shows revenue distribution, confidence intervals, and risk metrics.

**Key data:** 5 scenario types, 1,000 iterations per run

### 8. Emotional Commerce (`/emotion`)
**Customer emotion analysis.** Classifies customer reviews into 6 emotions (joy, surprise, neutral, sadness, anger, fear). Shows emotion distribution pie chart, trigger products per emotion, weekly timeline, and AI recommendations (amplify positive triggers, improve quality for negative ones).

**Key data:** 6 emotion categories, top products per emotion, weekly trends

### 9. AI Advisor (`/advisor`)
**Chat with Claude.** Ask business questions in natural language. The advisor responds with structured analysis including confidence scores, reasoning chains, causal analysis, and regret analysis ("act now vs wait" framework). Supports follow-up questions.

**Key data:** Claude API integration (requires `ANTHROPIC_API_KEY`)

### 10. Sentiment Intelligence (`/sentiment`)
**Social sentiment monitoring.** Aggregates sentiment from Google reviews, Twitter/X, complaint tickets, app reviews, and Instagram. Shows store-level sentiment bars (jittered live), 30-day timeline with sales index overlay, sentiment alerts, and sentiment-sales correlation analysis (48-hour lag discovery).

**Key data:** 49 stores × 5 sources, 30-day timeline, correlation lag analysis

### 11. Competitor Map (`/competitors`)
**Geographic competitive intelligence.** Leaflet map showing 50 own stores (amber) vs 30 competitor stores (color-coded by brand: Reliance Trends, Shoppers Stop, Lifestyle, Westside, Max Fashion, Zara). Proximity radius circles. Price signal tracking with live jitter. Competitor activity alerts. Threat assessment by city.

**Key data:** 80 store markers, 30+ price signals, brand-level threat analysis

### 12. Shelf Vision (`/shelf`)
**Planogram compliance monitoring.** Tracks fill rates across 15+ zone types (gondola, wall unit, chiller, freezer, checkout, promotional island). Detects shelf gaps with revenue loss estimation. Store-level compliance grades (A-F). Upload interface for shelf image analysis.

**Key data:** 40 top zones by revenue loss, compliance scores per store, gap detection

### 13. Voice Assistant (`/voice`)
**Voice-first interface.** Real browser speech recognition (Web Speech API) — click mic, speak your question, get a structured response with data points and follow-up suggestions. Supports 8 domains: revenue, top sellers, low stock, staffing, forecast, churn, promotions, store performance. Responses are spoken aloud (text-to-speech). Quick command panel on the right.

**Key data:** 8 query domains, structured responses with `data_points[]` and `suggested_followups[]`

### 14. Route Optimizer (`/routes`)
**Vehicle routing optimization.** Leaflet map showing optimized delivery routes across Indian cities with real coordinates. Vehicle assignments, waypoint ordering, distance calculations. Lateral transshipment recommendations for inter-store stock transfers.

**Key data:** Multi-vehicle routes on real Indian city coordinates

### 15. Retailer DNA (`/onboarding`)
**Conversational onboarding.** 10-step survey that captures the retailer's profile (biggest challenges, strongest categories, growth goals, seasonal risks, tech maturity). After completion, generates personalized insights: priority modules, quick wins, seasonal alerts, and growth recommendations tailored to their answers.

**Key data:** 10 questions, AI-generated personalized insights

### 16. Demo Story (`/demo`)
**Guided narrative demo.** Follows Ravi, FreshMart's founder, through a 5-stage transformation story: Normal Operations → Threats Detected → AI Response → Approve Actions → Results. Each stage has threat cards, AI action cards with reasoning chains, and before/after KPI comparison showing revenue uplift, churn reduction, and efficiency gains.

**Key data:** 5 stages, before/after KPI comparison, Ravi's profile

### 17. Live Feed (`/live`)
**Real-time event stream.** Auto-generating events based on elapsed time (no manual clicks needed) — sales, anomalies, stockouts, competitor moves, weather alerts, sentiment shifts, AI insights. Severity-colored cards with auto-scroll. Pre-built scenario injection (competitor flash sale, monsoon impact, demand spike, churn wave). Custom event injection form.

**Key data:** 200-event circular buffer, 7 event types, 4 pre-built scenarios, WebSocket streaming

---

## Backend Services

### Core Services (`backend/app/services/`)

| Service | File | Purpose | Key Functions |
|---------|------|---------|---------------|
| **Data Access** | `data_service.py` | CSV pipeline reader, dashboard KPIs | `compute_dashboard_kpis()`, `get_products()`, `get_stores()` |
| **Action Engine** | `action_engine.py` | Autonomous action card generation | `get_action_cards()`, `approve_action()`, `reject_action()` |
| **Live Engine** | `live_engine.py` | Real-time event generation | `generate_event()`, `inject_scenario()`, `get_live_stats()` |
| **Data Generator** | `data_generator.py` | Dynamic retail hierarchy | `get_retail_hierarchy()`, `get_dynamic_products()`, `get_sales_history()` |
| **Anomaly** | `anomaly_service.py` | Demand anomalies, dead inventory | `get_demand_anomalies()`, `get_dead_inventory()`, `get_store_fatigue()` |
| **Competitor** | `competitor_service.py` | Competitor tracking & pricing | `get_competitor_stores()`, `get_price_signals()`, `get_competitive_landscape()` |
| **Sentiment** | `sentiment_service.py` | Multi-source sentiment analysis | `get_store_sentiment()`, `get_sentiment_timeline()`, `get_sentiment_correlations()` |
| **Shelf** | `shelf_service.py` | Planogram compliance | `get_planogram_status()`, `get_shelf_gaps()`, `get_compliance_scores()` |
| **Voice** | `voice_service.py` | NL query processing (8 domains) | `process_voice_query(query)` |
| **Retailer DNA** | `retailer_dna.py` | Onboarding + personalization | `get_onboarding_questions()`, `save_profile()`, `get_personalized_insights()` |
| **Demo Story** | `demo_story.py` | 5-stage narrative | `get_demo_stages()`, `advance_demo()`, `get_demo_kpi_comparison()` |

### Utility Modules (`backend/app/utils/`)

| Module | Purpose |
|--------|---------|
| `sim_clock.py` | Wall-clock simulation — `day_progress()`, `today_revenue()`, `footfall_multiplier()`, `active_alert_count()` |
| `jitter.py` | Per-request value variation — `jitter_value()`, `jitter_nested()`, `jitter_list_field()` |
| `csv_importer.py` | CSV → database import utility |

---

## API Reference

Interactive docs at **http://localhost:8000/docs** (Swagger UI).

### Dashboard (`/api/dashboard`)
| Method | Endpoint | Description | Refresh |
|--------|----------|-------------|---------|
| GET | `/kpis` | Time-aware KPIs (revenue grows through day) | 8s |
| GET | `/alerts` | Alerts (static + live engine events) | 15s |
| GET | `/model-health` | ML model accuracy metrics | 30s |
| GET | `/regional-snapshot` | Revenue by region | 15s |
| GET | `/sales-trend` | Weekly trend + today's live data point | 10s |

### Actions (`/api/actions`)
| Method | Endpoint | Description | Refresh |
|--------|----------|-------------|---------|
| GET | `/` | All action cards (normalized) | 10s |
| GET | `/summary` | Counts by type/priority/status | 10s |
| GET | `/pending` | Only pending cards | 10s |
| GET | `/{action_id}` | Single card with reasoning chain | — |
| POST | `/{action_id}/approve` | Approve → invalidates queries | — |
| POST | `/{action_id}/reject` | Reject → invalidates queries | — |

### Forecast (`/api/forecast`)
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/weekly` | 7-day forecast by category |
| GET | `/category/{category}` | 30-day forecast for one category |
| GET | `/accuracy` | MAPE by category |
| GET | `/signals` | External signals (weather, promo, holiday) |

### Customers (`/api/customers`)
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/segments` | RFM segmentation (3 clusters) |
| GET | `/churn` | Churn risk + feature importance |
| GET | `/clv` | Lifetime value by segment |
| GET | `/affinity` | Category affinity heatmap |
| GET | `/recommendations` | Re-engagement actions |
| GET | `/rfm` | Raw RFM metrics |

### Pricing (`/api/pricing`)
| Method | Endpoint | Description | Refresh |
|--------|----------|-------------|---------|
| GET | `/elasticity` | Price elasticity (2,000 products) | — |
| GET | `/optimal-discounts` | Recommended discounts | — |
| GET | `/sensitivity` | Discount response curves | — |
| GET | `/timing` | Seasonal promotion windows | — |
| GET | `/cannibalization` | Cross-product risk | — |
| GET | `/rl-recommendations` | RL agent suggestions | — |
| GET | `/rl-status` | RL training progress | 5s |

### Sentiment (`/api/sentiment`)
| Method | Endpoint | Description | Refresh |
|--------|----------|-------------|---------|
| GET | `/stores` | Store sentiment (jittered live) | 12s |
| GET | `/timeline` | 30-day trend (sentiment + sales) | — |
| GET | `/alerts` | Sentiment alerts | 15s |
| GET | `/correlations` | Sentiment-sales lag analysis | — |

### Competitor (`/api/competitor`)
| Method | Endpoint | Description | Refresh |
|--------|----------|-------------|---------|
| GET | `/map` | All stores for map visualization | — |
| GET | `/price-signals` | Price gap tracking (jittered) | 15s |
| GET | `/alerts` | Competitor activity alerts | 20s |
| GET | `/landscape` | Threat assessment by brand/city | — |

### Shelf (`/api/shelf`)
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/planogram` | Zone compliance (top 40 by revenue loss) |
| GET | `/gaps` | Missing products with revenue impact |
| GET | `/compliance` | Store-level grades (A-F) |

### Voice (`/api/voice`)
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/query` | Process NL query → structured response |
| GET | `/suggestions` | Quick command suggestions |

### Live Feed (`/api/live`)
| Method | Endpoint | Description | Refresh |
|--------|----------|-------------|---------|
| GET | `/events` | Recent events (auto-generates new ones) | 3s |
| GET | `/stats` | Event statistics | 3s |
| POST | `/generate` | Generate batch of events | — |
| POST | `/inject` | Inject custom event | — |
| POST | `/scenario` | Inject pre-built scenario | — |
| GET | `/scenarios` | Available scenarios | — |
| WS | `/stream` | WebSocket live stream (2-4s) | — |

### Retail Data (`/api/retail`)
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/hierarchy` | Full org hierarchy (Org→Region→Store→Category→Product) |
| GET | `/products` | All products with attributes |
| GET | `/stores` | All stores with region mapping |
| GET | `/sales-history` | Aggregated daily sales |
| GET | `/weather-signals` | Weather impact per city |
| GET | `/inventory-movements` | Daily inventory flows |
| GET | `/promotions` | Active promotions |

### Onboarding (`/api/onboarding`)
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/questions` | Survey questions with options |
| POST | `/profile` | Save answers → invalidates insights |
| GET | `/profile` | Retrieve saved profile |
| GET | `/insights` | Personalized AI recommendations |

### Demo (`/api/demo`)
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/stages` | All 5 demo stages |
| GET | `/kpi-comparison` | Before vs after metrics |
| POST | `/advance/{stage}` | Progress narrative → invalidates queries |
| GET | `/profile` | Ravi's FreshMart profile |

### Anomaly (`/api/anomaly`)
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/demand` | Demand spikes and drops |
| GET | `/dead-inventory` | Items unsold 30+ days |
| GET | `/store-fatigue` | Performance degradation signals |
| GET | `/weather-demand` | Weather-aware demand forecast |

### Other
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Service status + version |
| WS | `/ws/live` | Live data stream (RL, sales, alerts) |
| WS | `/ws/advisor` | Streaming AI advisor chat |

---

## Data Pipeline & ML Models

### Pre-Trained Models (served from `data/`)

| Model | Method | Input | Output | Accuracy | File |
|-------|--------|-------|--------|----------|------|
| Demand Forecast | NBEATSx (60d→30d) | Daily revenue by category | 30-day predictions | MAPE 14.7% | `data/forecasts/forecast_results.csv` |
| Customer Segments | K-Means (RFM) | Recency, Frequency, Monetary | 3 clusters | Silhouette 0.65 | `data/customer_intelligence/segment_summary.csv` |
| Churn Prediction | Random Forest (10 features) | RFM + behavioral | Churn probability | AUC 0.87 | `data/customer_intelligence/` |
| Price Elasticity | Arc elasticity + OLS log-log | Price & quantity history | Elasticity coefficients | 2,000 products | `data/pricing_optimization/` |
| RL Pricing Agent | Q-Learning | State (inventory, demand) | Discount % | 14,200 episodes | Runtime memory |
| Anomaly Detection | Isolation Forest | Daily metrics | Anomaly flag + severity | contamination 0.05 | Runtime |
| Emotion Classifier | DistilBERT | Customer review text | 6 emotions + confidence | F1 0.83 | HuggingFace API |

### Training Scripts (`scripts/`)

```bash
python scripts/generate_data.py          # Generate synthetic retail data
python scripts/train_forecast.py          # Train NBEATSx demand forecast
python scripts/predict_forecast.py        # Run forecast inference
python scripts/customer_intelligence.py   # Train RFM + churn models
python scripts/pricing_optimization.py    # Train elasticity + RL agent
```

### Data Files (`data/`)

```
data/
├── products.csv                          # 2,000 product SKUs
├── stores.csv                            # 101 store locations (16 Indian cities)
├── promotions.csv                        # 51 promotions
├── customer_intelligence/
│   ├── segment_summary.csv               # RFM clusters
│   ├── category_affinity.csv             # Segment × category share
│   ├── recommendations.csv               # Re-engagement actions
│   └── *.png                             # Visualizations
├── forecasts/
│   ├── forecast_results.csv              # 30-day predictions
│   └── evaluation_plot.png
└── pricing_optimization/
    ├── optimal_discounts.csv             # Per-product discounts
    ├── discount_sensitivity.csv          # Response curves
    ├── cannibalization_risk.csv          # Cross-product risk
    └── *.png                             # Visualizations
```

---

## Data Sources — Complete Reference

Retail Brain OS uses a **three-layer data architecture**: static CSV files (ML pipeline outputs), dynamic synthetic generators (in-memory), and real-time utilities (sim clock + jitter). No external database or API keys are required — everything runs from local files and deterministic generation.

### Layer 1: Static CSV Files (ML Pipeline Outputs)

These files are generated once by the training scripts and served as read-only data.

#### Core Catalog Files

| File | Records | Key Columns | Description |
|------|---------|-------------|-------------|
| `data/products.csv` | 2,000 | `product_id`, `product_name`, `category`, `subcategory`, `base_price`, `cost_price`, `brand` | Full product catalog across 8+ categories (Electronics, Clothing, Footwear, Beauty, Home, Groceries). Price range: ₹73 – ₹24,999. Indian brands (Aashirvaad, Tata Gold, Banarasi). |
| `data/stores.csv` | 100 | `store_id`, `store_name`, `city`, `store_type`, `latitude`, `longitude` | Store locations across 16 Indian cities. Types: `mall`, `standalone`, `online`. |
| `data/promotions.csv` | 50 | `promo_id`, `product_id`, `category`, `discount_pct`, `start_date`, `end_date`, `promo_type` | Promotional campaigns. Types: `seasonal`, `flash_sale`, `festival`, `clearance`. Discounts: 5–60%. |

**How they're loaded:** `csv_importer.py` reads these on startup → inserts into SQLite (`demo.db`) if tables are empty → `data_service.py` caches them in memory via `@lru_cache`.

#### Forecast Outputs (`data/forecasts/`)

| File | Records | Key Columns | Generated By |
|------|---------|-------------|--------------|
| `forecast_results.csv` | 150 | `category`, `forecast_date`, `predicted_revenue` | `scripts/train_forecast.py` (NBEATSx) |

5 categories × 30 days = 150 daily revenue predictions. Example: Beauty on 2026-01-01 → ₹2,01,726.90.

**Used by:** `/api/forecast/weekly`, `/api/forecast/category/{name}`, `/api/dashboard/sales-trend`

#### Customer Intelligence Outputs (`data/customer_intelligence/`)

| File | Records | Key Columns | Generated By |
|------|---------|-------------|--------------|
| `segment_summary.csv` | 3 | `segment_label`, `customer_count`, `avg_recency`, `avg_frequency`, `avg_monetary`, `churn_probability` | `scripts/customer_intelligence.py` (K-Means + RF) |
| `category_affinity.csv` | 15 | `segment`, `category`, `share_of_wallet` | Same script |
| `recommendations.csv` | 3 | `segment`, `strategy`, `channels`, `expected_impact` | Same script |

**Segment breakdown:**

| Segment | Customers | % of Base | Churn Risk | Avg Frequency |
|---------|-----------|-----------|------------|---------------|
| Inactive | 44,069 | 44.1% | 51% (high) | Low |
| Loyal | 29,431 | 29.4% | 5% (low) | 7.14 |
| New | 26,500 | 26.5% | 13% (medium) | 6.38 |

**Used by:** `/api/customers/segments`, `/api/customers/churn`, `/api/customers/clv`, `/api/customers/affinity`

#### Pricing Optimization Outputs (`data/pricing_optimization/`)

| File | Records | Key Columns | Generated By |
|------|---------|-------------|--------------|
| `price_elasticity.csv` | 2,000 | `product_id`, `elasticity`, `sensitivity_label`, `base_price`, `cost_price`, `margin_pct` | `scripts/pricing_optimization.py` |
| `optimal_discounts.csv` | 2,000 | `product_id`, `optimal_discount`, `profit_uplift`, `revenue_change` | Same script |
| `discount_sensitivity.csv` | 38 | `category`, `month`, `discount_level`, `demand_response` | Same script |
| `cannibalization_risk.csv` | 25 | `subcategory_a`, `subcategory_b`, `risk_score`, `overlap_pct` | Same script |
| `margin_impact_summary.csv` | 5 | `category`, `avg_margin`, `total_impact` | Same script |
| `promotion_timing.csv` | 60 | `category`, `month`, `demand_index`, `promotion_score`, `recommendation` | Same script |

**Used by:** `/api/pricing/elasticity`, `/api/pricing/optimal-discounts`, `/api/pricing/sensitivity`, `/api/pricing/timing`, `/api/pricing/cannibalization`

---

### Layer 2: Dynamic Synthetic Generators (In-Memory)

These services generate data programmatically using deterministic RNG (`seed=42`). Data is computed once and cached via `@lru_cache` — reproducible across restarts but never written to disk.

#### `data_generator.py` — Retail Hierarchy Generator

| Function | Output | Volume | Caching |
|----------|--------|--------|---------|
| `get_dynamic_products()` | Full product catalog with SKU variants (size × color) | 80+ products → ~400 SKU variants | `@lru_cache` |
| `get_dynamic_stores()` | Store hierarchy: 4 regions × ~12 cities each | 50 stores with coordinates, weather, monsoon data | `@lru_cache` |
| `get_retail_hierarchy()` | Full org tree: Org → Region → City → Store → Category → Product | Nested JSON tree | `@lru_cache` |
| `get_dynamic_promotions()` | Promotion templates (seasonal, flash, festival) | 10 template types, 5–60% discount range | `@lru_cache` |
| `get_sales_history()` | Aggregated daily sales per store | 365 days × 50 stores | `@lru_cache` |
| `get_weather_signals()` | Weather impact per city | 16 cities with temperature, rainfall, impact scores | `@lru_cache` |
| `get_inventory_movements()` | Daily stock in/out flows | Per-product per-store movements | `@lru_cache` |

**Indian product catalog includes:** Electronics (Sony, Samsung), Clothing (Banarasi Saree, Kurti), Beauty (Lakmé, Biotique), Groceries (Aashirvaad Atta, Tata Gold Tea), Home (Prestige Cooker, Godrej Almirah).

#### `action_engine.py` — Autonomous Action Cards

| Function | Output | Behavior |
|----------|--------|----------|
| `get_action_cards()` | AI-generated action cards with 4-step reasoning chains | 11+ initial cards, new cards spawn every ~90s |
| `approve_action(id)` | Updates card status to `approved` | Invalidates frontend queries |
| `reject_action(id)` | Updates card status to `rejected` | Invalidates frontend queries |
| `get_action_summary()` | Counts by type/priority/status | Aggregates from card list |

**Card types:** `purchase_order`, `promotion_draft`, `price_change`, `replenishment`, `staff_allocation`, `store_alert`

Each card contains:
```json
{
  "reasoning_chain": [
    { "step": 1, "observation": "...", "logic": "...", "data_point": "..." },
    { "step": 2, "observation": "...", "logic": "...", "data_point": "..." },
    { "step": 3, "observation": "...", "logic": "...", "data_point": "..." },
    { "step": 4, "observation": "...", "logic": "...", "data_point": "..." }
  ],
  "expected_impact": { "revenue_impact": 486000, "cost_impact": -12000, "confidence": 82 }
}
```

#### `live_engine.py` — Real-Time Event Stream

| Function | Output | Behavior |
|----------|--------|----------|
| `generate_event()` | Single event (sale, anomaly, stockout, competitor, weather, sentiment, AI insight) | Weighted random type selection |
| `get_recent_events()` | Last 200 events from circular buffer | Auto-generates 0–3 new events per poll (scaled by footfall) |
| `inject_scenario(name)` | Batch of 3–5 themed events | Pre-built: `competitor_flash_sale`, `monsoon_impact`, `demand_spike`, `churn_wave` |
| `get_live_stats()` | Event count by type + severity breakdown | Real-time aggregation from buffer |

**Auto-generation:** On every `GET /api/live/events` poll, the engine checks elapsed time since last generation and creates new events based on `sim_clock.footfall_multiplier()` — more events during lunch and evening rush.

#### `anomaly_service.py` — Anomaly Detection

| Function | Output | Data Source |
|----------|--------|-------------|
| `get_demand_anomalies()` | Demand spikes/drops with severity | 20 hardcoded products × Isolation Forest mock |
| `get_dead_inventory()` | Items unsold for 30+ days | Generated from product catalog |
| `get_store_fatigue()` | Performance degradation signals by store | 50 stores × fatigue index calculation |
| `get_weather_demand()` | Weather-aware demand forecasts by city | 16 cities × weather + seasonal impact |

#### `sentiment_service.py` — Multi-Source Sentiment

| Function | Output | Sources |
|----------|--------|---------|
| `get_store_sentiment()` | Per-store sentiment scores (0–100) | Google reviews, Twitter/X, complaint tickets, app reviews, Instagram |
| `get_sentiment_timeline()` | 30-day trend with sales overlay | Synthetic daily scores |
| `get_sentiment_alerts()` | Sentiment drop alerts | Threshold-based detection |
| `get_sentiment_correlations()` | Sentiment ↔ sales lag analysis | Cross-correlation (48-hour lead discovery) |

#### `competitor_service.py` — Competitive Intelligence

| Function | Output | Competitors Tracked |
|----------|--------|---------------------|
| `get_competitor_stores()` | 30 competitor store locations with coordinates | Reliance Trends, Shoppers Stop, Lifestyle, Westside, Max Fashion, Zara |
| `get_own_stores_map()` | 50 own store locations for map overlay | FreshMart stores |
| `get_price_signals()` | Price gap tracking (our price vs competitor price) | 30+ product-level comparisons |
| `get_competitor_alerts()` | Competitor activity alerts (new stores, promotions) | Distance-based proximity alerts |
| `get_competitive_landscape()` | Threat assessment by brand and city | Brand analysis + city-level competition |

#### `shelf_service.py` — Planogram & Compliance

| Function | Output |
|----------|--------|
| `get_planogram_status()` | Zone compliance across 15+ zone types (gondola, chiller, freezer, checkout, promotional island) |
| `get_shelf_gaps()` | Missing products with estimated daily revenue loss |
| `get_compliance_scores()` | Store-level grades (A–F) |

#### `voice_service.py` — Voice Query Processing

| Domain | Sample Query | Response Data |
|--------|-------------|---------------|
| Revenue | "What's today's revenue?" | Total revenue, growth %, top store |
| Top Sellers | "Top selling products" | Product name, units sold, revenue |
| Low Stock | "Any stock alerts?" | Product, store, current stock, days until stockout |
| Staffing | "Staff utilization?" | Store efficiency %, overtime hours |
| Forecast | "Next week forecast?" | Category predictions, trend direction |
| Churn | "Churn risk?" | At-risk count, segment, top reasons |
| Promotions | "Active promotions?" | Campaign name, discount %, ROI |
| Store Performance | "How's Mumbai doing?" | Revenue, footfall, NPS, vs target % |

#### `demo_story.py` — Narrative Demo Engine

Hardcoded 5-stage transformation story for hackathon presentation:

| Stage | Title | Content |
|-------|-------|---------|
| 1 | Normal Operations | Ravi's FreshMart profile: 8 stores in Pune, ₹18.5Cr annual revenue, 42K customers |
| 2 | Threats Detected | 23% Electronics revenue drop + stock critical at 3 stores + 142 churn-risk customers |
| 3 | AI Response | Action cards with reasoning chains for each threat |
| 4 | Approve Actions | Human-in-the-loop approval flow |
| 5 | Results | Before/after KPI comparison: revenue uplift, churn reduction, efficiency gains |

#### `retailer_dna.py` — Onboarding & Personalization

| Function | Output |
|----------|--------|
| `get_onboarding_questions()` | 10-step survey (challenges, categories, goals, tech maturity, seasonal risks) |
| `save_profile(answers)` | Persists retailer profile in memory |
| `get_personalized_insights()` | AI-generated priority modules, quick wins, seasonal alerts based on answers |

Default profile: Ravi Kulkarni (FreshMart) — 50 stores, ₹85Cr monthly revenue, 1,25,000 customers.

---

### Layer 3: Real-Time Data Utilities

These utilities make static/synthetic data feel alive without a real database.

#### Simulation Clock (`sim_clock.py`)

Derives all dynamic values from wall-clock time. Pure functions — no state, no database.

| Function | Output | Resolution |
|----------|--------|------------|
| `day_progress()` | 0.0 (9 AM) → 1.0 (10 PM) | Continuous |
| `footfall_multiplier()` | 0.0–1.0 (double peak: 12:30 PM lunch + 7 PM evening) | Continuous |
| `today_revenue(target=₹24L)` | Cumulative revenue following S-curve: `target × (1 - e^(-3.5 × progress))` | Per-minute |
| `today_transactions(target=3200)` | Transaction count proportional to day progress | Per-minute |
| `active_alert_count(base=3)` | Alerts that accumulate through the day (base + up to 8) | Per-hour |
| `sentiment_drift(base=72)` | Sentiment inversely correlated with footfall (stressed staff during rush) | Per-hour |
| `rng_for(domain, resolution)` | Deterministic RNG keyed by domain name + time bucket | second / minute / hour / day |
| `new_events_since(last_check, rate)` | Poisson-ish event count scaled by footfall | Per-second |

**Time-of-day progression:**
```
 9:00 AM (open)     → Revenue: ₹0,    Footfall: 15%, Alerts: 3
12:30 PM (lunch)    → Revenue: ₹8L,   Footfall: 85%, Alerts: 5
 3:00 PM (lull)     → Revenue: ₹14L,  Footfall: 40%, Alerts: 7
 7:00 PM (evening)  → Revenue: ₹20L,  Footfall: 100%, Alerts: 9
10:00 PM (close)    → Revenue: ₹24L,  Footfall: 5%,  Alerts: 11
```

#### Jitter Engine (`jitter.py`)

Adds per-request noise so dashboards visibly change on every poll cycle.

| Function | Usage | Effect |
|----------|-------|--------|
| `jitter_value(value, pct)` | Single number | ±pct% variation, preserves int/float type |
| `jitter_dict(data, fields, pct)` | Specific fields in a dict | Only listed fields are jittered |
| `jitter_list_field(items, field, pct)` | One field across a list of dicts | Each item gets independent jitter |
| `jitter_nested(data, pct)` | Entire nested structure | Recursively jitters ALL numbers (use sparingly) |

RNG reseeds every second (`int(time.time())`), so the same endpoint returns slightly different numbers on each call.

**Applied at router level:**
- Dashboard KPIs: `jitter_nested(kpis, 0.02)` — ±2% on all metrics
- Sentiment scores: `jitter_value(score, 0.03)` — ±3% on ratings
- Competitor prices: `jitter_value(price, 0.02-0.03)` — ±2-3% on price signals

---

### Database Schema (SQLite: `demo.db`)

Created automatically on first startup via `csv_importer.py`. All tables are populated from CSV files.

| Table | Source CSV | Records | Purpose |
|-------|-----------|---------|---------|
| `stores` | `data/stores.csv` | 100 | Store locations with coordinates |
| `products` | `data/products.csv` | 2,000 | Product catalog with pricing |
| `promotions` | `data/promotions.csv` | 50 | Promotional campaigns |
| `demand_forecasts` | `data/forecasts/forecast_results.csv` | 150 | 30-day revenue predictions |
| `customer_segments` | `data/customer_intelligence/segment_summary.csv` | 3 | RFM clusters with churn scores |
| `price_elasticity` | `data/pricing_optimization/price_elasticity.csv` + `optimal_discounts.csv` | 2,000 | Elasticity + discount recommendations |
| `promotion_timing` | `data/pricing_optimization/promotion_timing.csv` | 60 | Seasonal promotion windows |
| `alerts` | Seeded by `csv_importer.py` | 5+ | Demo alerts (stockout, overstock, etc.) |
| `customers` | — (schema only) | — | Ready for real customer data |
| `transactions` | — (schema only) | — | Ready for real transaction logs |
| `narrative_signals` | — (schema only) | — | Ready for NLP-extracted signals |
| `simulation_runs` | — (schema only) | — | Ready for Monte Carlo results |

---

### End-to-End Data Flow

```
┌─────────────────────────────────────────────────────────────────────────┐
│  TRAINING PHASE (run once)                                              │
│                                                                         │
│  scripts/generate_data.py ──→ data/products.csv (2,000 products)       │
│                              data/stores.csv (100 stores)               │
│                              data/promotions.csv (50 promos)            │
│                                                                         │
│  scripts/train_forecast.py ──→ data/forecasts/forecast_results.csv     │
│  scripts/customer_intelligence.py ──→ data/customer_intelligence/*.csv │
│  scripts/pricing_optimization.py ──→ data/pricing_optimization/*.csv   │
└──────────────────────────┬──────────────────────────────────────────────┘
                           │ CSV files on disk
                           ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  STARTUP PHASE                                                          │
│                                                                         │
│  csv_importer.py ──→ SQLite (demo.db) ──→ Tables populated from CSV    │
│  data_service.py ──→ @lru_cache ──→ In-memory CSV data ready           │
│  data_generator.py ──→ @lru_cache ──→ Synthetic catalog ready          │
│  action_engine.py ──→ 11 initial action cards generated                │
│  live_engine.py ──→ Empty event buffer (200 slots)                     │
└──────────────────────────┬──────────────────────────────────────────────┘
                           │ Services cached & ready
                           ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  RUNTIME (every API request)                                            │
│                                                                         │
│  sim_clock.py ──→ Revenue, footfall, alerts derived from wall clock    │
│  jitter.py ──→ ±2-3% noise added at router level                      │
│  live_engine.py ──→ Auto-generates 0-3 events per poll                 │
│  action_engine.py ──→ Spawns new card every ~90s (60% probability)     │
│                                                                         │
│  Frontend polls every 3-30s ──→ Data visibly changes on every refresh  │
└─────────────────────────────────────────────────────────────────────────┘
```

### Data Volume Summary

| Category | Volume | Source |
|----------|--------|--------|
| Products | 2,000 SKUs + ~400 variants | CSV + generator |
| Stores | 100 locations across 16 cities | CSV + generator |
| Promotions | 50 campaigns | CSV |
| Forecasts | 150 data points (5 categories × 30 days) | ML pipeline |
| Customer segments | 3 segments covering 100,000 customers | ML pipeline |
| Price elasticities | 2,000 product-level coefficients | ML pipeline |
| Competitor stores | 30 locations (6 brands) | Generator |
| Action cards | 11 initial + auto-spawning | Generator |
| Live events | 200-slot circular buffer (auto-filling) | Generator |
| Sentiment scores | 49 stores × 5 sources | Generator |
| Shelf zones | 15+ zone types × 40 monitored zones | Generator |
| Voice domains | 8 query types with structured responses | Generator |

---

## Real-Time Engine

### How Data Stays Alive (No Database Required)

The system uses a **Simulation Clock** (`backend/app/utils/sim_clock.py`) that derives all dynamic values from wall-clock time:

```
9:00 AM (store opens)     → Revenue: ₹0, Footfall: 15%
12:30 PM (lunch rush)     → Revenue: ₹8L, Footfall: 85%
3:00 PM (afternoon lull)  → Revenue: ₹14L, Footfall: 40%
7:00 PM (evening rush)    → Revenue: ₹20L, Footfall: 100%
10:00 PM (store closes)   → Revenue: ₹24L, Footfall: 5%
```

### Auto-Refresh Schedule

| Screen | Interval | What Changes |
|--------|----------|--------------|
| Dashboard KPIs | 8 sec | Revenue grows, alerts accumulate |
| Dashboard Alerts | 15 sec | Live engine events mixed in |
| Sales Trend | 10 sec | Today's data point grows |
| Action Cards | 10 sec | New cards spawn, approved/rejected update |
| Live Feed | 3 sec | Auto-generated events appear |
| Sentiment Stores | 12 sec | Scores jitter ±3% |
| Competitor Prices | 15 sec | Prices jitter ±2-3% |
| RL Status | 5 sec | Training progress updates |

### Event Auto-Generation

The Live Engine auto-generates events on every poll (no manual clicking needed):
- Rate: ~0.8 events/minute, scaled by footfall multiplier
- Higher activity during lunch and evening rush
- 7 event types with weighted probability:

```
Sale events:        40%
AI Insights:        17%
Sentiment shifts:   10%
Anomaly detections: 10%
Competitor moves:    8%
Stockout warnings:   8%
Weather alerts:      7%
```

### Action Card Spawning

New action cards spawn every ~90 seconds (60% probability per check):
- Types rotate: slow inventory, stockout risk, competitor undercut, weather impact, demand anomaly
- Maximum 15 pending cards at any time
- Tagged with `[NEW]` prefix for visibility

---

## Project Structure

```
retail-brain-main/
├── backend/
│   └── app/
│       ├── main.py                # FastAPI app + 20 router registrations
│       ├── config.py              # Pydantic settings (DB, Redis, API keys)
│       ├── database.py            # SQLAlchemy async engine
│       ├── models/                # 11 ORM models
│       │   ├── store.py           # Store entity
│       │   ├── product.py         # Product entity
│       │   ├── customer.py        # Customer entity
│       │   ├── transaction.py     # Transaction logs
│       │   ├── forecast.py        # Forecast records
│       │   ├── customer_segment.py# RFM segments
│       │   ├── pricing.py         # Pricing data
│       │   ├── promotion.py       # Promotions
│       │   ├── alert.py           # System alerts
│       │   ├── narrative_signal.py# News signals
│       │   └── simulation_run.py  # Simulation results
│       ├── routers/               # 18 API route files
│       │   ├── dashboard.py       # KPIs, alerts, model health
│       │   ├── forecast.py        # Demand forecasts
│       │   ├── customers.py       # Segments, churn, CLV
│       │   ├── pricing.py         # Elasticity, RL, discounts
│       │   ├── narrative.py       # News signals
│       │   ├── simulation.py      # Monte Carlo engine
│       │   ├── emotion.py         # Emotion classification
│       │   ├── advisor.py         # AI chat (Claude API)
│       │   ├── actions.py         # Action cards + approval
│       │   ├── sentiment.py       # Store/product sentiment
│       │   ├── competitor.py      # Competitor intelligence
│       │   ├── shelf.py           # Planogram compliance
│       │   ├── voice.py           # Voice assistant
│       │   ├── retail_data.py     # Dynamic retail hierarchy
│       │   ├── onboarding.py      # Retailer DNA
│       │   ├── demo.py            # Demo story mode
│       │   ├── anomaly.py         # Anomaly features
│       │   ├── live.py            # Live events + WebSocket
│       │   ├── routes.py          # Route optimization
│       │   └── ws.py              # WebSocket endpoints
│       ├── services/              # 12 business logic modules
│       ├── schemas/               # 5 Pydantic schemas
│       └── utils/
│           ├── sim_clock.py       # Wall-clock simulation
│           ├── jitter.py          # Per-request value variation
│           └── csv_importer.py    # CSV → DB import
├── frontend/
│   └── src/
│       ├── App.tsx                # 17 routes + layout
│       ├── main.tsx               # React entry + QueryClient
│       ├── screens/               # 17 screen components
│       │   ├── CommandCenter/     # Dashboard
│       │   ├── ActionCenter/      # Action cards
│       │   ├── Forecasting/       # Demand forecasts
│       │   ├── CustomerIntelligence/
│       │   ├── PricingOptimization/
│       │   ├── NarrativeIntelligence/
│       │   ├── SimulationStudio/
│       │   ├── EmotionalCommerce/
│       │   ├── AIAdvisor/
│       │   ├── SentimentIntel/
│       │   ├── CompetitorMap/
│       │   ├── ShelfVision/
│       │   ├── VoiceAssistant/
│       │   ├── RouteOptimizer/
│       │   ├── RetailerDNA/
│       │   ├── DemoStory/
│       │   └── LiveFeed/
│       ├── components/
│       │   ├── layout/            # Sidebar + Topbar
│       │   ├── charts/            # RouteMap, CompetitorMapView
│       │   └── shared/            # StatCard, ActionCard, ReasoningChain, Skeleton
│       ├── api/
│       │   ├── client.ts          # Axios instance
│       │   └── queries/index.ts   # 60+ TanStack Query hooks
│       └── lib/
│           ├── formatters.ts      # INR currency, percentages
│           └── colors.ts          # Theme constants
├── data/                          # Pipeline outputs (CSV + PNG)
├── scripts/                       # ML training scripts
├── infra/
│   └── docker-compose.yml         # 5-service Docker stack
├── requirements.txt               # Python dependencies
├── Makefile                       # Build commands
└── .env.example                   # Environment template
```

---

## Tech Stack

### Frontend
| Package | Version | Purpose |
|---------|---------|---------|
| React | 18.3.1 | UI library |
| TypeScript | 5.6.2 | Type safety |
| Tailwind CSS | 3.4.17 | Styling (dark theme) |
| Vite | 6.0.5 | Build tool (:5173) |
| TanStack Query | 5.62.0 | Data fetching + auto-polling |
| React Router | 6.28.0 | Client-side routing |
| Recharts | 2.15.0 | Charts & graphs |
| Framer Motion | 11.15.0 | Animations |
| Leaflet | 1.9.4 | Maps (with react-leaflet 4.2.1) |
| lucide-react | 0.468.0 | Icons |
| Zustand | 5.0.2 | State management |
| Axios | 1.7.9 | HTTP client |

### Backend
| Package | Version | Purpose |
|---------|---------|---------|
| FastAPI | 0.115.6 | Async web framework |
| Uvicorn | 0.34.0 | ASGI server |
| Pydantic | 2.10.4 | Data validation |
| SQLAlchemy | 2.0.36 | ORM (async) |
| aiosqlite | 0.20.0 | SQLite async driver |
| asyncpg | 0.30.0 | PostgreSQL driver |
| Redis | 5.2.1 | Cache & queue |
| Celery | 5.4.0 | Background jobs |
| httpx | 0.28.1 | Async HTTP client |

### ML & Data Science
| Package | Purpose |
|---------|---------|
| scikit-learn 1.6.1 | K-Means, Random Forest, Isolation Forest |
| pandas 2.2.3 | Data manipulation |
| numpy 1.26.4 | Numerical computing |
| statsmodels 0.14.4 | Statistical modeling |
| spaCy 3.8.4 | NLP |
| Anthropic 0.42.0 | Claude API (AI Advisor) |

---

## Design System

Dark premium intelligence OS aesthetic — designed to feel like a command center, not a business dashboard.

### Color Palette

| Color | Hex | Usage |
|-------|-----|-------|
| Background | `#07080D` | Page background |
| Surface 1 | `#0D0F18` | Sidebar, cards |
| Surface 2 | `#121520` | Input fields, nested cards |
| Surface 3 | `#181C2A` | Hover states |
| Amber | `#F5A623` | AI primary, active states, highlights |
| Cyan | `#00D4FF` | Live data, real-time indicators |
| Coral | `#FF5F5F` | Alerts, critical, errors |
| Green | `#00E5A0` | Positive metrics, approvals |
| Purple | `#9B6FFF` | Emotion, voice, special features |

### Typography

| Font | Usage |
|------|-------|
| **Syne** | Headings, page titles |
| **Azeret Mono** | Data values, metrics, timestamps |
| **Plus Jakarta Sans** | Body text, descriptions |

### Component Patterns

- **StatCard** — KPI display with label, value, icon, and color accent
- **ActionCard** — Expandable card with reasoning chain toggle, impact metrics, approve/reject
- **ReasoningChain** — Step-by-step numbered visualization with vertical connector line
- **Severity colors** — Critical (coral), Warning (amber), Info (cyan), Low (green)

---

## Configuration

### Environment Variables

Copy `.env.example` to `.env.local`:

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `DATABASE_URL` | No | `sqlite+aiosqlite:///./demo.db` | Database connection |
| `ANTHROPIC_API_KEY` | For AI Advisor only | — | Claude API key |
| `NEWS_API_KEY` | For Narrative Intel only | — | NewsAPI.org key |
| `REDIS_URL` | For Docker mode | `redis://localhost:6379/0` | Redis connection |
| `ENVIRONMENT` | No | `development` | development / production |
| `DEBUG` | No | `true` | Debug mode |
| `DATA_DIR` | No | `./data` | Pipeline data directory |

### Vite Proxy Config

The frontend proxies API calls to the backend:

```typescript
// vite.config.ts
server: {
  port: 5173,
  proxy: {
    '/api': 'http://localhost:8000',
    '/ws': { target: 'ws://localhost:8000', ws: true },
  }
}
```

---

## Key Innovations

### 1. Autonomous Action Engine
Every recommendation comes with a 4-step reasoning chain. The AI never executes without human approval. Each card shows observations → logic → data points → conclusion, making every decision auditable and trustworthy.

### 2. Time-Aware Simulation
Revenue doesn't just show a number — it grows through the day on an S-curve following real retail footfall patterns (lunch rush at 12:30, evening peak at 7PM). No database needed.

### 3. Voice-First Design
Real browser speech recognition (not simulated). Speak a question, see structured data, hear the response spoken back. 8 retail-specific query domains with suggested follow-ups.

### 4. Live Data Injection
Events auto-generate based on elapsed time scaled by footfall. Inject pre-built scenarios (competitor flash sale, monsoon impact) to see the system react in real-time. Custom events can be injected manually.

### 5. Explainable Everything
Every ML model exposes its reasoning: feature importance for churn, elasticity coefficients for pricing, confidence intervals for forecasts, SHAP-like data points for every action card.

### 6. Indian Retail Specificity
50 stores across 16 Indian cities (Mumbai, Pune, Delhi, Bangalore, Chennai, Hyderabad, Kolkata, Jaipur, etc.). INR pricing. Indian product catalog (Aashirvaad Atta, Banarasi Saree, Tata Gold Tea). Seasonal scenarios (Holi, monsoon, Diwali). Indian competitor brands (Reliance Trends, Shoppers Stop, Westside).

### 7. Zero-Infrastructure Demo
Works entirely with SQLite + synthetic data. No PostgreSQL, no Redis, no API keys required. Every screen is fully functional from `pip install` to `npm run dev`.

---

## Make Commands

```bash
make setup              # Install all dependencies
make dev                # Start full Docker stack
make dev-local          # Start backend + frontend locally
make dev-backend        # Start FastAPI (port 8000)
make dev-frontend       # Start Vite (port 5173)
make seed               # Generate synthetic data
make train-forecast     # Train NBEATSx model
make run-ci             # Train customer intelligence
make run-pricing        # Train pricing optimization
make import-db          # CSV → PostgreSQL import
make test               # Run pytest suite
make build              # Build Docker images
make deploy             # Deploy to AWS CDK
make clean              # Clean up containers
```

---

*Built for the Retail AI Hackathon — Retail Brain OS transforms static retail data into a living, breathing intelligence system.*
