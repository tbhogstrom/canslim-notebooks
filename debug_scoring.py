import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime, timedelta

# Test on NVDA specifically
symbol = 'NVDA'
end_date = datetime.now()
start_date = end_date - timedelta(days=400)

print(f"=== DETAILED SCORING DEBUG FOR {symbol} ===")

# Download data
ticker = yf.Ticker(symbol)
hist = ticker.history(start=start_date, end=end_date)
print(f"Data downloaded: {len(hist)} days")

# Test on recent date
test_date = datetime(2025, 12, 5)
print(f"Testing date: {test_date}")

try:
    current_idx = hist.index.get_indexer([test_date], method='nearest')[0]
    print(f"Found index: {current_idx}")
    print(f"Actual date at index: {hist.index[current_idx]}")
    print(f"Data length requirement: {current_idx} >= 252? {current_idx >= 252}")
    
    if current_idx < 252:
        print("❌ FAIL: Not enough historical data")
        print("This explains why score = 0")
        
        # Show what we need
        earliest_valid_date = hist.index[252] if len(hist) > 252 else None
        print(f"Earliest valid date would be: {earliest_valid_date}")
        
        # Try with a date that has enough history
        if len(hist) > 252:
            valid_date = hist.index[260]  # Use a date with enough history
            print(f"\n=== TESTING WITH VALID DATE: {valid_date} ===")
            
            current_idx = hist.index.get_indexer([valid_date], method='nearest')[0]
            current_price = hist['Close'].iloc[current_idx]
            
            print(f"Current price: ${current_price:.2f}")
            
            # Calculate each component
            price_252_ago = hist['Close'].iloc[current_idx - 252]
            annual_return = (current_price / price_252_ago - 1) * 100
            print(f"Annual return: {annual_return:.1f}%")
            
            high_52w = hist['High'].iloc[current_idx-252:current_idx+1].max()
            pct_from_high = (current_price / high_52w - 1) * 100
            print(f"% from 52w high: {pct_from_high:.1f}%")
            
            price_20_ago = hist['Close'].iloc[current_idx - 20]
            momentum_20d = (current_price / price_20_ago - 1) * 100
            print(f"20d momentum: {momentum_20d:.1f}%")
            
            avg_volume = hist['Volume'].iloc[current_idx-20:current_idx+1].mean()
            recent_volume = hist['Volume'].iloc[current_idx]
            volume_ratio = recent_volume / avg_volume
            print(f"Volume ratio: {volume_ratio:.2f}x")
            
            # Calculate score step by step
            score = 50
            print(f"\nSCORE CALCULATION:")
            print(f"Base score: {score}")
            
            if annual_return > 50:
                score += 25
                print(f"Annual return >50%: +25 = {score}")
            elif annual_return > 25:
                score += 15
                print(f"Annual return >25%: +15 = {score}")
            elif annual_return > 10:
                score += 10
                print(f"Annual return >10%: +10 = {score}")
            elif annual_return < -10:
                score -= 15
                print(f"Annual return <-10%: -15 = {score}")
                
            if pct_from_high > -5:
                score += 15
                print(f"Near highs: +15 = {score}")
            elif pct_from_high > -10:
                score += 10
                print(f"Close to highs: +10 = {score}")
            elif pct_from_high < -25:
                score -= 10
                print(f"Far from highs: -10 = {score}")
                
            if momentum_20d > 10:
                score += 10
                print(f"Strong momentum: +10 = {score}")
            elif momentum_20d < -10:
                score -= 10
                print(f"Weak momentum: -10 = {score}")
                
            if volume_ratio > 1.5 and momentum_20d > 5:
                score += 10
                print(f"Volume confirmation: +10 = {score}")
            elif volume_ratio < 0.8:
                score -= 5
                print(f"Low volume: -5 = {score}")
                
            final_score = max(0, min(100, score))
            print(f"\nFINAL SCORE: {final_score}")
            
            # Test breakout detection
            print(f"\n=== BREAKOUT DETECTION ===")
            lookback_start = max(0, current_idx - 50)
            lookback_end = max(0, current_idx - 5)
            
            if lookback_end <= lookback_start:
                print("❌ Invalid lookback range")
            else:
                consolidation_high = hist['High'].iloc[lookback_start:lookback_end].max()
                is_price_breakout = current_price > consolidation_high * 1.01
                
                avg_volume_20 = hist['Volume'].iloc[current_idx-20:current_idx].mean()
                volume_surge = recent_volume > avg_volume_20 * 1.5
                
                print(f"Consolidation high: ${consolidation_high:.2f}")
                print(f"Current price: ${current_price:.2f}")
                print(f"Price breakout: {is_price_breakout} (need > ${consolidation_high * 1.01:.2f})")
                print(f"Volume surge: {volume_surge} ({recent_volume:,.0f} vs {avg_volume_20 * 1.5:,.0f})")
                
                is_breakout = is_price_breakout and volume_surge
                print(f"BREAKOUT SIGNAL: {is_breakout}")
                
                if final_score >= 60 and is_breakout:
                    print(f"\n🚀 TRADE SIGNAL: BUY {symbol} @ ${current_price:.2f}")
                else:
                    print(f"\n❌ No trade signal")
                    if final_score < 60:
                        print(f"   Score too low: {final_score} < 60")
                    if not is_breakout:
                        print(f"   No breakout confirmation")
    
except Exception as e:
    print(f"❌ ERROR: {e}")
    print(f"Exception type: {type(e)}")
    import traceback
    traceback.print_exc()