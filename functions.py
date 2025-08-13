def calcula_media(df, x):
    soma = 0
    n = 0
    for valor in df[x]:
        soma += valor
        n += 1
    return soma / n if n > 0 else float('nan')