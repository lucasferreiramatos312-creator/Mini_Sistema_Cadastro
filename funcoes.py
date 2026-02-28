# importa as funções de validação
import validacoes

# lista onde fica salvo os usuários
lista_usuarios = []

# =========================
# FUNÇÕES DE INTERFACE
# =========================

# exibe o menu principal
def exibir_menu():
    print("<!== MENU ==!>\n"
          "1. Cadastrar Usuário\n"
          "2. Exibir lista de usuários\n"
          "3. Organizar em ordem alfabetica\n"
          "4. Buscar Usuário\n"
          "5. Editar dados cadastrados\n"
          "6. Deletar usuário\n"
          "0. Sair\n")

# =========================
# FUNÇÕES PRINCIPAIS
# =========================

# cadastra um novo usuário
def cadastra_usuario():
    while True:
        entrada_nome = input("Digite o nome para cadastro: ")

        if not validar_nome(entrada_nome):
            print("O nome está vazio ou contém apenas espaços.")
            continue

        entrada_idade = input("Digite a idade: ")

        if not validar_idade_vazia(entrada_idade):
            print("Idade está vazia ou contém apenas espaços.")
            continue

        if not validar_idade_numero(entrada_idade):
            print("Idade maior que a permitida ou entrada inválida.")
            continue

        entrada_telefone = input("Digite o número de telefone para cadastro: ")

        if not validar_telefone(entrada_telefone):
            print("Número inválido.")
            continue

        telefone_limpo = remover_caracter_telefone(entrada_telefone)

        if duplicata_telefone(telefone_limpo):
            print("Número já está salvo.")
            continue

        entrada_email = input("Digite o email para cadastro: ")

        if not validar_email(entrada_email):
            print("Email inválido.")
            continue

        # adiciona o usuário à lista
        lista_usuarios.append({
            'nome': entrada_nome,
            'idade': entrada_idade,
            'telefone': telefone_limpo,
            'email': entrada_email
        })

        print("Usuário cadastrado com sucesso!")
        break

# lista todos os usuários cadastrados
def listar_usuarios():
    if not lista_usuarios:
        print("Nenhum usuário salvo.")
        return

    for usuario in lista_usuarios:
        print(f"Usuário:{usuario['nome']} | Idade:{usuario['idade']} | "
              f"Telefone:{usuario['telefone']} | Email:{usuario['email']}")

# ordena os usuários por nome
def ordenar_alfabetica():
    if not lista_usuarios:
        print("Não há usuários salvos.")
        return

    lista_usuarios.sort(key=lambda item: item['nome'])
    listar_usuarios()

# busca usuário pelo nome
def buscar_nomes():
    if not lista_usuarios:
        print("Nenhum usuário cadastrado.")
        return

    nome_a_buscar = input("Digite o nome: ").strip()
    encontrado = False

    for usuario in lista_usuarios:
        if usuario['nome'] == nome_a_buscar:
            print(f"Usuário:{usuario['nome']} | Idade:{usuario['idade']} | "
                  f"Telefone:{usuario['telefone']} | Email:{usuario['email']}")
            encontrado = True

    if not encontrado:
        print("Nome não encontrado.")

# edita dados do usuário
def editar_dados():
    nome_a_editar = input("Digite o nome: ")
    indices = buscar_indice(nome_a_editar)

    if not contem_indice(indices):
        print("Nome não encontrado.")
        return

    exibir_dados(indices)

    while True:
        try:
            indice_escolhido = int(input("Digite o índice: "))
        except ValueError:
            print("Índice inválido.")
            continue

        if not validar_indice(indice_escolhido, indices):
            print("Índice inválido.")
            continue

        try:
            opcoes = int(input(
                "1.Nome\n2.Idade\n3.Telefone\n4.Email\n"
            ))
        except ValueError:
            print("Opção inválida.")
            continue

        if opcoes == 3:
            novo_telefone = input("Digite o novo telefone: ")

            if not validar_telefone(novo_telefone):
                print("Telefone inválido.")
                continue

            telefone_limpo = remover_caracter_telefone(novo_telefone)

            if duplicata_telefone(telefone_limpo):
                print("Número já cadastrado.")
                continue

            salva_edicao(indice_escolhido, 'telefone', telefone_limpo)
            print("Atualização feita com sucesso!")
            break

        elif opcoes == 1:
            novo_nome = input("Digite o novo nome: ")
            salva_edicao(indice_escolhido, 'nome', novo_nome)
            print("Atualização feita com sucesso!")
            break

        elif opcoes == 2:
            nova_idade = input("Digite a nova idade: ")
            salva_edicao(indice_escolhido, 'idade', nova_idade)
            print("Atualização feita com sucesso!")
            break

        elif opcoes == 4:
            novo_email = input("Digite o novo email: ")
            salva_edicao(indice_escolhido, 'email', novo_email)
            print("Atualização feita com sucesso!")
            break

# deleta um usuário
def deletar_usuario():
    nome_a_buscar = input("Digite o nome: ")
    indices = buscar_indice(nome_a_buscar)

    if not contem_indice(indices):
        print("Usuário não encontrado.")
        return

    exibir_dados(indices)

    while True:
        try:
            indice_escolhido = int(input("Digite o índice: "))
        except ValueError:
            print("Índice inválido.")
            continue

        if not validar_indice(indice_escolhido, indices):
            print("Índice inválido.")
            continue

        confirmacao = input("Deseja excluir? yes/no: ").lower().strip()

        if confirmacao == 'yes':
            delete(indice_escolhido)
            print("Usuário deletado com sucesso!")
            break
        elif confirmacao == 'no':
            break

# =========================
# FUNÇÃO PRINCIPAL (MENU)
# =========================

def menu():
    opcoes = {
        1: cadastra_usuario,
        2: listar_usuarios,
        3: ordenar_alfabetica,
        4: buscar_nomes,
        5: editar_dados,
        6: deletar_usuario
    }

    while True:
        exibir_menu()

        try:
            opcao_escolhida = int(input("Digite a opção: "))
        except ValueError:
            print("Opção inválida.")
            continue

        if opcao_escolhida == 0:
            print("Saindo...")
            break

        if opcao_escolhida not in opcoes:
            print("Opção inexistente.")
            continue

        opcoes[opcao_escolhida]()