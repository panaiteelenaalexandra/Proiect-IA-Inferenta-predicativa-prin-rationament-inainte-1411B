from dataclasses import dataclass
from typing import List, Dict, Tuple, Set, Optional


@dataclass(frozen=True)
class Predicat:
    # Reprezintă un predicat din logica de ordinul I
    nume: str
    argumente: Tuple[str, ...]

    def __str__(self) -> str:
        return f"{self.nume}({', '.join(self.argumente)})"


@dataclass
class Regula:
    # Reprezintă o regulă de forma: premisa1 ∧ premisa2 => concluzie
    id_regula: str
    premise: List[Predicat]
    concluzie: Predicat
    descriere: str = ""

    def __str__(self) -> str:
        prem_str = " ∧ ".join(str(p) for p in self.premise)
        return f"[{self.id_regula}] {prem_str}  ⇒  {self.concluzie}"


def este_variabila(termen: str) -> bool:
    # Variabilele sunt identificate prin prefixul '?'
    return termen.startswith("?")


def aplica_substitutie(predicat: Predicat, theta: Dict[str, str]) -> Predicat:
    # Aplicăm o substituție theta (dict var -> constanta) asupra unui predicat
    noi_arg = tuple(theta.get(arg, arg) for arg in predicat.argumente)
    return Predicat(predicat.nume, noi_arg)

def unifica_atomi(
    sablon: Predicat,
    fapt: Predicat,
    theta: Dict[str, str]
) -> Optional[Dict[str, str]]:
    # Încercăm să unificăm un predicat din premisa unei reguli (sablon) cu un fapt concret din baza de fapte, pornind de la substituția curentă theta.
    if sablon.nume != fapt.nume or len(sablon.argumente) != len(fapt.argumente):
        return None

    nou_theta = dict(theta)
    for t_sablon, t_fapt in zip(sablon.argumente, fapt.argumente):
        if este_variabila(t_sablon):
            if t_sablon in nou_theta:
                if nou_theta[t_sablon] != t_fapt:
                    return None
            else:
                nou_theta[t_sablon] = t_fapt
        else:
            if t_sablon != t_fapt:
                return None

    return nou_theta


def potriveste_premise(
    premise: List[Predicat],
    baza_fapte: List[Predicat],
    theta: Optional[Dict[str, str]] = None
) -> List[Tuple[Dict[str, str], List[Predicat]]]:
    # Găsim toate substituțiile posibile theta astfel încât toate premisele unei reguli să fie satisfăcute simultan de fapte din baza de fapte.
    if theta is None:
        theta = {}

    if not premise:
        return [(theta, [])]

    prima_premisa = premise[0]
    restul_premiselor = premise[1:]
    rezultate = []

    for fapt in baza_fapte:
        theta_extins = unifica_atomi(prima_premisa, fapt, theta)
        if theta_extins is not None:
            for sub_final, fapte_rest in potriveste_premise(restul_premiselor, baza_fapte, theta_extins):
                rezultate.append((sub_final, [fapt] + fapte_rest))

    return rezultate
