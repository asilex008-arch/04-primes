from math import sqrt


def isprime(n):
    if n<2:
        return False 
    for i in range (2,int(sqrt(n))+1):
        if n % i == 0:
            return False
    return True   


def main():
    L = []
    for n in range(100):
        if isprime(n) == True:
            L.append(n)
    print(" ".join(str(x) for x in L))


if __name__ == "__main__":
    main()
