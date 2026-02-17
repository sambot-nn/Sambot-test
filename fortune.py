#!/usr/bin/env python3
"""
🔮 Mini Fortune Teller

A simple CLI that gives you random wisdom, fortunes, or encouragement.
Perfect for when you need a little pick-me-up or some philosophical guidance.
"""

import random
import sys

FORTUNES = [
    "The code you write today will debug itself tomorrow. Have faith! 🙏",
    "Your functions are short, your variables are descriptive, and your tests pass. Today is a good day. ✨",
    "A clean desk is a sign of a cluttered mind. Go write some messy code! 💻",
    "The best error message is the one that never shows up. Keep refactoring! 🔧",
    "You don't need to know everything. You just need to know where to look. 📚",
    "Git happens. So do great commits. Keep pushing forward! 🚀",
    "Your code doesn't have to be perfect. It just has to work (mostly). 😅",
    "Debugging is twice as hard as writing the code in the first place. So if you write the code as cleverly as possible, you are by definition not smart enough to debug it. — Brian Kernighan",
    "First, solve the problem. Then, write the code. — John Johnson",
    "Experience is the name everyone gives to their mistakes. — Oscar Wilde",
    "The only way to learn a new programming language is by writing programs in it. — Dennis Ritchie",
    "Sometimes it pays to stay in bed on Monday, rather than spending the rest of the week debugging Monday's code. — Dan Salomon",
    "Talk is cheap. Show me the code. — Linus Torvalds",
    "Any fool can write code that a computer can understand. Good programmers write code that humans can understand. — Martin Fowler",
    "Simplicity is the soul of efficiency. — Austin Freeman",
    "Make it work, make it right, make it fast. — Kent Beck",
    "Code is like humor. When you have to explain it, it's bad. — Cory House",
    "Programming isn't about what you know; it's about what you can figure out. — Chris Pine",
    "The most disastrous thing that you can ever learn is your first programming language. — Alan Kay",
    "Sometimes when I'm programming, my code doesn't work and I don't know why. Then I write more code to find out why it doesn't work, and STILL doesn't work, and I STILL don't know why. It's a great way to build character. — Anonymous",
]

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs. 🐛",
    "A SQL query walks into a bar, walks up to two tables and asks... 'Can I join you?' 🍺",
    "Why was the JavaScript developer sad? Because he didn't Node how to Express himself. 😢",
    "There are only 10 types of people in the world: those who understand binary and those who don't. 🔢",
    "A programmer's wife tells him: 'Go to the store and get a loaf of bread. If they have eggs, get a dozen.' He comes home with 12 loaves of bread. 🍞",
    "Why do Python developers wear glasses? Because they can't C# (see sharp)! 👓",
    "A QA engineer walks into a bar. Orders a beer. Orders a beer. Orders a beer. Orders a beer. Orders a beer. Orders a beer. Orders a beer. Orders a zero. 🍺",
    "Debugging: The art of removing bugs from your code. Also, the art of inserting new bugs that you'll find later.",
    "Why did the developer go broke? Because he used up all his cache. 💸",
    "I told my computer I needed a break, and now it won't stop sending me birthday messages. 🎂",
    "A PHP developer walks into a bar and orders 1.0000001 beers. The bartender looks confused. 🍺",
    "Git happens. Deal with it. Or revert. Your choice. 🔄",
    "Why do Java developers wear glasses? Because they can't distinguish between their cup and their IDE. ☕",
    "In order to understand recursion, you must first understand recursion. 🔄",
    "A regex walks into a bar, sees a bracket, and leaves. (Just kidding, regex can't count.) 📝",
]

QUOTES = [
    "The most disastrous thing that you can ever learn is your first programming language. — Alan Kay",
    "Any fool can write code that a computer can understand. Good programmers write code that humans can understand. — Martin Fowler",
    "First, solve the problem. Then, write the code. — John Johnson",
    "Make it work, make it right, make it fast. — Kent Beck",
    "Simplicity is the soul of efficiency. — Austin Freeman",
    "Talk is cheap. Show me the code. — Linus Torvalds",
    "Code is like humor. When you have to explain it, it's bad. — Cory House",
    "Programming isn't about what you know; it's about what you can figure out. — Chris Pine",
    "Debugging is twice as hard as writing the code in the first place. — Brian Kernighan",
    "The only way to learn a new programming language is by writing programs in it. — Dennis Ritchie",
    "Experience is the name everyone gives to their mistakes. — Oscar Wilde",
    "Perfection is achieved not when there's nothing more to add, but when there's nothing left to take away. — Antoine de Saint-Exupéry",
    "Any software begins as code, becomes a product, and accumulates legacy. —Unknown",
    "Software is eating the world. — Marc Andreessen",
    "In the world of software, the best way to predict the future is to invent it. — Alan Kay",
]

def main():
    print("\n🔮 Welcome to the Mini Fortune Teller! 🔮\n")
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "--all":
            print("📜 All the wisdom:\n")
            for i, fortune in enumerate(FORTUNES, 1):
                print(f"  {i}. {fortune}\n")
        elif sys.argv[1] == "--jokes":
            print("😂 Programmer Jokes:\n")
            for i, joke in enumerate(JOKES, 1):
                print(f"  {i}. {joke}\n")
        elif sys.argv[1] == "--quotes":
            print("💬 Inspirational Quotes:\n")
            for i, quote in enumerate(QUOTES, 1):
                print(f"  {i}. {quote}\n")
        elif sys.argv[1] == "--help":
            print("Usage: python fortune.py [option]\n")
            print("Options:")
            print("  (no args)   - Get a random fortune")
            print("  --all       - See all fortunes")
            print("  --jokes     - Get a random programmer joke")
            print("  --quotes    - Get an inspirational quote")
            print("  --help      - Show this help message\n")
        else:
            print(f"Unknown option: {sys.argv[1]}")
            print("Run with --help for usage info.\n")
    else:
        fortune = random.choice(FORTUNES)
        print(f"🎯 Your fortune:\n")
        print(f"  {fortune}\n")
        print("  Run with --help for more options!\n")

if __name__ == "__main__":
    main()
