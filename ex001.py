# Crie um script em Python que declare duas variáveis, nível de acesso do usuário e porta destravada, respectivamente dos tipos inteiro e booleano. Em seguida, escreva uma estrutura condicional que verifique se o nível de acesso é maior ou igual a cinco. Se for, altere a variável porta destravada para indicar que ela está está destravada e imprima a mensagem “acesso liberado”. Caso contrário, imprima “Acesso negado: Permissão insuficiente”.

porta_destravada = False
nivel_acesso = (int(input("Digite o nível de acesso do usuário: ")))

if nivel_acesso >= 5:
    porta_destravada = True
    print("Acesso Liberado.")
else:
    print("Acesso Negado: permissão insuficiente.")