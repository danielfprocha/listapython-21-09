# Modelagem de dispositivo inteligente: Crie uma classe chamada LumináriaSmart, que deve possuir os atributos que representam o id do dispositivo, se ela está ligada e a intensidade que deve variar entre 0 e 100, com valor padrão zero. Crie um método que inverte o estado atual da luminária, ou seja, se estiver ligada ela deve desligar e vice-versa. Faça uma função para ajustar a intensidade, garantindo que o valor não seja menor do que 0 e nem maior do que 100. Crie uma instância da classe, chame os métodos para ligar a luminária e ajustar a intensidade para 75%, e imprima o estado final do objeto.

from LuminariaSmart import LuminariaSmart

luminaria = LuminariaSmart('0001', True, 75)

luminaria.ajustar_intensidade(75)
luminaria.inverter()

print(luminaria.esta_ligada)
print(luminaria.intensidade)