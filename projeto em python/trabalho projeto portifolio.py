import json
import os 

#função para todos os comandos utilizaveis no sistema .
def comandos():
    print(
        "COMANDOS DISPONIVEIS:"
        "\nABOUT - Sobre o programa"
        "\nADD - Adicionar equipamentos"
        "\nLIST - Listar equipamentos"
        "\nUPDATE - Atualizar equipamentos"
        "\nDELETE - Deletar equipamentos"
        "\nSTATS - Exibir estatisticas dos equipamentos"
        "\nSEARCH - Buscar equipamentos por nome"
        "\nQUIT - Sair do programa")

#função para saber sobre o projeto e o autor (jose elias) do projeto.
def about():
    print(" Projeto realizado pelo: Aluno José Elias Neto, \n" 
    "do curso de Analise e Desenvolvimento de Sistemas, \n" 
    "com o objetivo de criar um programa para gerenciar \n"
    "equipamentos industriais, permitindo adicionar, listar, atualizar, deletar equipamentos, \n" 
    " ver o Status dos equipamentos e procura-los, \n" 
    "bem como salvar os dados em um arquivo JSON para persistencia.")

#função para encontrar um equipamento pelo nome, retornando o equipamento se encontrado ou None se não encontrado.
def encontrar_equipamento(equipamentos, nome_equipamento):
    for equipamento in equipamentos:
        if equipamento["nome"] == nome_equipamento:
            return equipamento
    return None

#função para adicionar equipamentos, com o nome e o valor. Tambem adicionará automaticamente a conclusão e o historico de mudanças.
def add_equipamentos(equipamentos):
    try:
        quantidade = int(input("Quantos equipamentos deseja adicionar? "))
        if quantidade <= 0:
            print("Quantidade invalida. Digite um numero inteiro positivo.")
            return
    except ValueError:
        print("Informação invalida. Digite um numero inteiro.")
        return
            

    for i in range(quantidade):
        print("Cadastrando equipamento", i + 1)

        nome = input("Digite o nome do equipamento: ")
        try: 
            valor = float(input("Digite o valor do equipamento: R$ "))
            if valor < 0:
                print("Valor invalido. Digite um numero positivo para o valor.")
                return
        
        except ValueError:
            print("informação invalida. Digite um numero valido para o valor.")
            return
        
        equipamento = {
            "nome": nome,
            "valor": valor,
            "conclusao": False,
            "historico": []
        }

        equipamentos.append(equipamento)
        print("Equipamento adicionado com sucesso!")

#função para listar todos os equipamentos com as demais informações adicionadas no comando "Add"
def list_equipamentos(equipamentos):
    if len(equipamentos) == 0:
        print("Nao tem equipamentos cadastrados")
    else:
        total = 0
        print("----------------------")
        print("Equipamentos cadastrados:")
        print("----------------------")

        for i in range(len(equipamentos)):
            print("Numero:", i + 1)
            print("Nome:", equipamentos[i]["nome"])
            print("Valor: R$", equipamentos[i]["valor"])

            total = total + equipamentos[i]["valor"]

            if equipamentos[i]["conclusao"] == False:
                print("Conclusao: Em andamento")
            else:
                print("Conclusao: Concluido")

            print("Historico:", equipamentos[i]["historico"])
            print("----------------------")

        print("Valor total dos equipamentos: R$", total)
        print("----------------------")

#função para mostrar os nomes dos equipamentos cadastrados, utilizada para os comandos "Update" e "Delete"
#para facilitar a escolha do equipamento a ser atualizado ou deletado.
def mostrar_nomes_equipamentos(equipamentos):
    print("Equipamentos cadastrados:")

    for i in range(len(equipamentos)):
        print(i + 1, "-", equipamentos[i]["nome"])

