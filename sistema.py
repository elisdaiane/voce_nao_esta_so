# Sistema - Não Se Sinta Só

# "Banco de dados" (simulado)
print("\n💜 SISTEMA NÃO SE SINTA SÓ 💜")

import os
def limpar_tela():
    os.system ('cls')

usuarios = []
historias = []

vagas = [
    {"empresa": "Padaria Sol", "cidade": "São Paulo"},
    {"empresa": "Mercado Esperança", "cidade": "São Paulo"},
    {"empresa": "Loja Nova Vida", "cidade": "Campinas"}
]

acolhimento = [
    {"nome": "Casa Luz", "cidade": "São Paulo"},
    {"nome": "Abrigo Recomeço", "cidade": "Campinas"}
]

# Cadastro
print("=== Cadastro ===")
nome_real = input("Digite seu nome real: ")
cidade = input("Digite sua cidade: ")
nome_ficticio = input("Crie um nome fictício (apelido): ")

usuario = {
    "nome_real": nome_real,
    "cidade": cidade,
    "nome_ficticio": nome_ficticio
}

usuarios.append(usuario)

print(f"\nBem-vinda, {nome_ficticio} 💜")

# Menu
while True:
    print("\n=== MENU ===")
    print("1 - Ver vagas de emprego")
    print("2 - Ver locais de acolhimento")
    print("3 - Botão de pânico 🚨")
    print("4 - Compartilhar história")
    print("5 - Ver histórias")
    print("6 - Sair")

    opcao = input("Escolha uma opção: ")
    limpar_tela()

    if opcao == "1":
        print("\nVagas disponíveis na sua cidade:")
        encontrou = False
        for vaga in vagas:
            if vaga["cidade"].lower() == cidade.lower():
                print("-", vaga["empresa"])
                encontrou = True
        if not encontrou:
            print("Nenhuma vaga encontrada na sua cidade no momento.")
            print("Mas não desista, novas oportunidades podem surgir")
            input("\nPressione ENTER para voltar ao menu ...")
            

    elif opcao == "2":
        print("\nLocais de acolhimento:")
        encontrou = False
        for local in acolhimento:
            if local["cidade"].lower() == cidade.lower():
                print("-", local["nome"])
                encontrou = True
        if not encontrou:
            print("Nenhum local encontrado.")
            input("\nPressione ENTER para voltar ao menu ...")


    elif opcao == "3":
        print("\n🚨 Pedido de ajuda enviado!")
        print("Estamos conectando você com uma rede de apoio segura.")
        input("\nPressione ENTER para voltar ao menu ...")


    elif opcao == "4":
        texto = input("\nEscreva sua história: ")
        historias.append({
            "autor": nome_ficticio,
            "texto": texto
        })
        print("Sua história foi registrada com sucesso 💜")
        input("\nPressione ENTER para voltar ao menu ...")
    
    elif opcao == "5":
        print("\n=== Histórias de superação ===")
        if not historias:
            print("Nenhuma história ainda.")
        else:
            for h in historias:
                print(f"\n{h['autor']} disse:")
                print(h["texto"])
                input("\nPressione ENTER para voltar ao menu ...")


    elif opcao == "6":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida.")
        input("\nPressione ENTER para voltar ao menu ...")

