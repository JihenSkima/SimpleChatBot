# Simple Chatbot

A beginner-friendly, rule-based chatbot written in Python. It runs in the terminal and replies by matching keywords in your message.

## Features

- Answers greetings and questions such as its name and how it is
- Tells the current time and date
- Shares a joke and a short note about Python
- Matches whole words, so "hi" is not found inside "this"
- Needs no installs, API key or internet connection

## Requirements

- Python 3.6 or newer

## How to run

```bash
python simple_chatbot.py
```

Type `quit`, `exit` or `bye` to stop.

## Example

```
Hello! I'm a simple chatbot. Type 'quit' to exit.
You: what's your name?
Chatbot: I'm PyBot, a simple chatbot.
You: tell me a joke
Chatbot: Why do programmers prefer dark mode? Because light attracts bugs!
You: bye
Chatbot: Goodbye! Have a great day!
```

## How it works

1. The message is changed to lowercase and punctuation is removed.
2. Time and date questions are answered from the computer's clock.
3. Other messages are compared with the keywords in the `RESPONSES` list, and the first match wins.
4. If nothing matches, the bot suggests typing `help`.

## Add your own answers

Add a line to `RESPONSES` in `simple_chatbot.py`, using lowercase keywords:

```python
(["favorite food"], "I run on electricity!"),
```

## Next steps

- Connect it to a language model to understand free-form questions
- Add a simple web interface
