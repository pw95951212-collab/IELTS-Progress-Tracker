import requests

def get_exchange_rate():
    url = "https://open.er-api.com/v6/latest/GBP"
    try:
        response = requests.get(url)
        data = response.json()
        return data['rates']['INR']
    except:
        return None

print("--- UK Arrival: GBP to INR Converter ---")
rate = get_exchange_rate()

if rate:
    print(f"Current Exchange Rate: 1 GBP = {rate:.2f} INR")
    
    # --- THIS SECTION PREVENTS CRASHES ---
    try:
        user_input = input("\nEnter amount in British Pounds (£): ")
        gbp = float(user_input) # Turn text into a decimal number
        inr = gbp * rate
        print(f"----------------------------------")
        print(f"£{gbp} is approximately ₹{inr:.2f}")
        print(f"----------------------------------")
    except ValueError:
        print("\n❌ INPUT ERROR: Please type only numbers (no letters or paths).")
    # -------------------------------------

else:
    print("Check your internet connection!")