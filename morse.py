"""
Défi GalsenPython 🔥
Thème : Cryptographie en Python — Code Morse

🎯 Objectif :
    Compléter ce programme pour qu’il puisse :
        ✅ Encoder un texte (A–Z, 0–9) en code Morse
        ✅ Décoder un message Morse en texte clair

💡 Indices :
    - Utilise les dictionnaires Python
    - Regarde du côté des méthodes .split() et .join()
    - Le symbole '/' servira à séparer les mots
"""

# ==========================
# Dictionnaire Morse
# ==========================
MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..',
    'E': '.', 'F': '..-.', 'G': '--.', 'H': '....',
    'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.',
    'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...',
    '8': '---..', '9': '----.',
    ' ': '/'  # Séparateur de mots
}

# Dictionnaire inverse pour décodage
MORSE_TO_TEXT = {v: k for k, v in MORSE_CODE_DICT.items()}


# ==========================
# Fonctions à compléter
# ==========================

def encode_to_morse(message: str) -> str:
    """
    Encode un message texte en code Morse.
    Exemple : "HELLO" → ".... . .-.. .-.. ---"
    """
    encoded_message = []

    for char in message.upper():
        # TODO : récupérer le code Morse correspondant à chaque caractère
        # Indice : MORSE_CODE_DICT.get(char)
        pass  # à remplacer par votre code

    # TODO : renvoyer la chaîne complète séparée par des espaces
    # Indice : ' '.join(encoded_message)
    return ""  # à modifier


def decode_from_morse(morse_message: str) -> str:
    """
    Décode un message Morse en texte clair.
    Exemple : ".... . .-.. .-.. ---" → "HELLO"
    """
    decoded_message = []

    # TODO : découper la chaîne Morse avec .split(' ')
    morse_chars = []  # à remplacer

    for symbol in morse_chars:
        # TODO : gérer le cas du séparateur '/' (espace)
        # TODO : traduire chaque symbole en lettre avec MORSE_TO_TEXT.get(symbol)
        pass  # à remplacer

    # TODO : renvoyer le message complet avec ''.join(decoded_message)
    return ""  # à modifier


# ==========================
# Programme principal
# ==========================
if __name__ == "__main__":
    print("=== Défi GalsenPython : Encodeur / Décodeur Morse ===")
    choix = input("Tapez 'E' pour encoder ou 'D' pour décoder : ").strip().upper()

    if choix == 'E':
        texte = input("Entrez le message à encoder : ")
        print("→ Résultat :", encode_to_morse(texte))

    elif choix == 'D':
        morse = input("Entrez le message Morse à décoder : ")
        print("→ Résultat :", decode_from_morse(morse))

    else:
        print("Choix invalide. Essayez encore !")
