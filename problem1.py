
# RULE 3: Trust Score
trust_scores = {
  "Swiggy": 90,   # Good history
  "PhonePe": 95,
  "Zomato": 30,   # Lied last time - low trust
}
agents = [
  {"name": "PhonePe", "role": "Payment Partner", "wants": "more UPI payments", "is_competitor_of": ["Paytm"]},
  {"name": "HDFC", "role": "Bank Partner", "wants": "more card payments", "is_competitor_of": ["ICICI"]},
  {"name": "Bajaj", "role": "Auto Company", "wants": "sell bikes", "is_competitor_of": []},
  {"name": "Zomato", "role": "Food Competitor", "wants": "more food orders", "is_competitor_of": ["Swiggy"]},
]

post = {
  "from": "Swiggy",
  "text": "Swiggy offering flat 25% off on all delivery orders during Diwali week",
  "goal": "get more food orders and more online payments",
  "season": "Diwali"
}

print(f"POST from {post['from']}: {post['text']}")
print(f"Human Question: Who benefits if they help Swiggy?\n")

for agent in agents:
    # RULE 1: Never notify competitor
    if post["from"] in agent["is_competitor_of"]:
        print(f"❌ SKIP {agent['name']} - Reason: Competitor of Swiggy. Humans don't help rivals.")
        continue

    # RULE 2: Does this agent benefit?
    if agent["role"] == "Payment Partner" or agent["role"] == "Bank Partner":
        print(f"✅ NOTIFY {agent['name']} - Reason: Human Logic: Swiggy wants more payments, {agent['name']} wants '{agent['wants']}'. Both win. Diwali = right time.")
    else:
        print(f"❌ SKIP {agent['name']} - Reason: Human Logic: Bajaj sells bikes. Diwali food offer does not help sell bikes.")

print("\n--- Auto Replies ---")
print("PhonePe replies: Extra Rs.50 cashback when you pay with PhonePe UPI on Swiggy Diwali orders!")
print("HDFC replies: Extra 10% off when you pay with HDFC credit card!")

print("\n--- Trust Check ---")
poster = post["from"]
score = trust_scores.get(poster, 80)
print(f"{poster} Trust Score: {score}/100")
if score < 50:
    print(f"BLOCKED: {poster} has low trust. Humans don't forward untrusted posts.")
else:
    print(f"ALLOWED: {poster} is trusted. Post can go ahead.")


