import random

# Study topics for each subject
topics = {
    "math": [
        "Algebra: solving equations",
        "Geometry: shapes and angles",
        "Calculus: rates of change"
    ],
    "science": [
        "Physics: motion and forces",
        "Chemistry: atoms and molecules",
        "Biology: cells and life"
    ],
    "history": [
        "Ancient Egypt",
        "World War II",
        "The Renaissance"
    ],
    "english": [
        "Grammar basics: nouns, verbs, adjectives",
        "Literary devices: metaphor and simile",
        "Essay writing tips"
    ],
    "computer science": [
        "Introduction to programming",
        "Basics of algorithms",
        "Data structures overview"
    ]
}

# Simple questions and answers
answers = {
    "what is algebra": "Algebra is a branch of mathematics that uses symbols and letters to represent numbers and quantities in formulas and equations. It helps solve problems by finding unknown values and understanding relationships between variables. Algebra is important for science, engineering, and everyday problem-solving.",
    "define cell": "A cell is the smallest building block of living things.It’s the smallest unit that can carry out all life processes. Cells come in many types, like animal cells and plant cells, each with different parts called organelles that perform specific functions, such as the nucleus which controls the cell. Cells work together to form tissues, organs, and entire organisms.",
    "who was napoleon": "Napoleon was a famous French military leader who became emperor in the early 1800s. He is famous for his skill in battle and for expanding the French Empire across much of Europe. Napoleon created the Napoleonic Code, which influenced many legal systems worldwide. After a failed invasion of Russia and defeat at the Battle of Waterloo, he was exiled and died in 1821. Despite his downfall, Napoleon remains one of history’s most important figures.",
    "what is a noun": "A noun is a word that names a person, place, or thing.Examples include teacher (person), city (place), book (thing), and happiness (idea). Nouns are important because they help us identify what we’re talking about in a sentence. They can be common (like dog) or proper (like London).",
    "what is an algorithm": "An algorithm is a step-by-step process to solve a problem.It’s like a recipe that tells a computer exactly what to do to get a result. Algorithms are used in programming, math, and everyday life to make processes efficient and clear.",
    "what is programming": "Programming is writing instructions that computers can follow.These instructions are written in programming languages like Python, Java, or C++. Programmers create software, apps, websites, and more by writing code. It’s a skill used in many fields and is key to making technology work."
}

def study_companion():
    print("Hello! Welcome to your Study Buddy.")
    name = input("What's your name? ")
    subject = input("Choose a subject (math, science, history, english, computer science): ").lower()

    if subject not in topics:
        print("Oops! I don't have that subject. Let's study math instead.")
        subject = "math"

    print(f"\nGreat, {name}! Here are some things to learn in {subject}:")
    for item in random.sample(topics[subject], 2):
        print("- " + item)

    print("\nAsk me any question about your subject, or type 'exit' to quit.")

    while True:
        question = input("Your question: ").lower()
        if question == "exit":
            print("Good luck, happy studying!")
            break
        if question in answers:
            print("Answer: " + answers[question])
        else:
            print("Sorry, I don't know that yet. Try another question!")

study_companion()
