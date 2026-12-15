import csv


def membru_nou(membru_id: int, nume: str, oras: str, varsta: int) -> dict:
    pass


def descrie(membru: dict) -> str:
    pass


def prelungeste(antrenament: dict, minute: int) -> dict:
    pass


def citeste_antrenamente(nume_fisier: str) -> list:
    pass


def citeste_membri(nume_fisier: str) -> list:
    pass


def total_minute(antrenamente: list) -> int:
    pass


def medie_minute(antrenamente: list) -> float:
    pass


def total_pe(antrenamente: list, cheie: str) -> dict:
    pass


def membri_dupa_id(membri: list) -> dict:
    pass


def antrenamente_cu_membru(antrenamente: list, membri: list) -> list:
    pass


def total_pe_abonament(antrenamente: list, membri: list) -> dict:
    pass


def membri_fara_antrenamente(antrenamente: list, membri: list) -> list:
    pass


def categorie(membru: dict) -> str:
    pass


def total_pe_categorie(antrenamente: list, membri: list) -> dict:
    pass


def antrenamente_orfane(antrenamente: list, membri: list) -> list:
    pass


def raport(antrenamente: list, membri: list, fisier_iesire: str) -> None:
    pass
