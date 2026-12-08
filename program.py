

def es17(ls, k):
    contatore=0
    for parola in ls[:]:
        parola_low=parola.lower()
        for carattere in parola_low:
            if parola_low.count(carattere)>=k:
                ls.remove(parola)
                contatore+=1
                break
    return contatore
