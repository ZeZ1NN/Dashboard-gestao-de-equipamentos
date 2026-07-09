print("sistemas de compras")
total = 0 
continuar = True
while continuar:
    produto = input("informe o nome do produto a ser comprado:")
    if produto == "":
        print("nome do produto invalido, tente novamente")
        continue
    
    while True:
        try:
            valor = float(input("informe o valor unitario do produto:"))
            if valor <= 0:
                print("o valor deve ser maior que 0, tente novamente")
            else:
                break
        except ValueError:
            print("valor do produto invalido, tente novamente")
    
    while True: 
        try:
            quantidade = int(input("informe a quantidade do produto comprada:"))
            if quantidade <= 0:
                print("a quantidade deve ser maior que 0, tente novamente")
            else:
                break
        except ValueError:
            print("quantidade do produto invalida, tente novamente")
    
    total += valor * quantidade
    resposta = input("produto inserido com sucesso, deseja comprar outro produto? (sim/não):")
    if resposta == "não":
        continuar = False

print(f"o valor total da compra é: R${total:.2f}")


                 