from math import sqrt      # importation de la fonction sqrt

def isprime(n):              # teste si n est un nombre premier
   
    if n < 2:              # les entiers < 2 ne sont pas premiers
        return False
    for i in range (2,n-1): # on teste les diviseurs de 2 à n-1
        if n % i == 0:      # si i divise n, n n'est pas premier
            return False
    return True


def main():             # fonction principale

    for n in range(100):
        if isprime(n):          #   si n est premier
            print(n, end=", ")

    print()


if __name__ == "__main__":
    main()