#função para atualizar as informações do equipamento, podendo alterar o nome, o valor ou a conclusão do equipamento, 
#e adicionando ao historico as mudanças realizadas.
def update_equipamento(equipamentos):
    if len(equipamentos) == 0:
        print("Nao tem equipamentos para atualizar")
        return

    while True:
        mostrar_nomes_equipamentos(equipamentos)
        try:
            numero = int(input("Digite o numero do equipamento que deseja atualizar ou 0 para voltar: "))
        except ValueError:
            print("Informação invalida. Digite um numero inteiro.")
            continue

        if numero == 0:
            return

        if numero < 0 or numero > len(equipamentos):
            print("Equipamento invalido")
            continue

        break

    nome_equipamento = equipamentos[numero - 1]["nome"]
    equipamento = encontrar_equipamento(equipamentos, nome_equipamento)

    if equipamento is None:
        print("Equipamento invalido")
        return

    print("O que deseja alterar?")
    print("1 - Nome")
    print("2 - Valor")
    print("3 - Conclusao")

    opcao = input("Digite a opcao desejada: ")

    if opcao == "1":
        nome_antigo = equipamento["nome"]
        novo_nome = input("Digite o novo nome do equipamento: ")

        equipamento["nome"] = novo_nome
        equipamento["historico"].append(
            "Nome alterado de " + nome_antigo + " para " + novo_nome
        )

        print("Nome atualizado com sucesso!")

    elif opcao == "2":
        valor_antigo = equipamento["valor"]
        try:
            novo_valor = float(input("Digite o novo valor do equipamento: R$ "))
            if novo_valor < 0:
                print("Valor invalido. Digite um numero positivo para o valor.")
                return
        except ValueError:
            print("Informação invalida. Digite um numero valido para o valor.")
            return

        equipamento["valor"] = novo_valor
        equipamento["historico"].append(
            "Valor alterado de R$ " + str(valor_antigo) + " para R$ " + str(novo_valor)
        )

        print("Valor atualizado com sucesso!")

    elif opcao == "3":
        resposta = input(
            "O equipamento foi concluido? Digite S para sim ou N para nao: "
        ).upper()

        if resposta == "S":
            equipamento["conclusao"] = True
            equipamento["historico"].append("Conclusao alterada para concluido")
        else:
            equipamento["conclusao"] = False
            equipamento["historico"].append("Conclusao alterada para em andamento")

        print("Conclusao atualizada com sucesso!")

    else:
        print("Opcao invalida")

#função para deletar um equipamento, escolhendo o equipamento a ser deletado pelo numero do equipamento na lista, 
#e confirmando a escolha do equipamento a ser deletado.
def delete_equipamento(equipamentos):
    if len(equipamentos) == 0:
        print("Nao tem equipamentos para deletar")
        return

    while True:
        mostrar_nomes_equipamentos(equipamentos)
        try:
            numero = int(input("Digite o numero do equipamento que deseja deletar ou 0 para voltar: "))
        except ValueError:
            print("Informação invalida. Digite um numero inteiro.")
            continue

        if numero == 0:
            return

        if numero < 0 or numero > len(equipamentos):
            print("Equipamento invalido")
            continue

        break

    nome_equipamento = equipamentos[numero - 1]["nome"]
    equipamento = encontrar_equipamento(equipamentos, nome_equipamento)

    if equipamento is None:
        print("Equipamento invalido")
        return

    equipamentos.remove(equipamento)
    print("Equipamento", equipamento["nome"], "deletado com sucesso!")

#função para validar os dados do equipamento, verificando se o equipamento possui as 
#chaves necessárias e se os tipos de dados estão corretos.
def validar_equipamento(equipamento):
    if not isinstance(equipamento, dict):
        return False

    if "nome" not in equipamento:
        return False

    if "valor" not in equipamento:
        return False

    if "conclusao" not in equipamento:
        return False

    if "historico" not in equipamento:
        return False

    if not isinstance(equipamento["nome"], str):
        return False

    if not isinstance(equipamento["valor"], (int, float)):
        return False

    if not isinstance(equipamento["conclusao"], bool):
        return False

    if not isinstance(equipamento["historico"], list):
        return False

    return True

#função para carregar os equipamentos do arquivo JSON, verificando se o arquivo existe e se os dados estão no formato correto,
#caso o arquivo não exista ou os dados estejam em formato incorreto, a função retorna uma lista vazia.
def carregar_equipamentos():
    try:
        with open("equipamentos.json", "r", encoding="utf-8") as arquivo:
            equipamentos = json.load(arquivo)

            if not isinstance(equipamentos, list):
                print("Arquivo equipamentos.json esta em formato invalido. Iniciando lista vazia.")
                return []

            for equipamento in equipamentos:
                if not validar_equipamento(equipamento):
                    print("Arquivo equipamentos.json possui dados invalidos. Iniciando lista vazia.")
                    return []

            return equipamentos
    except (FileNotFoundError, json.JSONDecodeError):
        return []
 
