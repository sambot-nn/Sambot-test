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

def main():
    print("\n🔮 Welcome to the Mini Fortune Teller! 🔮\n")
    
    if len(sys.argv) > 1 and sys.argv[1] == "--all":
        print("📜 All the wisdom:\n")
        for i, fortune in enumerate(FORTUNES, 1):
            print(f"  {i}. {fortune}\n")
    else:
        fortune = random.choice(FORTUNES)
        print(f"🎯 Your fortune:\n")
        print(f"  {fortune}\n")
        print("  Run with --all to see all fortunes!\n")

if __name__ == "__main__":
    main()
