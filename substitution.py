import secrets
from binascii import hexlify
import textwrap


print("***  Fonction 4 " ) 
def freq_text( clear_text:str )->list:
  freq = {}
  for letter in clear_text:
    ...
  return sorted(freq.items(), key=lambda item : item[1], reverse=True)
  
print( "*** Fonction 5" )
def freq_cipher( encrypted_text:bytes ) ->list:
  freq = {}
  for index in range(len(encrypted_text)):
    if index%2 == 0:
      ...
  return sorted(freq.items(), key=lambda item : item[1], reverse=True)

print( "*** Fonction 6")
def build_decryption_key( freq_clear_text:list, freq_cipher_text:list, key_size:int):
  decryption_key = {}
    ...
  return decryption_key

print( "*** Fonction 7")
def guess_clear_text( encrypted_text:bytes, decryption_key:dict )  -> str:
  clear_text = ""
  for index in range(len(encrypted_text)):
    if index%2 == 0:
      ...
  return clear_text

if __name__ == '__main__':
  with open( "cipher_text_1.bin", 'br') as f:
     cipher_text_1 = f.read( )
  with open( "cipher_text_2.bin", 'br') as f:
     cipher_text_2 = f.read( )
  with open( "text_hugo.txt", 'r') as f:
     clear_text_hugo = f.read( )
  
  print("*** Question 4 " ) 
  freq_hugo = freq_text( clear_text_hugo) 
  print( "freq_hugo: %s"%freq_hugo ) 
  
  print( "*** Question 5" )
  freq_cipher_text_1 = freq_cipher( cipher_text_1 )
  
  print( "*** Question 6")
  decryption_key = build_decryption_key(  freq_hugo, freq_cipher_text_1, 15 )
  print("decryption_key: %s"%decryption_key)

  print( "*** Question 7")
  clear_text_1 = guess_clear_text( cipher_text_1, decryption_key ) 
  print("clear_text_1: %s"%clear_text_1 )
  
  print( "*** Support au questionnaire Moodle (6b)" )
  freq_cipher_text_2 = freq_cipher( cipher_text_2 )
  decryption_key = build_decryption_key(  freq_hugo, freq_cipher_text_2, key_size=15 )
  print("decryption_key: %s"%decryption_key)
  clear_text_2 = guess_clear_text( cipher_text_2, decryption_key ) 
  print("clear_text_2: %s"%clear_text_2 )
  
  print( "*** Support au questionnaire Moodle (6c)" )
  indice = "Anton Voyl n'arrivait pas à dormir"
  decryption_key = {}
  for index in range(len(indice)):
    bin_char = cipher_text_2[2 * index : 2 * index +  2 ]
    decryption_key[ bin_char ] = indice[ index ]  
  clear_text_2 = guess_clear_text( cipher_text_2, decryption_key ) 
  print("clear_text_2: %s"%clear_text_2 )

