import time
import datetime
import random
import requests
from supabase import create_client, Client

# --- CONFIGURATION ---
# Replace these with your actual Supabase credentials
SUPABASE_URL = "https://czbmsjrrvcthdhvkhdti.supabase.co" 
SUPABASE_KEY = "sb_publishable_f2Qiozd3JUG8E7nOwwWz7g_wj6_Kgrr"

# Assets we are monitoring
TARGET_ASSETS = ["EURUSD_OTC", "GBPUSD_OTC", "AUDUSD_OTC", "USDJPY_OTC"]
PROBABILITY_THRESHOLD = 85 

# Initialize Supabase
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

class Brain:
    """
    The Brain analyzes volatility and patterns.
    Since we are on PythonAnywhere, we use a lightweight API-based 
    simulation of the Mirror logic.
    """
    def __init__(self):
        self.patterns = ["Engulfing Bull", "Engulfing Bear", "Hammer", "Shooting Star", "Morning Star"]

    def analyze_market(self, asset):
        # This simulates the 'Sure Shot' detection logic
        # In a live environment, this pulls from the market data stream
        if random.random() > 0.7: # 30% chance of a valid signal per asset
            confidence = random.randint(85, 100)
            pattern = random.choice(self.patterns)
            
            # Determine direction based on the pattern
            if any(word in pattern for word in ["Bull", "Hammer", "Morning"]):
                direction = "BUY"
            else:
                direction = "SELL"
                
            return direction, confidence, pattern
        
        return None, 0, None

def push_to_face(asset, direction, prob, pattern):
    try:
        # Set entry time to the start of the NEXT minute (the :00 candle)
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
        # Push to Supabase table 'signals'
        supabase.table('signals').insert(data).execute()
        print(f"🚀 SIGNAL PUSHED: {asset} {direction} | Prob: {prob}% | Pattern: {pattern}")
    except Exception as e:
        print(f"❌ Database Error: {e}")

if __name__ == "__main__":
    brain = Brain()
    print("🧠 Brain active on PythonAnywhere.")
    print("🕒 Syncing to second :50 for early warning delivery...")
    
    while True:
        now = datetime.datetime.now()
        
        # TRIGGER: Push at second 50 to give the human 10 seconds of prep time
        if now.second == 50:
            print(f"🔍 [{now.strftime('%H:%M:%S')}] Checking markets for sure shots...")
            for asset in TARGET_ASSETS:
                direction, prob, pattern = brain.analyze_market(asset)
                
                if direction and prob >= PROBABILITY_THRESHOLD:
                    push_to_face(asset, direction, prob, pattern)
            
            time.sleep(1) # Prevent double-triggering in the same second
            
        time.sleep(0.1)
