import time
import datetime
from supabase import create_client, Client

# ==============================================================================
# CONFIGURATION
# ==============================================================================
SUPABASE_URL = 'https://czbmsjrrvcthdhvkhdti.supabase.co' 
SUPABASE_KEY = 'sb_publishable_f2Qiozd3JUG8E7nOwwWz7g_wj6_Kgrr'
THRESHOLD = 99.9  # Only push signals with 99.9% probability or higher

# Initialize Supabase Client
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

def get_next_candle_time():
    """
    Calculates the exact start time of the next 1-minute candle.
    Example: If it's 10:05:23, the next candle starts at 10:06:00.
    """
    now = datetime.datetime.now()
    next_candle = now.replace(second=0, microsecond=0) + datetime.timedelta(minutes=1)
    return next_candle.strftime('%H:%M:%S')

def push_signal(asset, direction, probability):
    """
    Filters for 99.9% precision and pushes to the 'signals' table.
    """
    if probability >= THRESHOLD:
        # Calculate exact entry time (the start of the next minute)
        entry_time = get_next_candle_time()
        
        data = {
            "asset": asset.upper(),
            "direction": direction.upper(),
            "probability": probability,
            "entry_time": entry_time, # Added to help the user time the trade
            "status": "active"
        }
        
        try:
            # Insert into Supabase
            supabase.table('signals').insert(data).execute()
            print(f"🚀 SIGNAL PUSHED: {asset} {direction} | Prob: {probability}% | Entry: {entry_time}")
        except Exception as e:
            print(f"❌ Database Error: {e}")
    else:
        print(f"⏳ Filtering: {asset} at {probability}% is below the {THRESHOLD}% threshold.")

# ==============================================================================
# MAIN EXECUTION LOOP
# ==============================================================================
if __name__ == "__main__":
    print("--------------------------------------------------")
    print(f"🧠 BRAIN STARTED: Precision Mode ({THRESHOLD}%)")
    print("Listening for high-probability signals...")
    print("--------------------------------------------------")

    # This is a simulation of your signal source. 
    # Replace the 'while' loop with your actual API/WebSocket feed.
    try:
        while True:
            # EXAMPLE: In a real scenario, you would get these from your logic/API:
            # asset, direction, prob = your_signal_source.get_latest()
            
            # Simulating a signal check every 5 seconds
            time.sleep(5) 
            
    except KeyboardInterrupt:
        print("\nStopping the Brain... Goodbye!")
