import json
import random
import re
from datetime import datetime

# Load intents
with open("intents.json", "r") as f:
    intents = json.load(f)["intents"]

def normalize(text):
    return re.sub(r"[^a-z0-9\s]", "", text.lower())

def get_response(user_input):
    user_input = normalize(user_input)

    # Match with patterns
    for intent in intents:
        for pattern in intent["patterns"]:
            if pattern in user_input:
                response = random.choice(intent["responses"])
                return response.replace("{time}", datetime.now().strftime("%I:%M %p"))

    # Fallback
    fallback = next(i for i in intents if i["tag"] == "fallback")
    return random.choice(fallback["responses"])

# Chat loop
print("🤖 Chatbot ready! Type 'quit' to exit.")
while True:
    user = input("You: ")
    if user.lower() in ["quit", "exit", "bye"]:
        print("Bot: Goodbye 👋")
        break
    print("Bot:", get_response(user))
