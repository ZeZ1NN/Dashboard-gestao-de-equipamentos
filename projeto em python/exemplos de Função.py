

def calcular_area_retangulo(largura, altura):
    return largura * altura

def calcular_perimetro_retangulo(largura, altura):
    return 2 * (largura + altura)

def mostrar_dados_retangulo(largura, altura, id_retangulo):
    print(f"\n --- Analise do retangulo {id_retangulo} ---")
    print(f"A area do retangulo {id_retangulo} é: {calcular_area_retangulo(largura, altura)}")

    print(f"o perimetro do retangulo {id_retangulo} é: {calcular_perimetro_retangulo(largura, altura)}")
    print("-" * 25)

def processar_retangulo():
    largura = float(input("Digite a largura do retangulo: "))   
    altura = float(input("Digite a altura do retangulo: "))
    id_retangulo = input("Digite o ID do retangulo: ")
    
    mostrar_dados_retangulo(largura, altura, id_retangulo)

    
processar_retangulo()
processar_retangulo()   
processar_retangulo()
