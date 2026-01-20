
intercepted_message = 'fytgpcdtep op dspcmczzvp'

def encrypt(clear_text, key):
    cipher_text = ""
    clear_text = clear_text.lower()  # conversion en miniscusle obligatoire
    for char in clear_text:
        if 'a' <= char <= 'z':
            shifted = (ord(char) - ord('a') + key) % 26
            cipher_text += chr(shifted + ord('a'))
        else:
            cipher_text += char  # espaces, ponctuation
    return cipher_text


def decrypt(cipher_text, key):
    clear_text = ""
    for char in cipher_text:
        if 'a' <= char <= 'z':
            shifted = (ord(char) - ord('a') - key) % 26
            clear_text += chr(shifted + ord('a'))
        elif 'A' <= char <= 'Z':
            shifted = (ord(char) - ord('A') - key) % 26
            clear_text += chr(shifted + ord('A'))
        else:
            clear_text += char
    return clear_text

def brute_force( intercepted_message ):
    brute_force_dict = {}
    for key in range(26):  # toutes les clés possibles
        clear_text = decrypt(intercepted_message, key)
        brute_force_dict[key] = clear_text
    return brute_force_dict
