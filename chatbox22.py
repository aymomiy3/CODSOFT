import re
import requests
from datetime import datetime
import random

# Global variable for chatbot's name
bot_name = "Mr Helper"

jokes = [
    "Why did the computer go to the doctor? Because it caught a virus! 😂",
    "Why do programmers prefer dark mode? Because light attracts bugs! 😎",
    "Why did the smartphone go to school? It wanted to be smarter! 📱",
    "Why don’t skeletons fight each other? They don’t have the guts! 💀🤣",
    "I only know 25 letters of the alphabet… I don’t know y. 🔤😆",
    "What do you call cheese that isn’t yours? Nacho cheese! 🧀😎",
    "Why did the coffee file a police report? It got mugged! ☕🚓",
    "How do cows stay up to date? They read the moos-paper! 🐄📰",
    "why did the tomato turn red? Because it saw the salad dressing! 🍅👀🥗"
]

def get_response(user_input):
    global bot_name
    user_input = user_input.lower().strip()

    # Math calculation (auto detect)
    if re.fullmatch(r"[0-9+\-*/().\s]+", user_input):
        try:
            result = eval(user_input, {"__builtins__": None}, {})
            return f"The result is {result}."
        except:
            return "Sorry, I couldn’t calculate that. Please ask for simple calculations."

    # Greetings
    elif re.search(r"\b(hi|hello|hey)\b", user_input):
        return f"Hello! How can I assist you today?🥰"

    # Asking or changing name
    elif re.search(r"your name", user_input):
        print(f"{bot_name}: My name is {bot_name}. Would you like to change it? (yes/no)")
        choice = input("You: ").strip().lower()
        if choice == "yes":
            print(f"{bot_name}: Great! What would you like to name me?")
            new_name = input("You: ").strip()
            if new_name:
                bot_name = new_name
                return f"Nice! From now on, you can call me {bot_name}."
            else:
                return "No new name given. I’ll stay as I am!"
        else:
            return f"Alright! I’ll stay {bot_name} then 😊"

    # Weather info
    elif re.search(r"(weather|temperature|current temp)", user_input):
        city_name = "New Delhi"
        api_key = "1e1af79ac2dbd5331700580398c2b975"
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            weather = data['weather'][0]['description']
            temp_c = round(data['main']['temp'] - 273.15, 2)
            feel_c = round(data['main']['feels_like'] - 273.15, 2)
            return f"Today's weather in {city_name} is {weather}. The temperature is {temp_c}°C, and it feels like {feel_c}°C."
        else:
            return "Sorry, I couldn't fetch the weather details right now."

    # How are you
    elif re.search(r"how are you", user_input):
        return "I'm doing great, thank you! How are you today?"
    
    elif re.search(r"(joke|funny|make me laugh|am sad)", user_input):
        return f"let me tell you a joke:   {random.choice(jokes)}"

    # Time
    elif re.search(r"time", user_input):
        current_time = datetime.now().strftime("%H:%M")
        return f"The current time is {current_time}."

    # Date
    elif re.search(r"date", user_input):
        current_date = datetime.now().strftime("%Y-%m-%d")
        return f"Today's date is {current_date}."

    # Purpose
    elif re.search(r"what can you do|purpose|work", user_input):
        return f"I am here to assist you with your queries and prompts, and I can even do math! 😎"
    

    elif re.search(r"(thank you|thanks|nice|wow|helpful)", user_input):
        return f"Always my plessure to be much of a help buddy 😎"
    
    # Goodbye
    elif re.search(r"\b(bye|exit|quit)\b", user_input):
        return f"Goodbye! Have a great day 🤗"

    # Default
    else:
        return "I'm not sure how to respond to that. Try asking me something else."

# Main chat loop
def start_chat():
    print(f"🤖 {bot_name}: Hi there! I'm your Assistance.")
    print("You can type math directly, ask my name, or ask about weather, time, or date.")
    print("Type 'bye' or 'exit' to end the chat.\n")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print(f"{bot_name}: {response}")

        if re.search(r"\b(bye|exit|quit)\b", user_input.lower()):
            break

# Run the chatbot
if __name__ == "__main__":
    start_chat()
