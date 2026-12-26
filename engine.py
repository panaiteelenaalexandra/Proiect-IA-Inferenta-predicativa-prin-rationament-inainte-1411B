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