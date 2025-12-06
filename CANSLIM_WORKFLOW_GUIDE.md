# CANSLIM Stock Screener - Complete Workflow Guide

## 📊 Visual Workflow Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    CANSLIM STOCK SCREENER WORKFLOW                         │
└─────────────────────────────────────────────────────────────────────────────┘

01_DATA_SETUP.ipynb
┌──────────────────┐
│ 🌍 UNIVERSE      │     INPUT: Schwab API + Fallback Lists
│ BUILDING         │  ─────────────────────────────────────────┐
│                  │                                           │
│ • Schwab API     │                                           ▼
│ • Market Movers  │                              ┌─────────────────────┐
│ • 500+ Stocks    │                              │ 📁 canslim_data.pkl │
│ • YFinance Data  │                              │ 📁 canslim_raw_data │
└──────────────────┘                              └─────────────────────┘
         │                                                    │
         ▼                                                    │
                                                             │
02_SCREENING.ipynb                                           │
┌──────────────────┐                                         │
│ 🎯 CANSLIM       │     C-A-N-S-L-I SCORING                │
│ FUNDAMENTALS     │  ◄──────────────────────────────────────┘
│                  │
│ C: EPS Growth    │     ┌─────────────────────────────┐
│ A: Annual Growth │ ──► │ 📁 canslim_rankings.csv    │
│ N: New Highs     │     │ • Individual scores        │
│ S: Shares Out    │     │ • Composite rankings       │
│ L: Leadership    │     │ • Relative strength        │
│ I: Institutions  │     └─────────────────────────────┘
└──────────────────┘                │
         │                          │
         ▼                          │
                                   │
03_CHART_ANALYSIS.ipynb            │
┌──────────────────┐                │
│ 📈 TECHNICAL     │                │
│ PATTERNS         │ ◄──────────────┘
│                  │
│ • Cup & Handle   │     ┌─────────────────────────────┐
│ • Double Bottom  │ ──► │ 📁 canslim_chart_analysis.csv│
│ • Flat Base      │     │ • Pattern detection        │
│ • Breakouts      │     │ • Breakout status          │
│ • Volume         │     │ • Volume analysis          │
└──────────────────┘     └─────────────────────────────┘
         │                          │
         ▼                          │
                                   │
04_MARKET_DIRECTION.ipynb          │
┌──────────────────┐                │
│ 🏛️ MARKET        │                │
│ HEALTH (M)       │                │
│                  │                │
│ • SPY/QQQ/IWM    │     ┌─────────────────────────────┐
│ • Distribution   │ ──► │ 📁 canslim_market_score.csv│
│ • Moving Avgs    │     │ 📁 market_analysis.json    │
│ • Market Score   │     │ • Overall market health    │
└──────────────────┘     │ • Index analysis           │
         │                └─────────────────────────────┘
         ▼                          │
                                   │
05_DASHBOARD.ipynb                 │
┌──────────────────┐                │
│ 📋 FINAL         │                │
│ DASHBOARD        │ ◄──────────────┘
│                  │ ◄──────────────┘
│ • Combine All    │ ◄──────────────┘
│ • Watchlist      │ ◄──────────────┘
│ • Stock Cards    │
│ • Position Size  │     ┌─────────────────────────────┐
└──────────────────┘ ──► │ 📁 canslim_watchlist_YYYYMMDD│
         │                │ • Final ranked list        │
         ▼                │ • 68 candidates found      │
                          └─────────────────────────────┘
06_WATCHLIST_GENERATOR.ipynb
┌──────────────────┐
│ 🎯 ACTIONABLE    │     TIER CLASSIFICATION
│ TIERS            │  ─────────────────────────────────────────┐
│                  │                                           │
│ TIER 1: Buy Now  │     ┌─────────────────────────────┐      │
│ TIER 2: On Deck  │ ──► │ 📁 canslim_tier1_buys.csv  │      │
│ WATCH: Later     │     │ 📁 canslim_final_watchlist  │      │
│ AVOID: Pass      │     │ 📁 canslim_summary.txt      │      │
└──────────────────┘     └─────────────────────────────┘      │
                                                              │
                          ┌─────────────────────────────┐      │
                          │ 📊 POSITION SIZING          │ ◄────┘
                          │ • O'Neil's 7% stop rule     │
                          │ • Risk-based allocation     │
                          │ • Entry/Stop/Target prices  │
                          └─────────────────────────────┘
