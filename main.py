
from logic import *


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    rain = Symbol("rain")
    harry = Symbol("harry")
    dumbledore = Symbol("dumbledore")

    #sentence = Conditional(rain, harry)
    knowledge = And(
        Conditional(Not(rain), harry),
        And(
            Or(Not(harry), dumbledore),
            And(
                Not(And(harry, dumbledore)),
                dumbledore
            )
        )
    )

    print(model_checking(knowledge, rain))


# See PyCharm help at https://www.jetbrains.com/help/pycharm/
