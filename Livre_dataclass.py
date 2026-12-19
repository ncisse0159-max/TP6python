from dataclasses import dataclass, asdict, replace
import json


@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    # Extension 1 : nouveau livre avec un prix reduit (l'original ne change pas)
    def promo(self, prix_reduit):
        return replace(self, prix=prix_reduit)

    # Extension 2 : reconstruire un Livre a partir d'une chaine JSON
    @classmethod
    def from_json(cls, chaine):
        donnees = json.loads(chaine)
        return cls(**donnees)

    # Extension 3 : comparaison selon le prix (ordre croissant)
    def __lt__(self, autre):
        return self.prix < autre.prix


if __name__ == "__main__":
    livre = Livre("1984", "George Orwell", 1949, 9.90)
    print(livre.to_json())

    # Test de promo
    livre_promo = livre.promo(7.50)
    print(livre.prix, livre_promo.prix)

    # Test du chargement JSON
    copie = Livre.from_json(livre.to_json())
    print(copie == livre)

    # Test de la comparaison par prix
    l1 = Livre("Le Petit Prince", "Antoine de Saint-Exupéry", 1943, 6.50)
    l2 = Livre("Dune", "Frank Herbert", 1965, 12.00)
    print(l1 < l2)
    for l in sorted([l2, livre, l1]):
        print(l.titre, l.prix)

    # Test de l'immutabilite
    try:
        livre.prix = 5
    except Exception as e:
        print("Erreur:", type(e).__name__)