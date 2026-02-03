# India Environmental Tracker

# 1. Hamara Data (State: [Forest %, National Park])
india_data = {
    "Assam": ["36.11%", "Kaziranga National Park"],
    "Madhya Pradesh": ["25.14%", "Kanha National Park"],
    "Rajasthan": ["4.87%", "Ranthambore National Park"],
    "Kerala": ["54.42%", "Periyar National Park"]
}

print("--- Welcome to India Green Explorer ---")

while True:
    state = input("\nEnter State Name (ya 'exit' likhein band karne ke liye): ").title()

    if state == "Exit":
        print("Dhanyawad! Ped lagaiye, desh bachaiye.")
        break
    
    # Check karna ki state hamari dictionary mein hai ya nahi
    if state in india_data:
        details = india_data[state]
        print(f"Jankari for {state}:")
        print(f"- Forest Cover: {details[0]}")
        print(f"- Famous National Park: {details[1]}")
    else:
        print("Maaf kijiye, is state ka data abhi available nahi hai.")

