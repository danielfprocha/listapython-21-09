def calcular_temperatura(temperaturas):
    temperatura_total = 0
    temp_acima_30 = 0

    for temperatura in temperaturas:
        temperatura_total += temperatura

        if temperatura > 30.0:
            temp_acima_30 += 1

    temperatura_media = temperatura_total / 5

    return temperatura_media, temp_acima_30