# -------------------
# Symbols
# -------------------
from logic import *

#Position 1
red1 = Symbol('red1')
blue1 = Symbol('blue1')
green1 = Symbol('green1')

#Position 2
red2 = Symbol('red2')
blue2 = Symbol('blue2')
green2 = Symbol('green2')

#Position 3
red3 = Symbol('red3')
blue3 = Symbol('blue3')
green3 = Symbol('green3')

# -------------------
# Knowledge Base
# -------------------
knowledge = And(
    # Exactly one color in position 1
    Or(red1, blue1, green1),
    Not(And(red1, blue1)),
    Not(And(red1, green1)),
    Not(And(blue1, green1)),

    # Exactly one color in position 2
    Or(red2, blue2, green2),
    Not(And(red2, blue2)),
    Not(And(red2, green2)),
    Not(And(blue2, green2)),

    # Exactly one color in position 3
    Or(red3, blue3, green3),
    Not(And(red3, blue3)),
    Not(And(red3, green3)),
    Not(And(blue3, green3)),

    # exactly one constraints

    Not(red1),
    Not(green1),     # forces blue1

    green2,

    Not(blue3),
    Not(green3),     # forces red3
)

symbols = [
    red1, blue1, green1,
    red2, blue2, green2,
    red3, blue3, green3
]

print("Mastermind solutions\n")

def check_knowledge(knowledge):
    for symbol in symbols:
        if model_checking(knowledge, symbol):
            print(f"{symbol}: TRUE")
        elif model_checking(knowledge, Not(symbol)):
            print(f"{symbol}: FALSE")
        else:
            print(f"{symbol}: UNKNOWN")


check_knowledge(knowledge)