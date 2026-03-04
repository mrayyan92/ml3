import nltk
from nltk.chat.util import Chat, reflections

custom_reflections = {
    "i am": "you are",
    "i'm": "you are",
    "my": "your",
    "me": "you",
    "your": "my",
    "yours": "mine",
    "you": "me",
    "i": "you"
}

language_pairs = [
    [
        r"my name is (.*)",
        ["Greetings %1! How can I assist you today?", "Hello %1!"]
    ],
    [
        r"hi|hey|hello|greetings",
        ["Hello!", "Hi there!"]
    ],
    [
        r"what is your name?",
        ["I am the System Assistant. You can call me Nexus.",]
    ],
    [
        r"how are you?",
        ["I am functioning perfectly. How are you?",]
    ],
    [
        r"who (created|made) you?",
        ["I was built using the NLTK library in Python.",]
    ],
    [
        r"location|where are you?",
        ["I reside in the digital realm.",]
    ],
    [
        r"(.*) weather in (.*)?",
        ["I'm not sure about %2, but I hope it's pleasant!",]
    ],
    [
        r"i work in (.*)",
        ["%1 is an interesting field of work.",]
    ],
    [
        r"(.*) (sports|game)?",
        ["I enjoy discussing football and cricket.",]
    ],
    [
        r"quit|exit|bye",
        ["Goodbye!", "Closing session. Have a nice day."]
    ],
    [
        r"(.*)",
        ["Please tell me more about that.", "I see. How can I help further?"]
    ]
]

class SystemBot:
    def __init__(self):
        self.chat = Chat(language_pairs, custom_reflections)

    def run(self):
        print("System Initialized. Type 'quit' to stop.")
        self.chat.converse()

if __name__ == "__main__":
    bot = SystemBot()
    bot.run()