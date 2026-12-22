from dataclasses import dataclass, asdict
import json


@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):
        for nom in ("titre", "realisateur"):
            valeur = getattr(self, nom)
            if not isinstance(valeur, str):
                raise TypeError(f"{nom} doit être une chaîne.")
            if not valeur.strip():
                raise ValueError(f"{nom} ne doit pas être vide.")
        if type(self.annee) is not int:
            raise TypeError("annee doit être un entier.")
        if self.annee < 1888:
            raise ValueError("annee doit être au moins 1888.")
        if type(self.note) not in (int, float):
            raise TypeError("note doit être un nombre.")
        if not 0 <= self.note <= 10:
            raise ValueError("note doit être entre 0 et 10.")
        object.__setattr__(self, "note", float(self.note))

    def __lt__(self, autre):
        if not isinstance(autre, Film):
            return NotImplemented
        return self.note < autre.note

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    @classmethod
    def from_json(cls, texte):
        return cls(**json.loads(texte))

    def est_classique(self):
        return self.annee < 2000


def favoris_to_json(films):
    return json.dumps([asdict(film) for film in films], ensure_ascii=False)


if __name__ == "__main__":
    favoris = [
        Film("Inception", "Christopher Nolan", 2010, 8.8),
        Film("Le Parrain", "Francis Ford Coppola", 1972, 9.2),
    ]
    for film in sorted(favoris):
        print(film.to_json(), film.est_classique())
    print(favoris_to_json(favoris))