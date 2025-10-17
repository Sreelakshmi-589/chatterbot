from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

# Create a new instance of a ChatBot
bot = ChatBot(
    'Terminal',
    storage_adapter='chatterbot.storage.SQLStorageAdapter',
    logic_adapters=[
        'chatterbot.logic.BestMatch',
        'chatterbot.logic.TimeLogicAdapter',
        'chatterbot.logic.MathematicalEvaluation'
    ],
    database_uri='sqlite:///database.sqlite3'
)

# --- Add this section to train your bot ---
trainer = ListTrainer(bot)

# Example training data
training_data = [
    "Hello",
    "Hi there!",
    "How are you?",
    "I'm doing well, thank you!",
    "What's your name?",
    "I'm your friendly chatbot.",
    "What is today's date?",
    "I'm not sure, but you can check your calendar.",
    "Goodbye",
    "See you later!"
]

trainer.train(training_data)
# --- End of training section ---

print("Type something to begin...")

while True:
    try:
        user_input = input("> ")
        bot_response = bot.get_response(user_input)
        print(bot_response)

    except (KeyboardInterrupt, EOFError, SystemExit):
        break
