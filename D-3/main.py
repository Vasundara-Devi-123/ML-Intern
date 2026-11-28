
import json
import csv
import os
from typing import Any
from dotenv import load_dotenv

load_dotenv()

BOT_NAME = os.getenv("BOT_NAME", "Python Bot")


class ChatBot:
    def __init__(self, name: str):
        self.name = name
        self.history: list[dict[str, str]] = []

    def __str__(self) -> str:
        return f"ChatBot: {self.name}"

    def add_message(self, role: str, content: str) -> None:
        self.history.append({
            "role": role,
            "content": content
        })

    def get_reply(self, message: str) -> str:
        message = message.lower()

        if "hello" in message or "hi" in message:
            return "Hello! How can I help you?"
        if "bye" in message:
            return "Goodbye! Have a nice day!"
        elif "hello" in message or "hi" in message:
            return "Hello! How can I help you?"
        elif "python" in message:
            return "Python is a popular programming language!"
        elif "name" in message:
            return f"My name is {self.name}."
        else:
            return "Sorry, I don't understand yet."

    def save_history(self, filename: str) -> None:
        with open(filename, "w") as file:
            json.dump(self.history, file, indent=4)

    def load_history(self, filename: str) -> None:
        try:
            with open(filename, "r") as file:
                self.history = json.load(file)
        except FileNotFoundError:
            print("No previous chat history found.")
            self.history = []
        except json.JSONDecodeError:
            print("Chat history file is invalid.")
            self.history = []



def read_students(filename):
    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            print("Detected columns:", reader.fieldnames)

            students = list(reader)

        if not students:
            print("No student records found.")
            return

        marks = [float(student["marks"]) for student in students]

        print("\nStudent Summary")
        print("Total students:", len(students))
        print("Average marks:", sum(marks) / len(marks))
        print("Highest marks:", max(marks))
        print("Lowest marks:", min(marks))

    except FileNotFoundError:
        print("Students CSV file not found.")
    except (ValueError, KeyError) as error:
        print("Invalid student data:", error)


if __name__ == "__main__":
    bot = ChatBot(BOT_NAME)
    bot.load_history("chat_history.json")

    print(bot)

    message = input("You: ")
    bot.add_message("user", message)

    reply = bot.get_reply(message)
    print(bot.name + ":", reply)
    bot.add_message("assistant", reply)

    bot.save_history("chat_history.json")

    read_students("students.csv")
