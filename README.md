# Eternity AI — Institutional Full-Stack Trading Intelligence Platform

Eternity AI is a full-stack institutional trading analytics and market intelligence web application featuring an L2-regularized Python Machine Learning signal engine, ML next-word search autocomplete, Binance Pro order-book terminal, CoinMarketCap Pulse & Heatmap, Strategy Backtester, Position Risk & Smart Alerts, dual-layer PHP + Node.js WAF security, and Vercel serverless deployment support.

---

## Key Features

### AI & Quantitative Trading Suite
- **AI Trading Agent (`switchView('ai-agent')`)**: Real-time bullish/bearish market pulse, live asset signals, 2027–2030 secular demand forecasts (`NVDA`, `TATAMOTORS.BO`, `RELIANCE.BO`, `INFY.BO`), and macro catalyst tracking.
- **ML Predictive Engine (`ml_engine/train_trading_agent.py`)**: Pure `numpy`/`pandas` L2-regularized classifier (`Eternity-AI-ML-v4.2`, `lambda = 0.06`, 13 technical/momentum features) evaluated on 1,058 test samples with `66.67%` high-conviction win accuracy (`270` high-conviction trades) and a `0.0072` train/validation loss gap (no overfitting or underfitting).
- **ML Search Autocomplete (`js/ml_search_predictor.js`, `ml_engine/train_search_predictor.py`)**: N-gram Markov next-word prediction and fuzzy ticker matching across stocks, indices, and crypto with keyboard navigation (`ArrowUp`/`ArrowDown`/`Enter`/`Escape`).
- **Binance Pro Terminal (`switchView('binance-pro')`)**: Interactive order-book depth ladder, live trade tape ticks, `1x–50x` leverage slider, order execution bench, and position tracking.
- **CMC Pulse & Heatmap (`switchView('cmc-pulse')`)**: Crypto Fear & Greed Index gauge, global asset dominance bar, multi-currency swap calculator (`INR`, `USD`, `EUR`, `BTC`, `ETH`, `SOL`, `USDT`), and trending market depth links.
- **Odds-Breaker Demo (`switchView('odds-demo')`)**: Interactive Chart.js capital compounding simulator comparing discretionary retail results against systematic AI Confluence execution.

### Professional Post-Launchpad Modules & Tools
- **Strategy Backtester (`switchView('backtester')`)**: Quantitative historical simulator (`POST /api/backtest/run`) plotting AI Strategy equity curves against Buy & Hold benchmarks with Win Rate, Sharpe Ratio, Profit Factor, Max Drawdown, and an audit trade log.
- **Risk Engine & Smart Alerts (`switchView('risk-alerts')`)**: Real-time institutional position sizing calculator (Risk %, ATR/Stop-Loss, Risk:Reward) plus persistent price/RSI alert creation and toggling (`GET/POST /api/alerts`, `POST /api/alerts/toggle`).
- **Contact & Trading Insights (`switchView('contact')`)**: WAF-protected analyst consultation form (`POST /api/contact/submit`, `GET /api/contact/inquiries`) issuing confirmation tickets (`ETN-...`) and instant market-specific preliminary AI insights.
- **AI Trading Tools Assistant (`switchView('tools-ai')`)**: Reference guide covering 16 AI tools, technical indicators (RSI, MACD, Bollinger Bands, EMA 9/21/50/200, Stochastic, ATR, VPVR, Fibonacci, MTF, SVM), and security layers with "When to Use", 5-line explanations, and confluence rules.
- **Global News & PDF Reports (`switchView('news')`, `js/features.js`)**: Filterable market, tech, and fintech news cards with bespoke SVG stock/marketing visuals, Chart.js sparklines, and multi-page vector PDF report export via `jsPDF`.
- **Backend Developer Profile (`switchView('developer')`)**: Customizable developer identity card (`localStorage`-persisted), system architecture overview, tech stack breakdown, and development timeline.

---

