import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime, timedelta
import pytz

# Test the fixed scoring
symbol = 'NVDA'
end_date = datetime.now()
start_date = end_date - timedelta(days=400)

print(f"=== TESTING FIXED SCORING FOR {symbol} ===")

# Download data
ticker = yf.Ticker(symbol)
hist = ticker.history(start=start_date, end=end_date)
print(f"Data downloaded: {len(hist)} days")
print(f"Index timezone: {hist.index.tz}")

def calculate_simple_canslim_score_fixed(hist, test_date):
    """Fixed CANSLIM scoring with proper timezone handling."""
    try:
        # Convert test_date to match the data's timezone
        if hist.index.tz is not None:
            if isinstance(test_date, str):
                test_date = pd.to_datetime(test_date)
            if test_date.tz is None:
                test_date = test_date.tz_localize(hist.index.tz)
            else:
                test_date = test_date.tz_convert(hist.index.tz)
        
        current_idx = hist.index.get_indexer([test_date], method='nearest')[0]
        
        if current_idx < 252:
            return 0, f"Not enough data: {current_idx} < 252"
            
        current_price = hist['Close'].iloc[current_idx]
        
        # L - Leadership (annual return)
        price_252_ago = hist['Close'].iloc[current_idx - 252]
        annual_return = (current_price / price_252_ago - 1) * 100
        
        # N - New Highs
        high_52w = hist['High'].iloc[current_idx-252:current_idx+1].max()
        pct_from_high = (current_price / high_52w - 1) * 100
        
        # Momentum
        price_20_ago = hist['Close'].iloc[current_idx - 20]
        momentum_20d = (current_price / price_20_ago - 1) * 100
        
        # Volume
        avg_volume = hist['Volume'].iloc[current_idx-20:current_idx+1].mean()
        recent_volume = hist['Volume'].iloc[current_idx]
        volume_ratio = recent_volume / avg_volume if avg_volume > 0 else 1
        
        # Calculate score
        score = 50
        details = f"Base: 50"
        
        if annual_return > 50:
            score += 25
            details += f", Ann+50%: +25"
        elif annual_return > 25:
            score += 15
            details += f", Ann+25%: +15"
        elif annual_return > 10:
            score += 10
            details += f", Ann+10%: +10"
        elif annual_return < -10:
            score -= 15
            details += f", Ann-10%: -15"
            
        if pct_from_high > -5:
            score += 15
            details += f", Near highs: +15"
        elif pct_from_high > -10:
            score += 10
            details += f", Close highs: +10"
        elif pct_from_high < -25:
            score -= 10
            details += f", Far highs: -10"
            
        if momentum_20d > 10:
            score += 10
            details += f", Strong mom: +10"
        elif momentum_20d < -10:
            score -= 10
            details += f", Weak mom: -10"
            
        if volume_ratio > 1.5 and momentum_20d > 5:
            score += 10
            details += f", Vol conf: +10"
        elif volume_ratio < 0.8:
            score -= 5
            details += f", Low vol: -5"
            
        final_score = max(0, min(100, score))
        
        summary = f"Ann:{annual_return:.1f}% | High:{pct_from_high:.1f}% | Mom:{momentum_20d:.1f}% | Vol:{volume_ratio:.1f}x"
        
        return final_score, f"{summary} | {details} = {final_score}"
        
    except Exception as e:
        return 0, f"Error: {e}"

# Test on several recent dates
test_dates = []
for i in range(10, 260, 30):  # Test dates with sufficient history
    if i < len(hist):
        test_dates.append(hist.index[-i])

print(f"\nTesting {len(test_dates)} dates with sufficient history...")

for test_date in test_dates[:5]:  # Test first 5
    score, details = calculate_simple_canslim_score_fixed(hist, test_date)
    print(f"\n{test_date.strftime('%Y-%m-%d')}: Score {score:3.0f} | {details}")
    
    if score >= 60:
        print(f"   🚀 HIGH SCORE! This would be a candidate.")

print(f"\n=== CONCLUSION ===")
print("The issue was timezone mismatch between test dates and historical data.")
print("With the fix, we should now see proper scores and potential trading signals.")