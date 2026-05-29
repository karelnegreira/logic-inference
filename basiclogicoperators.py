# basiclogicoperators.py

class Logic:
    @staticmethod
    def AND(p, q):
        """Logical AND"""
        return p and q

    @staticmethod
    def OR(p, q):
        """Logical OR"""
        return p or q

    @staticmethod
    def NOT(p):
        """Logical NOT"""
        return not p

    @staticmethod
    def CONDITIONAL(p, q):
        """
        Logical Conditional (Implication)
        p → q is equivalent to ¬p ∨ q
        """
        return (not p) or q

    @staticmethod
    def BICONDITIONAL(p, q):
        """
        Logical Biconditional
        p ↔ q is true when both have same truth value
        """
        return p == q


# Example usage
if __name__ == "__main__":
    p = True
    q = False

    print("p AND q:", Logic.AND(p, q))
    print("p OR q:", Logic.OR(p, q))
    print("NOT p:", Logic.NOT(p))
    print("p → q:", Logic.CONDITIONAL(p, q))
    print("p ↔ q:", Logic.BICONDITIONAL(p, q))