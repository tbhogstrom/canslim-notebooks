import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime, timedelta

# Sample a few stocks for quick debugging
test_symbols = ['NVDA', 'TSLA', 'AAPL', 'MSFT', 'META']
end_date = datetime.now()
start_date = end_date - timedelta(days=400)

print("=== CANSLIM BACKTEST DEBUGGING ===")
print(f"Testing {len(test_symbols)} stocks for signal generation...")

# Download sample data
historical_data = {}
for symbol in test_symbols:
    try:
        ticker = yf.Ticker(symbol)
        hist = ticker.history(start=start_date, end=end_date)
        if len(hist) > 252:
            historical_data[symbol] = hist
            print(f"✓ {symbol}: {len(hist)} days")
    except:
        pass

def calculate_simple_canslim_score(data, symbol, date):
    """Simplified CANSLIM scoring for debugging."""
    try:
        hist = data[symbol]
        current_idx = hist.index.get_indexer([date], method='nearest')[0]
        
        if current_idx < 252:
            return 0
            
        current_price = hist['Close'].iloc[current_idx]
        
        # L - Leadership (annual return)
        price_252_ago = hist['Close'].iloc[current_idx - 252] if current_idx >= 252 else hist['Close'].iloc[0]
        annual_return = (current_price / price_252_ago - 1) * 100
        
        # N - New Highs
        high_52w = hist['High'].iloc[max(0, current_idx-252):current_idx+1].max()
        pct_from_high = (current_price / high_52w - 1) * 100
        
        # Momentum
        price_20_ago = hist['Close'].iloc[max(0, current_idx - 20)]
        momentum_20d = (current_price / price_20_ago - 1) * 100
        
        # Volume
        avg_volume = hist['Volume'].iloc[max(0, current_idx-20):current_idx+1].mean()
        recent_volume = hist['Volume'].iloc[current_idx]
        volume_ratio = recent_volume / avg_volume if avg_volume > 0 else 1
        
        # Calculate score
        score = 50
        
        if annual_return > 50:
            score += 25
        elif annual_return > 25:
            score += 15
        elif annual_return > 10:
            score += 10
        elif annual_return < -10:
            score -= 15
            
        if pct_from_high > -5:
            score += 15
        elif pct_from_high > -10:
            score += 10
        elif pct_from_high < -25:
            score -= 10
            
        if momentum_20d > 10:
            score += 10
        elif momentum_20d < -10:
            score -= 10
            
        if volume_ratio > 1.5 and momentum_20d > 5:
            score += 10
        elif volume_ratio < 0.8:
            score -= 5
            
        return max(0, min(100, score))
        
    except Exception as e:
        return 0

def detect_breakout(data, symbol, date):
    """Detect breakout patterns."""
    try:
        hist = data[symbol]
        current_idx = hist.index.get_indexer([date], method='nearest')[0]
        
        if current_idx < 50:
            return False, None
            
        current_price = hist['Close'].iloc[current_idx]
        
        # Find consolidation high
        lookback_start = max(0, current_idx - 50)
        lookback_end = max(0, current_idx - 5)
        
        if lookback_end <= lookback_start:
            return False, None
            
        consolidation_high = hist['High'].iloc[lookback_start:lookback_end].max()
        
        # Check breakout
        is_breakout = current_price > consolidation_high * 1.01
        
        # Volume confirmation
        avg_volume = hist['Volume'].iloc[max(0, current_idx-20):current_idx].mean()
        current_volume = hist['Volume'].iloc[current_idx]
        volume_surge = current_volume > avg_volume * 1.5
        
        return is_breakout and volume_surge, consolidation_high
        
    except:
        return False, None

# Test scoring on recent dates
test_dates = pd.bdate_range(end=end_date, periods=5)[::-1]  # Last 5 trading days

print(f"\n=== SCORING ANALYSIS ===")
print(f"Testing on dates: {[d.strftime('%Y-%m-%d') for d in test_dates]}")

all_scores = []
high_scores = []
breakout_signals = []

for date in test_dates:
    print(f"\n📅 {date.strftime('%Y-%m-%d')}:")
    daily_scores = []
    
    for symbol in historical_data.keys():
        score = calculate_simple_canslim_score(historical_data, symbol, date)
        is_breakout, resistance = detect_breakout(historical_data, symbol, date)
        
        daily_scores.append((symbol, score, is_breakout))
        all_scores.append(score)
        
        if score >= 60:
            high_scores.append((symbol, score, is_breakout))
            print(f"  {symbol}: Score {score:.0f}, Breakout: {is_breakout}")
            
        if score >= 60 and is_breakout:
            breakout_signals.append((symbol, score, date))

print(f"\n=== SUMMARY STATISTICS ===")
print(f"Total scores calculated: {len(all_scores)}")
print(f"Average score: {np.mean(all_scores):.1f}")
print(f"Score distribution:")
print(f"  0-30: {len([s for s in all_scores if s <= 30])}")
print(f"  30-50: {len([s for s in all_scores if 30 < s <= 50])}")
print(f"  50-70: {len([s for s in all_scores if 50 < s <= 70])}")
print(f"  70-90: {len([s for s in all_scores if 70 < s <= 90])}")
print(f"  90-100: {len([s for s in all_scores if s > 90])}")

print(f"\nHigh scores (≥60): {len(high_scores)}")
print(f"Breakout signals: {len(breakout_signals)}")

if breakout_signals:
    print(f"\n🚀 BREAKOUT SIGNALS FOUND:")
    for symbol, score, date in breakout_signals:
        print(f"  {date.strftime('%m/%d')}: {symbol} (Score: {score:.0f})")
else:
    print(f"\n⚠️ No breakout signals found with current criteria")

print(f"\n=== RECOMMENDATIONS ===")
if len(breakout_signals) == 0:
    print("🔧 To generate trades, consider:")
    print("  • Lowering score threshold from 60 to 50")
    print("  • Reducing breakout confirmation requirements")
    print("  • Expanding stock universe")
    print("  • Adjusting volume surge threshold")