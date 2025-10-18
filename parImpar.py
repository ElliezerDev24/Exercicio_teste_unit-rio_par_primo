#função eh_par(n) que retorna True se o número for par e False caso contrário.
def eh_par(n):
    return n % 2 == 0

#Função eh_primo(n) que retorna True se o número for primo e False caso contrário.
def eh_primo(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

