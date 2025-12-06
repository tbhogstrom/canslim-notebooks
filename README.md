# CANSLIM Stock Screener

A systematic implementation of William O'Neil's CANSLIM methodology for identifying high-growth stock opportunities.

## 🎯 Overview

This project implements the famous CANSLIM stock selection system from "Market Wizards" using modern data sources and automated analysis. It screens 500+ stocks across all major sectors to identify the best growth opportunities with proper risk management.

## 🚀 What It Does

- **Analyzes 500+ stocks** using Schwab API and YFinance data
- **Scores each stock** on O'Neil's CANSLIM criteria (C-A-N-S-L-I-M)
- **Detects chart patterns** (cup-and-handle, double bottom, flat base)
- **Assesses market timing** (the "M" in CANSLIM)
- **Generates actionable watchlists** with entry/stop/target prices
- **Calculates position sizing** based on O'Neil's 7% stop-loss rule

## 📊 CANSLIM Components

- **C** - Current quarterly EPS up 20-50%+ YoY
- **A** - Annual earnings growth averaging 24%+ over 5 years
- **N** - New products, management, or price highs  
- **S** - Shares outstanding <25M preferred
- **L** - Leader with relative strength >80
- **I** - Institutional sponsorship (20-60% ownership)
- **M** - Market in confirmed uptrend

## 🔄 Workflow

```
01_Data_Setup → 02_Screening → 03_Chart_Analysis → 04_Market_Direction → 05_Dashboard → 06_Watchlist
     ↓              ↓               ↓                    ↓                ↓             ↓
Universe        CANSLIM         Technical           Market           Combined      Actionable
Building        Scoring         Patterns            Health           Analysis        Tiers
```

## 📁 Notebook Structure

1. **01_canslim_data_setup.ipynb** - Build stock universe and fetch data
2. **02_canslim_screening.ipynb** - Score stocks on CANSLIM fundamentals
3. **03_chart_analysis.ipynb** - Detect O'Neil's chart patterns
4. **04_market_direction.ipynb** - Analyze market health (SPY, QQQ, IWM)
5. **05_canslim_dashboard.ipynb** - Comprehensive results dashboard
6. **06_watchlist_generator.ipynb** - Generate tiered watchlists

## 🎯 Sample Results

From recent analysis:
- **330 stocks analyzed**
- **68 passed minimum criteria** (score ≥60)
- **12 Tier 1 "ready to buy"** candidates
- **Market Score: 75/100** (Strong Bull Market)
- **Top pick: FIVE** (Score 89) with double bottom breakout

## 🛠️ Requirements

```bash
pip install pandas numpy yfinance matplotlib schwab-py python-dotenv tqdm
```

## 🔧 Setup

1. **Schwab API Setup** (Optional - has fallback data):
   - Get Schwab Developer API credentials
   - Set environment variables: `SCHWAB_API_KEY`, `SCHWAB_API_SECRET`, `SCHWAB_CALLBACK_URL`

2. **Run Notebooks Sequentially**:
   - Execute notebooks 01-06 in order
   - Each builds on the previous notebook's outputs

## 📈 Key Features

### Risk Management
- **7% stop-loss rule** (O'Neil's fundamental principle)
- **Position sizing** based on portfolio risk
- **3:1 minimum reward/risk ratio**

### Pattern Recognition
- **Cup and Handle** detection
- **Double Bottom** identification
- **Flat Base** recognition
- **Breakout confirmation** with volume

### Market Timing
- **Multi-index analysis** (SPY, QQQ, IWM, DIA)
- **Distribution day tracking**
- **Market health scoring** (0-100)

## 🎯 Output Files

- `canslim_tier1_buys.csv` - Immediate buy candidates
- `canslim_watchlist_YYYYMMDD.csv` - Complete daily watchlist
- `canslim_summary.txt` - Analysis summary report

## 📚 Based On

This implementation follows the methodology from:
- **"Market Wizards"** by Jack Schwager (William O'Neil interview)
- **"How to Make Money in Stocks"** by William O'Neil
- **"Cup with Handle"** pattern recognition techniques

## ⚠️ Disclaimer

This tool is for educational and research purposes. All trading involves risk of loss. Past performance does not guarantee future results. Always do your own research and consider consulting a financial advisor.

## 🔑 Key O'Neil Rules Implemented

- Cut losses at 7% - NO EXCEPTIONS
- Buy breakouts on 50%+ volume surge  
- Don't buy extended stocks (>10% from base)
- 3 out of 4 stocks follow market direction
- Buy leaders, not laggards
- Let winners run, cut losers fast

---

*"The whole secret to winning big in the stock market is not to be right all the time, but to lose the least amount possible when you're wrong."* - William O'Neil