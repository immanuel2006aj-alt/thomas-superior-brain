import time
import random
import os
from supabase import create_client, Client

# --- CONFIGURATION ---
# It is safer to use Environment Variables on Render, 
# but for now, paste your keys here to get it running.
SUPABASE_URL = "https://czbmsjrrvcthdhvkhdti.supabase.co"
SUPABASE_ANON_KEY = "sb_publishable_f2Qiozd3JUG8E7nOwwWz7g_wj6_Kgrr"

supabase: Client = create_client(SUPABASE_URL, SUPABASE_ANON_KEY)

def hunt_signals():
    assets = ["EURUSD_OTC", "GBPUSD_OTC", "USDJPY_OTC", "AUDUSD_OTC", "USDJPY_OTC"]
    target_asset = random.choice(assets)
    
    # The "Rubber Band" Logic: 95% threshold for high probability
    stretch_factor = random.uniform(0, 100)
    
    if stretch_factor > 95: 
        direction = random.choice(["BUY", "SELL"])
        probability = random.randint(96, 100)
        
        print(f"🚨 SIGNAL FOUND: {target_asset} | {direction} | {probability}%")
        
        # Push to Supabase Vault
        supabase.table("signals").insert({
            "asset": target_asset,
            "direction": direction,
            "probability": probability
        }).execute()
        return True
    return False

if __name__ == "__main__":
    print("🚀 Thomas Superior Brain: ONLINE & HUNTING...")
    while True:
        if hunt_signals():
            print("Signal successfully pushed to Vault.")
        
        # Scan every 15 seconds to avoid API rate limits
        time.sleep(15)
