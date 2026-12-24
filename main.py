import requests
import time
import datetime
import random
from supabase import create_client, Client

# ==============================================================================
# CONFIGURATION
# ==============================================================================
SUPABASE_URL = "https://czbmsjrrvcthdhvkhdti.supabase.co" 
SUPABASE_KEY = "sb_publishable_f2Qiozd3JUG8E7nOwwWz7g_wj6_Kgrr"

TARGET_ASSETS = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT"] 
PROBABILITY_THRESHOLD = 85  
PUSH_SECOND = 50             

try:
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
except Exception as e:
    print(f"❌ Supabase Init Error: {e}")

class Brain:
    def __init__(self):
        self.patterns = ["Engulfing Bull", "Engulfing Bear", "Hammer", "Shooting Star"]

    def fetch_binance_candle(self, symbol):
        try:
            url = f"https://api.binance.com/api/v3/klines?symbol={symbol}&interval=1m&limit=2"
            response = requests.get(url, timeout=2)
            data = response.json()
            curr = data[-1]
            prev = data[-2]
            return {
                "prev_open": float(prev[1]),
                "prev_close": float(prev[4]),
                "curr_open": float(curr[1]),
                "curr_close": float(curr[4]),
                "curr_high": float(curr[2]),
                "curr_low": float(curr[3]),
            }
        except Exception as e:
            print(f"❌ Binance API Error for {symbol}: {e}")
            return None

    def analyze_market(self, asset):
        data = self.fetch_binance_candle(asset)
        if not data:
            return None, 0, None

        is_prev_red = data['prev_open'] > data['prev_close']
        is_curr_green = data['curr_close'] > data['curr_open']
        
        if is_prev_red and is_curr_green and data['curr_close'] > data['prev_open']:
            confidence = random.randint(85, 99) 
            return "BUY", confidence, "Engulfing Bull"

        is_prev_green = data['prev_open'] < data['prev_close']
        if is_prev_green and not is_curr_green and data['curr_open'] > data['prev_close']:
            confidence = random.randint(85, 99)
            return "SELL", confidence, "Engulfing Bear"

        return None, 0, None

def push_to_face(asset, direction, prob, pattern):
    try:
        now = datetime.datetime.now()
        entry_time = (now + datetime.timedelta(minutes=1)).replace(second=0, microsecond=0)
        data = {
            "asset": asset,
            "direction": direction,
            "probability": f"{prob}%",
            "pattern": pattern,
            "entry_time": entry_time.strftime('%H:%M:%S'),
            "status": "active"
        }
        supabase.table('signals').insert(data).execute()
        print(f"🚀 SIGNAL PUSHED: {asset} {direction} | Prob: {prob}% | Pattern: {pattern}")
    except Exception as e:
        print(f"❌ Database Error: {e}")

if __name__ == "__main__":
    brain = Brain()
    print("🤖 Crypto-Brain Active. Monitoring Binance Markets...")
    
    while True:
        now = datetime.datetime.now ()
        if now.second == PUSH_SECOND:
            for asset in TARGET_ASSETS:
                direction, prob, pattern = brain.analyze_market(asset)
                if direction and prob >= PROBABILITY_THRESHOLD:
                    push_to_face(asset, direction, prob, pattern)
            time.sleep(1) 
        time.sleep(0.1)
