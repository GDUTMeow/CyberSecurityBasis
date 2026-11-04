from Crypto.Util.number import bytes_to_long, getPrime, long_to_bytes
from util import elgamal, rsa

if __name__ == "__main__":
    rsa_cipher = rsa(p=getPrime(2048), q=getPrime(2048), e=65537)
    plaintext = "Hello World!"
    plaintext_int = bytes_to_long(plaintext.encode())
    ciphertext_int = rsa_cipher.encrypt(plaintext_int)
    decrypted_text = long_to_bytes(rsa_cipher.decrypt(ciphertext_int)).decode()
    print("RSA Cipher with p=47, q=71, e=79")
    print("Plaintext:", plaintext)
    print("Ciphertext:", ciphertext_int)
    print("Decrypted Text:", decrypted_text)

    elgamal_cipher = elgamal(p=getPrime(2048), g=2, x=127)
    plaintext = "Hello World!"
    plaintext_int = bytes_to_long(plaintext.encode())
    ciphertext_tuple = elgamal_cipher.encrypt(plaintext_int)
    decrypted_text = long_to_bytes(elgamal_cipher.decrypt(ciphertext_tuple)).decode()
    print("ElGamal Cipher with p=467, g=2, x=127")
    print("Plaintext:", plaintext)
    print("Ciphertext:", ciphertext_tuple)
    print("Decrypted Text:", decrypted_text)
