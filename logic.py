
class Sentence:
    def evaluate(self, model):
        raise Exception("Nothing to evaluate")


class Symbol(Sentence):
    def __init__(self, name):
        self.name = name

    def evaluate(self, model):
        if self.name in model:
            return model[self.name]
        raise Exception(f"Symbol '{self.name}' has no assigned value")

    def __repr__(self):
        return self.name


class Not(Sentence):
    def __init__(self, operand):
        self.operand = operand

    def evaluate(self, model):
        return not self.operand.evaluate(model)

    def __repr__(self):
        return f"(¬{self.operand})"


class And(Sentence):
    def __init__(self, *operands):
        self.operands = operands

    def evaluate(self, model):
        return all(operand.evaluate(model) for operand in self.operands)

    def __repr__(self):
        return "(" + " ∧ ".join(str(op) for op in self.operands) + ")"


class Or(Sentence):
    def __init__(self, *operands):
        self.operands = operands

    def evaluate(self, model):
        return any(operand.evaluate(model) for operand in self.operands)

    def __repr__(self):
        return "(" + " ∨ ".join(str(op) for op in self.operands) + ")"


class Conditional(Sentence):
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def evaluate(self, model):
        return (not self.left.evaluate(model)) or self.right.evaluate(model)

    def __repr__(self):
        return f"({self.left} → {self.right})"


class Biconditional(Sentence):
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def evaluate(self, model):
        return self.left.evaluate(model) == self.right.evaluate(model)

    def __repr__(self):
        return f"({self.left} ↔ {self.right})"


def check_all(knowledge, query, symbols, model):
    """
        Recursively checks all possible truth assignments
        """

    if not symbols:
        # If knowledge is true in this model,
        # then query must also be true
        if knowledge.evaluate(model):
            return query.evaluate(model)
        return True

    remaining = symbols.copy()
    symbol = remaining.pop()

    # Assign True
    model_true = model.copy()
    model_true[symbol] = True

    # Assign False
    model_false = model.copy()
    model_false[symbol] = False

    return (
            check_all(knowledge, query, remaining, model_true)
            and
            check_all(knowledge, query, remaining, model_false)
    )

def model_checking(knowledge, query):
        """
        :Returns true if knowledge entails query
        """
        symbols = extract_symbols(knowledge) | extract_symbols(query)

        return check_all(
            knowledge,
            query,
            list(symbols),
            {}
        )

def extract_symbols(sentence):
    """
    Extract all symbols from a sentence
    """
    if isinstance(sentence, Symbol):
        return {sentence.name}

    elif isinstance(sentence, Not):
        return extract_symbols(sentence.operand)

    elif isinstance(sentence, And) or isinstance(sentence, Or):
        symbols = set()
        for operand in sentence.operands:
            symbols |= extract_symbols(operand)
        return symbols

    elif isinstance(sentence, Conditional) or isinstance(sentence, Biconditional):
        return extract_symbols(sentence.left) | extract_symbols(sentence.right)

    return set()