## Enterprise Security (WAF Defense)
Implemented in both [`api/security_middleware.php`](api/security_middleware.php) and [`server.js`](server.js):
- **Attack Interception**: Blocks SQL Injection (SQLi), Cross-Site Scripting (XSS), Path Traversal, Remote Code Execution (RCE), and automated vulnerability scanners (`sqlmap`, `nikto`, `acunetix`, `nmap`, etc.).
- **DDoS Protection**: Token-bucket rate limiter (`180` requests/min per client IP).
- **Security Headers**: `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `X-XSS-Protection: 1; mode=block`, `Referrer-Policy: strict-origin-when-cross-origin`, and edge cache headers configured across Node.js, PHP, and [`vercel.json`](vercel.json).

---

## Architecture & Project Structure

```text
Eternity-AI/
├── index.html                        # Main 3-column trading UI shell & scrollable sidebar
├── css/
│   └── eternity_v2.css               # Dark aurora glassmorphism theme & sidebar scrollbar
├── js/
│   ├── app.js                        # Views, charts, backtester, alerts, contact, dev profile
│   ├── features.js                   # Support chat & multi-page jsPDF visual report export
│   └── ml_search_predictor.js        # N-gram Markov next-word stock search autocomplete
├── api/
│   ├── index.js                      # Vercel serverless adapter wrapping server.js handlers
│   ├── index.php                     # Full-stack PHP REST API router (deployment parity)
│   ├── security_middleware.php       # PHP WAF security & token-bucket rate limiter
│   ├── model_data.json               # Trained trading signals, metrics & multi-year forecasts
│   └── search_prediction_model.json  # Trained N-gram search autocomplete dataset
├── ml_engine/
│   ├── train_trading_agent.py        # L2-regularized ML trainer & evaluator
│   └── train_search_predictor.py     # Financial search N-gram model trainer
├── server.js                         # Zero-dependency Node.js full-stack server & WAF gateway
├── test_suite.js / run_full_test.js  # Automated API, ML, Search & WAF test suite
└── vercel.json                       # Vercel rewrites (/api/* -> /api/index.js) & security headers
```

---

## API Endpoints

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/api/health` | Cluster health, ML sync status & WAF status |
| `GET` | `/api/trade-agent/signals` | Live bullish/bearish asset signals & accuracy metrics |
| `GET` | `/api/trade-agent/forecasts` | Multi-year demand forecasts (2027–2030) |
| `GET` | `/api/trade-agent/upcoming-events` | Central bank, earnings & macro catalyst calendar |
| `GET` | `/api/news` | Global equity, tech, strategy & marketing articles |
| `POST` | `/api/support-agent/chat` | AI diagnostic & difficulty resolution assistant |
| `GET` | `/api/demo/simulation` | Odds-Breaker vs retail benchmark metrics |
| `GET` | `/api/search/predict?q=...` | ML ticker matching & next-word query prediction |
| `POST` | `/api/backtest/run` | Quantitative strategy backtest simulation |
| `GET/POST` | `/api/alerts`, `/api/alerts/toggle` | Persistent watchlist price/indicator alerts |
| `POST/GET` | `/api/contact/submit`, `/api/contact/inquiries` | Trading insights contact desk & preliminary insight |

---

## Getting Started Locally

### Prerequisites
- **Node.js** (v18+ recommended; tested on v26)
- **Python 3** with `numpy` and `pandas` *(optional, only needed to re-train ML weights)*

### 1. Run the Full-Stack Node.js Server
```bash
node server.js
```
Open **`http://localhost:8080`** in your browser.

### 2. Run Automated Tests (API, ML & WAF Verification)
```bash
node run_full_test.js
```

### 3. Re-Train Python ML Models *(Optional)*
```bash
python ml_engine/train_trading_agent.py
python ml_engine/train_search_predictor.py
```

---

## Deploying to Vercel

This repository is pre-configured for **Vercel** via [`vercel.json`](vercel.json) and [`api/index.js`](api/index.js):
- Static assets (`index.html`, `css/`, `js/`) are served directly at `/`.
- All `/api/*` requests rewrite cleanly to `/api/index.js`, enforcing WAF security and serving JSON models (`api/*.json`) with automatic `/tmp` persistence fallback on read-only serverless filesystems.

Deploy with the Vercel CLI:
```bash
npx vercel login
npx vercel --prod
```
*(Or import `drxzx7/Eternity-AI` in the Vercel Dashboard for automatic deployments on every push to `main`.)*
