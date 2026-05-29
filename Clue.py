from logic import *

# -------------------
# Symbols (Suspects)
# -------------------

harry = Symbol('Harry')
ron = Symbol('Ron')
hermione = Symbol('Hermione')


# -------------------
# Rooms
# -------------------
library = Symbol('library')
kitchen = Symbol('kitchen')
hall = Symbol('hall')


# -------------------
# Weapons
# -------------------
wand = Symbol('wand')
poison = Symbol('poison')
rope = Symbol('rope')

# -------------------
# Knowledge Base
# -------------------

knowledge = And(
# One suspect
Or(harry, ron, hermione),
            Not(And(harry, ron)),
            Not(And(harry, hermione)),
            Not(And(ron, hermione)),

                # Exactly one room
            Or(library, kitchen, hall),
            Not(And(library, kitchen)),
            Not(And(library, hall)),
            Not(And(kitchen, hall)),

                # Exactly one weapon
            Or(wand, poison, rope),
            Not(And(wand, poison)),
            Not(And(wand, rope)),
            Not(And(poison, rope)),

    # Clues
    Not(harry),          # Harry is innocent
    Not(kitchen),        # Crime not in kitchen
    Not(poison),         # Poison not used

    Conditional(ron, hall),      # If Ron did it, it happened in hall
    Conditional(hermione, rope), # If Hermione did it, rope was used

    library               # Crime happened in library
)



# -------------------
# Check conclusions
# -------------------

symbols = [
    harry, ron, hermione,
    library, kitchen, hall,
    wand, poison, rope
]

print("Mystery solutions")

def check_knowledge(knowledge):
    for symbol in symbols:
        if model_checking(knowledge, symbol):
            print(f"{symbol}: TRUE")
        elif model_checking(knowledge, Not(symbol)):
            print(f"{symbol}: FALSE")
        else:
            print(f"{symbol}: UNKNOWN")


check_knowledge(knowledge)
