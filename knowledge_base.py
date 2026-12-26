from engine import Predicat, Regula


def get_reguli_paralelism():
    # Teorema 1: Paralelismul dreptelor în plan/spațiu (relație de echivalență).
    return [
        Regula(
            "P1_Simetrie",
            [Predicat("Paralel", ("?x", "?y"))],
            Predicat("Paralel", ("?y", "?x")),
            "Simetria paralelismului: dacă x ∥ y, atunci y ∥ x."
        ),
        Regula(
            "P2_Tranzitivitate",
            [
                Predicat("Paralel", ("?x", "?y")),
                Predicat("Paralel", ("?y", "?z"))
            ],
            Predicat("Paralel", ("?x", "?z")),
            "Tranzitivitatea paralelismului: dacă x ∥ y și y ∥ z, atunci x ∥ z."
        ),
    ]


def get_reguli_divizibilitate():
    # Teorema 2: Antisimetria ciclului de divizibilitate => dacă a | b, b | c și c | a, atunci toate numerele sunt egale.
    return [
        Regula(
            "D1_Tranzitivitate",
            [
                Predicat("Divide", ("?x", "?y")),
                Predicat("Divide", ("?y", "?z"))
            ],
            Predicat("Divide", ("?x", "?z")),
            "Tranzitivitatea divizibilității: dacă x | y și y | z, atunci x | z."
        ),
        Regula(
            "D2_Antisimetrie",
            [
                Predicat("Divide", ("?x", "?y")),
                Predicat("Divide", ("?y", "?x"))
            ],
            Predicat("Egal", ("?x", "?y")),
            "Antisimetria în N*: dacă x | y și y | x, atunci x = y."
        ),
        Regula(
            "D3_Egal_Simetrie",
            [Predicat("Egal", ("?x", "?y"))],
            Predicat("Egal", ("?y", "?x")),
            "Simetria egalității: dacă x = y, atunci y = x."
        ),
        Regula(
            "D4_Egal_Tranzitiv",
            [
                Predicat("Egal", ("?x", "?y")),
                Predicat("Egal", ("?y", "?z"))
            ],
            Predicat("Egal", ("?x", "?z")),
            "Tranzitivitatea egalității: dacă x = y și y = z, atunci x = z."
        ),
    ]
