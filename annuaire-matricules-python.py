from numpy import array

def saisir():
    n = 0
    while not (5 <= n <= 50):
        n = int(input("Nombre d'élèves (5-50) : "))
    return n

def existe(x, T, n):
    trouve = False
    i = -1
    while (not trouve) and (i != n - 1):
        i = i + 1
        if T[i] == x:
            trouve = True
    return trouve

def remplir(T, n):
    for i in range(n):
        ok = False
        while not ok:
            T[i] = int(input(f"Matricule {i + 1} : "))
            if not (10000 <= T[i] <= 99999):
                print("⚠️ Le matricule doit avoir 5 chiffres (10000 à 99999)")
            elif existe(T[i], T, i):
                print("⚠️ Ce matricule a déjà été saisi")
            else:
                ok = True

def tri_insertion(T, n):
    for i in range(1, n):
        tmp = T[i]
        j = i
        while j > 0 and T[j - 1] > tmp:
            T[j] = T[j - 1]
            j = j - 1
        T[j] = tmp

def afficher(T, n):
    print("Annuaire trié :", end=" ")
    for i in range(n):
        print(T[i], end=" ")
    print()

def recherche_d(T, n, v):
    a = 0
    b = n - 1
    trouve = False
    while (a <= b) and (not trouve):
        m = (a + b) // 2
        if T[m] == v:
            trouve = True
        elif T[m] > v:
            b = m - 1
        else:
            a = m + 1
    return trouve

# Programme principal
n = saisir()
T = array([int()] * n)
remplir(T, n)
tri_insertion(T, n)
afficher(T, n)

# Boucle de recherches successives
v = -1
while v != 0:
    v = int(input("\nMatricule à rechercher (0 pour quitter) : "))
    if v != 0:
        if recherche_d(T, n, v):
            print(f"✅ Le matricule {v} existe dans l'annuaire.")
        else:
            print(f"❌ Le matricule {v} n'existe pas dans l'annuaire.")

print("Au revoir !")