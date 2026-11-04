import random

from math import sqrt


def is_prime(n: int) -> bool:
    """
    判断给定的数字 n 是不是素数

    n(int): 需要判断的数字

    return(bool): 返回是否为素数
    """
    if n < 2:
        return False
    for i in range(2, int(sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def mod_inverse(a: int, m: int) -> int:
    """
    求 a 模 m 的乘法逆元 (a * x = 1 mod m)

    a(int): 需要求逆元的数字
    m(int): 模数

    return(int): 返回逆元
    """
    return pow(a, -1, m)


class rsa:
    def __init__(self, p: int, q: int, e: int):
        self.p = p
        self.q = q
        self.n = p * q
        self.e = e
        self.phi = (p - 1) * (q - 1)

    def encrypt(self, plaintext: int) -> int:
        """
        RSA 加密

        plaintext(int): 需要加密的明文数字

        return(int): 返回加密后的密文数字
        """
        return pow(plaintext, self.e, self.n)

    def decrypt(self, ciphertext: int) -> int:
        """
        RSA 解密

        ciphertext(int): 需要解密的密文数字

        return(int): 返回解密后的明文数字
        """
        d = mod_inverse(self.e, self.phi)
        return pow(ciphertext, d, self.n)


class elgamal:
    def __init__(self, p: int, g: int, x: int):
        self.p = p
        self.g = g
        self.x = x
        self.y = pow(g, x, p)

    def encrypt(self, plaintext: int) -> tuple[int, int]:
        """
        ElGamal 加密

        plaintext(int): 需要加密的明文数字

        return(tuple): 返回加密后的密文元组 (c1, c2)
        """
        k = random.randint(1, self.p - 2)
        c1 = pow(self.g, k, self.p)
        c2 = (plaintext * pow(self.y, k, self.p)) % self.p
        return (c1, c2)

    def decrypt(self, ciphertext: tuple[int, int]) -> int:
        """
        ElGamal 解密

        ciphertext(tuple): 需要解密的密文元组 (c1, c2)

        return(int): 返回解密后的明文数字
        """
        c1, c2 = ciphertext
        s = pow(c1, self.x, self.p)
        s_inv = mod_inverse(s, self.p)
        plaintext = (c2 * s_inv) % self.p
        return plaintext