#função para salvar os equipamentos no arquivo JSON, utilizando a função json.dump para escrever os dados no arquivo,
#e tratando possíveis erros de escrita no arquivo, como problemas de permissão ou espaço insuficiente em disco.    
def salvar_equipamentos(equipamentos):
    try:
        with open("equipamentos.json", "w", encoding="utf-8") as arquivo:
            json.dump(equipamentos, arquivo, indent=4, ensure_ascii=False)
    except OSError:
        print("Erro ao salvar os equipamentos no arquivo JSON.")
    
#função para limpar o terminal, utilizando o comando 'cls' para Windows e 'clear' para outros sistemas operacionais.
def limpar_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

#função para exibir as estatisticas dos equipamentos, mostrando o total de equipamentos cadastrados, o valor total dos equipamentos, 
#a quantidade de equipamentos concluidos e a quantidade de equipamentos em andamento.
def Stats_equipamentos(equipamentos):
    total_equipamentos = len(equipamentos)
    valor_total = sum(equipamento["valor"] for equipamento in equipamentos)
    equipamentos_concluidos = sum(1 for equipamento in equipamentos if equipamento["conclusao"])
    equipamentos_em_andamento = total_equipamentos - equipamentos_concluidos
    

    print("Estatisticas dos equipamentos:")
    print("Total de equipamentos:", total_equipamentos)
    print("Valor total dos equipamentos: R$", valor_total)
    print("Equipamentos concluidos:", equipamentos_concluidos)
    print("Equipamentos em andamento:", equipamentos_em_andamento)

#função para buscar equipamentos por nome, permitindo ao usuário digitar um termo de busca e 
#exibindo os equipamentos que correspondem ao termo de busca. 
def Search_equipamentos(equipamentos):
    if len(equipamentos) == 0:
        print("Nao tem equipamentos para buscar")
        return

    while True:
        termo_busca = input("Digite o nome do equipamento que deseja buscar ou 0 para voltar: ").strip().lower()

        if termo_busca == "0":
            return

        resultados = [equipamento for equipamento in equipamentos if termo_busca in equipamento["nome"].lower()]

        if len(resultados) == 0:
            print("Nenhum equipamento encontrado com o nome:", termo_busca)
            print("Digite outro nome para buscar.")
        else:
            print("Equipamentos encontrados:")
            for equipamento in resultados:
                print("Nome:", equipamento["nome"])
                print("Valor: R$", equipamento["valor"])
                if equipamento["conclusao"] == False:
                    print("Conclusao: Em andamento")
                else:
                    print("Conclusao: Concluido")
                print("Historico:", equipamento["historico"])
                print("----------------------")
            return

#programa principal, onde o usuário pode digitar os comandos para gerenciar os equipamentos industriais.
equipamentos = []
equipamentos = carregar_equipamentos()

while True:
    try:
        comando = input(
            "Bem vindo ao gestor de equipamentos industriais!\n"
            "Duvidas, digite 'HELP' para ver os comandos disponiveis.\n"
            "Digite um comando: ").strip().upper()
    except (EOFError, KeyboardInterrupt):
        print("\nEncerrando o programa com segurança.")
        salvar_equipamentos(equipamentos)
        break

    limpar_terminal()

    if comando == "HELP":
        comandos()

    elif comando == "ABOUT":
        about()

    elif comando == "ADD":
        add_equipamentos(equipamentos)
        salvar_equipamentos(equipamentos)

    elif comando == "LIST":
        list_equipamentos(equipamentos)

    elif comando == "UPDATE":
        update_equipamento(equipamentos)
        salvar_equipamentos(equipamentos)
    
    elif comando == "DELETE":
        delete_equipamento(equipamentos)
        salvar_equipamentos(equipamentos)
    
    elif comando == "STATS":
        Stats_equipamentos(equipamentos)  

    elif comando == "SEARCH":
        Search_equipamentos(equipamentos)  

    elif comando == "QUIT":
        salvar_equipamentos(equipamentos)
        print("Saindo do gestor de equipamentos industriais. Ate mais!")
        break

    else:
        print("Comando inválido. Digite HELP para ver os comandos disponíveis.")
