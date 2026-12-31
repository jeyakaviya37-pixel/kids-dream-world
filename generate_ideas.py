import random

ideas = [
    "A Magical Princess Adventure",
    "Cute Animals Learning Colors",
    "The Little Bunny's Happy Day",
    "Funny Cartoon Friends",
    "A Magical Forest Story",
    "Learn Numbers with Cute Animals",
    "The Little Cat's Adventure"
]

def generate_idea():
    idea = random.choice(ideas)
    print("Kids Dream World Video Idea:")
    print(idea)
    print("\nSubscribe to Kids Dream World!")

if __name__ == "__main__":
    generate_idea()
