import time
import random
from supabase import create_client, Client

# ==============================================================================
# CONFIGURATION - REPLACE WITH YOUR ACTUAL CREDENTIALS
# ==============================================================================
SUPABASE_URL = "https://czbmsjrrvcthdhvkhdti.supabase.co"
SUPABASE_KEY = "sb_publishable_f2Qiozd3JUG8E7nOwwWz7g_wj6_Kgrr"

# Filtering logic
PROBABILITY_THRESHOLD = 96  # Only signals 96% and above will be pushed
ASSETS_TO_SCAN = ["EURUSD_OTC", "GBPUSD_OTC", "USDJPY_OTC", "AUDUSD_OTC", "USDJPY_OTC"]
# ==============================================================================

# Initialize Supabase Client
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def push_signal(asset, direction, probability):
    """
    Inserts a new signal record into the Supabase 'signals' table.
    """
    data = {
        "asset": asset,
        "direction": direction,
        "probability": probability
    }
    try:
        # Use .insert() to create a sequence of signals in the Vault
        supabase.table("signals").insert(data).execute()
        print(f"🚀 SIGNAL PUSHED: {asset} | {direction} | {probability}%")
    except Exception as e:
        print(f"❌ VAULT ERROR: {e}")

def hunt_signals():
    """
    Scans assets and only triggers a push if probability is >= threshold.
    """
    print("\n🔍 Scanning OTC Markets for High-Probability Setups...")
    
    for asset in ASSETS_TO_SCAN:
        # SIMULATION LOGIC: In a live environment, this would be your 
        # technical analysis function (e.g., check_rsi_and_bollinger())
        detected_prob = random.randint(50, 100) 
        direction = random.choice(["BUY", "SELL"])

        if detected_prob >= PROBABILITY_THRESHOLD:
            print(f"🎯 HIT! {asset} detected at {detected_prob}% probability.")
            push_signal(asset, direction, detected_prob)
        else:
            # Quietly ignore signals below threshold to keep logs clean
            pass

if __name__ == "__main__":
    print("====================================================")
    print("   THOMAS SUPERIOR BRAIN: ONLINE & HUNTING       ")
    print(f"   FILTER SET TO: {PROBABILITY_THRESHOLD}%+ ONLY      ")
    print("====================================================")

    try:
        while True:
            hunt_signals()
            print("--- Cycle Complete. Sleeping for 60 seconds... ---")
            time.sleep(60) 
    except KeyboardInterrupt:
        print("\nStopping the Brain... Goodbye.")
