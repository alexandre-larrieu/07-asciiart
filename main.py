import sys
sys.setrecursionlimit(2000)


def artcode_i(s: str) -> list[tuple[str, int]]:
    """Encode une chaîne de caractères par comptage des répétitions (version itérative).

    Args:
        s (str): Chaîne à encoder.

    Returns:
        list[tuple[str, int]]: Liste de tuples (caractère, occurrences).
    """
    if not s:
        return []

    encoded = []
    occurrences = 1

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            occurrences += 1
        else:
            encoded.append((s[i - 1], occurrences))
            occurrences = 1

    encoded.append((s[-1], occurrences))
    return encoded


def artcode_r(s: str) -> list[tuple[str, int]]:
    """Encode une chaîne de caractères par comptage des répétitions (version récursive).

    Args:
        s (str): Chaîne à encoder.

    Returns:
        list[tuple[str, int]]: Liste de tuples (caractère, occurrences).
    """
    if not s:
        return []

    current_char = s[0]
    occurrences = 1
    i = 1
    while i < len(s) and s[i] == current_char:
        occurrences += 1
        i += 1

    return [(current_char, occurrences)] + artcode_r(s[i:])


def main() -> None:
    """Point d'entrée principal du programme."""
    print("=== ASCII Art Encoder ===")
    print("1. Itératif")
    print("2. Récursif")
    choix = input("Votre choix (1/2) : ")
    chaine = input("Entrez la chaîne à encoder : ")

    if choix == "1":
        resultat = artcode_i(chaine)
    elif choix == "2":
        resultat = artcode_r(chaine)
    else:
        print("Choix invalide.")
        return

    algo = "itératif" if choix == "1" else "récursif"
    print(f"\nRésultat ({algo}) : {resultat}")


if __name__ == "__main__":
    main()
