from dataclasses import dataclass, asdict
import json


@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    # TODO 1 : valider la note (entre 0 et 10)
    # TODO 2 : to_json()
    # TODO 3 : est_classique()
    # TODO 4 (extension) : comparaison par note
    # TODO 5 (extension) : from_json(chaine)
    # TODO 6 (extension) : serialisation d'une liste de films