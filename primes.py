from math import sqrt


def isprime(n):        #vérifie si n est un nombre premier
    p=0
    if n<2:
        
    for i in range (2,sqrt(n)+1):
        if n % i == 0:
            p=p+1
    if p == 0:
        return True
    else:
        return False        


def main():            #affiche les nombres premiers inférieurs à 100
    L = []
    for n in range(100):
        if isprime(n) == True:
            L.append(n)
    print("les nombres premiers inférieurs à cent sont",L)


if __name__ == "__main__":
    main()
