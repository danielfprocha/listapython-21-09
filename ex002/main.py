# Crie uma função responsável por analisar temperaturas, que recebe como parâmetro uma lista de números ponto flutuante, representando leituras de temperatura de um dia inteiro (ex. [22.5, 25.0, 31.2, 28.4, 19.8]). A função deve percorrer a lista e calcular:
# (a) A temperatura média do dia.
# (b) Quantas vezes a temperatura ultrapassou 30.0 graus (alerta de calor). 
# A função deve retornar os dois valores, e o main deve imprimi-los na tela de forma amigável.

import calculo

temperaturas = [22.5, 25.0, 31.2, 28.4, 19.8]

temp_media, qtde_acima_30 = calculo.calcular_temperatura(temperaturas)

print (f"Temperatura Média: {temp_media}°C")
print (f"Quantidade de vezes que a temperatura ultrapassou 30,0°C: {qtde_acima_30}")