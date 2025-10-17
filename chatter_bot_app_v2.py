# chatter_bot_app_v2.py

from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer
from textblob import TextBlob

# Create the chatbot
bot = ChatBot(
    'MoodBot',
    storage_adapter='chatterbot.storage.SQLStorageAdapter',
    preprocessors=[
        'chatterbot.preprocessors.clean_whitespace',
        'chatterbot.preprocessors.unescape_html'
    ],
    logic_adapters=[
        'chatterbot.logic.MathematicalEvaluation',
        'chatterbot.logic.TimeLogicAdapter',
        {
            'import_path': 'chatterbot.logic.BestMatch',
            'default_response': "I'm here to listen. Tell me more about that.",
            'maximum_similarity_threshold': 0.80
        }
    ],
    database_uri='sqlite:///moodbot_database.sqlite3'
)

# Initialize trainer
trainer = ListTrainer(bot)

# --- TRAINING DATA ---

# Greetings
greetings = [
    "Hello",
    "Hi there! How are you feeling today?",
    "Hey",
    "Hello! It's nice to talk to you."
]

# Mood check
mood_check = [
    "I'm feeling sad",
    "I'm really sorry to hear that. Would you like me to suggest something to help you feel better?",
    "I'm feeling happy",
    "That's great! I'm glad to hear it. What made you feel happy today?",
    "I'm stressed",
    "It’s okay to feel that way. Want to try a short breathing exercise together?",
    "I'm anxious",
    "I'm here for you. Sometimes slowing down and taking deep breaths can help.",
    "I'm angry",
    "That sounds tough. Do you want to vent or would you like to calm down first?"
]

# Self-care suggestions
self_care = [
    "Can you suggest something relaxing?",
    "Sure! Try going for a walk, listening to calming music, or journaling how you feel.",
    "What can I do to feel better?",
    "It might help to step away from screens, stretch a bit, and drink some water."
]

# Encouragement
encouragement = [
    "I can't do this",
    "You’re stronger than you think. Want me to share a motivational quote?",
    "I'm tired of everything",
    "That’s understandable. Everyone needs rest sometimes. Try taking a short break."
]

# Train the bot
trainer.train(greetings)
trainer.train(mood_check)
trainer.train(self_care)
trainer.train(encouragement)

print("💬 MoodBot is ready to chat! (Press Ctrl+C to exit)")
print("--------------------------------------------------")

# --- MAIN CHAT LOOP ---
while True:
    try:
        user_input = input("You: ")

        # Sentiment analysis
        sentiment = TextBlob(user_input).sentiment.polarity

        # Respond empathetically based on sentiment
        if sentiment < -0.3:
            print("MoodBot: It sounds like you're upset. Want to tell me more?")
        elif sentiment > 0.4:
            print("MoodBot: I'm glad to hear something positive! 😊")
        else:
            bot_response = bot.get_response(user_input)
            print("MoodBot:", bot_response)

    except (KeyboardInterrupt, EOFError, SystemExit):
        print("\nMoodBot: Take care of yourself! 💛 Goodbye.")
        break
