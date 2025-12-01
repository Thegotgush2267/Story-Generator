import random
import pygame
import sys, os

def resource_path(relative):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative)
    return os.path.join(os.path.abspath("."), relative)

pygame.init()

pygame.mixer.init()

# Load music safely (works in EXE)
music_path = resource_path("game music.opus")
pygame.mixer.music.load(music_path)
pygame.mixer.music.play()

name = input("Enter a name: ")
if name == "Adolf":
    name = "Bob"
    print("Name 'Adolf' was replaced with 'Bob'.")
place = input("Enter a place: ")
if place == "north korea":
    place = "canada"
    print("Place 'north korea' was replaced with 'canada'.")
animal = input("Enter an animal: ")
if animal == "human":
    animal = "dog"
    print("Animal 'human' was replaced with 'dog'.")
ing_verb = input("Enter a verb that ends with -ing: ")
adjective = input("Enter an adjective: ")

if adjective.lower() == "black":
    adjective = "dark"
    print("Adjective 'black' was replaced with 'dark' bcuz you very racist .")
food = input("Enter a food: ")

templates = [
    f"One day, {name} went to {place} and found a {adjective} {animal} {ing_verb} near some {food}.",
    f"{name} arrived at {place} and discovered a {adjective} {animal} {ing_verb} by the {food}.",
    f"While visiting {place}, {name} bumped into a {adjective} {animal} that was {ing_verb} and smelled like {food}.",
    f"{name} couldn't believe their eyes in {place}: a {adjective} {animal} {ing_verb} on top of a pile of {food}.",
    f"In the middle of {place}, a {animal} — odd and {adjective} — was {ing_verb} next to some {food} as {name} watched.",
    f"Legend has it that in {place} a {adjective} {animal} appears {ing_verb} whenever there is {food}; today {name} witnessed it.",
]

story = random.choice(templates)

print("Here is your story:", story)
pygame.time.wait(5000)
print("Thank You for playing Gehana story maker!")

# if your wondering you can use and momodify
# just make sure to give credit to beige29 on discord