```

## 🔄 Step-by-Step Walkthrough

### 📁 **Notebook 01: Data Setup & Universe Building**

**Purpose**: Build comprehensive stock universe and fetch raw data

**Key Functions**:
```python
get_schwab_client()           # Initialize Schwab API
get_large_cap_universe()      # Multiple search strategies
get_comprehensive_universe()  # 500+ stocks fallback
fetch_stock_data()           # YFinance data collection
```

**Outputs**:
- `canslim_data.pkl` - Raw stock data dictionary
- `canslim_raw_data.pkl` - Processed stock data
- Universe of 500+ liquid stocks across all sectors

**What it does**:
1. 🔌 Connects to Schwab API (with robust fallbacks)
2. 📊 Uses multiple strategies to find stocks:
   - Market movers (S&P 500, NASDAQ)
   - Regex pattern search (A*, B*, C*...)  
   - Sector description search
   - Curated major stock lists
3. 💾 Fetches 2 years of price/volume data via YFinance
4. 🏗️ Builds comprehensive data foundation

---

### 🎯 **Notebook 02: CANSLIM Fundamentals Scoring**

**Purpose**: Score stocks on William O'Neil's CANSLIM criteria

**Key Functions**:
```python
calculate_canslim_score()     # Individual CANSLIM components
calculate_relative_strength() # 12-month performance ranking
extract_canslim_metrics()     # Parse fundamental data
```

**CANSLIM Components**:
- **C** (Current EPS): Quarterly earnings growth 20-50%+
- **A** (Annual EPS): 5-year average growth ~24%+  
- **N** (New Highs): Distance from 52-week highs
- **S** (Shares): <25M shares outstanding preferred
- **L** (Leader): Relative strength >80
- **I** (Institutional): 20-60% ownership sweet spot

**Outputs**:
- `canslim_rankings.csv` - Individual scores + composite rankings
- `canslim_metrics.csv` - Raw fundamental metrics

**Scoring Logic**:
```
Final Score = (C×1.5 + A×1.0 + N×1.2 + S×0.8 + L×1.5 + I×0.8) / 7.8
```

---

### 📈 **Notebook 03: Technical Chart Analysis**

**Purpose**: Identify O'Neil's cup-and-handle patterns and breakouts

**Key Functions**:
```python
detect_cup_and_handle()      # Classic O'Neil pattern
detect_double_bottom()       # V-shaped recovery
detect_flat_base()          # Tight sideways consolidation
analyze_breakout_status()   # Current technical setup
```

**Pattern Detection**:
- **Cup & Handle**: 20%+ decline → recovery → handle → breakout
- **Double Bottom**: Two equal lows with 10%+ recovery
- **Flat Base**: <25% volatility, tight consolidation
- **Volume Analysis**: Accumulation vs. distribution

**Outputs**:
- `canslim_chart_analysis.csv` - Pattern detection + breakout status
- Breakout prices and volume confirmation

**Technical States**:
- `BREAKOUT` 🚀 - Just broke above resistance
- `WEAK_BREAKOUT` ⚡ - Breakout on low volume  
- `BUILDING_BASE` 📊 - Consolidating near highs
- `EXTENDED` ⚠️ - Too far from base (>10%)

---

### 🏛️ **Notebook 04: Market Direction Analysis**

**Purpose**: Assess overall market health (the "M" in CANSLIM)

**Key Functions**:
```python
get_market_data()            # SPY, QQQ, IWM, DIA data
analyze_market_direction()   # Moving averages, momentum
calculate_market_score()     # Weighted composite score
```

**Market Indicators**:
- Moving averages (20-day, 50-day)
- Volume vs. average ratios
- Price momentum (5-day, 20-day)
- Distribution day tracking

**Outputs**:
- `canslim_market_score.csv` - Composite market health score
- `market_analysis.json` - Detailed index analysis

**Market Score Interpretation**:
- **75-100**: 🟢 Strong Bull Market - Aggressive buying
- **60-75**: 🔵 Uptrend - Selective buying  
- **40-60**: 🟡 Neutral - Cautious approach
- **25-40**: 🟠 Weak - Defensive posture
- **0-25**: 🔴 Bear Market - Preserve capital

---

### 📋 **Notebook 05: Comprehensive Dashboard**

**Purpose**: Combine all analysis into actionable dashboard

**Key Functions**:
```python
display_market_status()      # Visual market health display
create_watchlist()           # Filter by minimum scores
display_stock_card()         # Detailed stock analysis
calculate_position()         # O'Neil's 7% stop-loss rule
```

**Integration Process**:
1. 🔄 Merges rankings + chart analysis + market score
2. 🎯 Recalculates final scores with market weighting
3. 📊 Creates tiered watchlist (score ≥60)
4. 💰 Position sizing based on portfolio risk

**Outputs**:
- `canslim_watchlist_YYYYMMDD.csv` - Daily watchlist export
- Visual HTML stock cards with full analysis
- Position sizing recommendations

**Example Results** (from actual run):
- **330 stocks analyzed**
- **68 passed minimum criteria** (score ≥60)
- **Market Score: 75/100** (Strong Bull Market)

---

### 🎯 **Notebook 06: Actionable Tier System**

**Purpose**: Classify stocks into actionable tiers with trade planning

**Key Functions**:
```python
calculate_buy_score()        # Technical setup + fundamentals
classify_tier()              # TIER 1/2/WATCH/AVOID
calculate_trade_levels()     # Entry/Stop/Target prices
calculate_position_size()    # Risk-based allocation
```

**Tier Classification**:
- **TIER 1** (12 stocks): Ready to buy - high score + good setup
- **TIER 2** (48 stocks): Strong fundamentals, needs better entry  
- **WATCH LATER** (208 stocks): Good potential, wrong timing
- **AVOID** (62 stocks): Failed criteria

**Buy Score Formula**:
```
Buy Score = (CANSLIM Score × 60%) + (Technical Setup × 30%) + (Market × 10%)
```

**Risk Management**:
- 7% stop-loss rule (no exceptions)
- 2% portfolio risk per trade
- 3:1 minimum reward/risk ratio
- Position sizing based on stop distance

**Final Outputs**:
- `canslim_tier1_buys.csv` - Immediate buy candidates
- `canslim_final_watchlist.csv` - Complete analysis
- `canslim_summary.txt` - Text report

---

## 📊 **Example Results Overview**

### Top Tier 1 Picks (Actual Results):
1. **FIVE** - Score 89, Double Bottom, Breakout ✅
2. **MU** - Score 81, High RS (97), Technology 
3. **AVGO** - Score 80, Weak Breakout, Semiconductor
4. **NEM** - Score 79, Building Base, Materials
5. **GILD** - Score 75, Flat Base, Healthcare

### Position Sizing Example ($6,000 portfolio):
- **FIVE**: 9 shares @ $173.20 = $1,559 (26% position)
- **Stop Loss**: $161.08 (-7%)  
- **Target**: $209.57 (+21%)
- **Risk**: $109 (1.8% of portfolio)

## 🔑 **Key O'Neil Principles Implemented**

1. **Never lose more than 7%** - Automatic stop-loss calculation
2. **Buy leaders, not laggards** - Relative strength >80 requirement  
3. **3 out of 4 stocks follow market** - Market direction heavily weighted
4. **Cut losses fast, let winners run** - Mechanical risk management
5. **Buy breakouts on volume** - Technical confirmation required
6. **New highs, not new lows** - "N" component favors stocks near highs

## 🚀 **Running the Complete System**

```bash
# Sequential execution (recommended):
1. Run 01_canslim_data_setup.ipynb     # Build universe & fetch data
2. Run 02_canslim_screening.ipynb      # Score CANSLIM fundamentals  
3. Run 03_chart_analysis.ipynb         # Detect patterns & breakouts
4. Run 04_market_direction.ipynb       # Assess market health
5. Run 05_canslim_dashboard.ipynb      # Generate comprehensive view
6. Run 06_watchlist_generator.ipynb    # Create actionable tiers
```

Each notebook builds on the previous one's output files, creating a complete systematic approach to O'Neil's CANSLIM methodology with modern data sources and automated analysis.