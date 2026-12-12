import re
from datetime import datetime

# (keywords, answer)
RESPONSES = [
    (["how are you"], "I'm doing great, thanks! How about you?"),
    (["your name", "who are you"], "I'm PyBot, a simple chatbot."),
    (["what can you do", "help"], "Ask me about my name, the time, the date, Python or a joke."),
    (["joke"], "Why do programmers prefer dark mode? Because light attracts bugs!"),
    (["python"], "Python is a beginner-friendly programming language."),
    (["weather"], "I can't check real weather, but I hope it's sunny where you are!"),
    (["thank you", "thanks"], "You're welcome!"),
    (["hello", "hi", "hey", "good morning", "good evening", "hola", "ciao"], "Hello! How can I help you today?"),
]


def get_reply(user_input):
    # Keep only the words, so "hi" doesn't match inside "this"
    text = " " + " ".join(re.findall(r"\w+", user_input.lower())) + " "

    if " time " in text:
        return "The current time is " + datetime.now().strftime("%H:%M")
    if " date " in text or " today " in text:
        return "Today is " + datetime.now().strftime("%d/%m/%Y")

    for keywords, answer in RESPONSES:
        for keyword in keywords:
            if f" {keyword} " in text:
                return answer

    return "Sorry, I don't understand that. Type 'help' to see what I can do."


def simple_chatbot():
    print("Hello! I'm a simple chatbot. Type 'quit' to exit.")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Chatbot: Goodbye! Have a great day!")
            break

        print("Chatbot:", get_reply(user_input))


if __name__ == "__main__":
    simple_chatbot()