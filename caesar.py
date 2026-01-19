
intercepted_message = 'fytgpcdtep op dspcmczzvp'

def encrypt(clear_text, key):
    cipher_text = ""
    for char in clear_text:
        if char.isalpha():  # Vérifie si c'est une lettre
            shift = ord('a') if char.islower() else ord('A')  # ASCII: 'a'=97, 'A'=65
            # Applique le décalage et gère le retour en début d'alphabet
            encrypted_char = chr((ord(char) - shift + key) % 26 + shift)
            cipher_text += encrypted_char
        else:
            cipher_text += char  # Garde les espaces et ponctuation
    return cipher_text


def decrypt(cipher_text, key):
    clear_text = ""
    for char in cipher_text:
        if char.isalpha():
            shift = ord('a')
            # Décalage inverse
            decrypted_char = chr((ord(char) - shift - key) % 26 + shift)
            clear_text += decrypted_char
        else:
            clear_text = clear_text + char
    return clear_text

def brute_force( intercepted_message ):
    brute_force_dict = {}
    # Tester toutes les clés possibles (0 à 25)
    for key in range(26):
        message = decrypt(intercepted_message, key)
        brute_force_dict[key] = message
    return brute_force_dict
