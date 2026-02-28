# =========================
# FUNÇÕES DE VALIDAÇÃO
# =========================

# valida nome para não estar vazio ou só com espaços
def validar_nome(entrada_nome):
    if not entrada_nome.strip():
        return False
    return True

# valida se a idade não está vazia
def validar_idade_vazia(entrada_idade):
    if not entrada_idade.strip():
        return False
    return True

# converte idade de string para inteiro
def converter_idade(entrada_idade):
    return int(entrada_idade)

# valida se a idade é numérica e dentro de um limite aceitável
def validar_idade_numero(entrada_idade):
    if entrada_idade.isdigit() and converter_idade(entrada_idade) <= 124:
        return True
    return False

# remove caracteres especiais do telefone
def remover_caracter_telefone(entrada_telefone):
    tabela_traducao = str.maketrans('', '', '-()')
    return entrada_telefone.translate(tabela_traducao)

# valida se o telefone tem 11 dígitos e apenas números
def validar_telefone(entrada_telefone):
    telefone_limpo = remover_caracter_telefone(entrada_telefone)
    if len(telefone_limpo) == 11 and telefone_limpo.isdigit():
        return True
    return False

# verifica se o telefone já está cadastrado
def duplicata_telefone(telefone_limpo):
    for numero in lista_usuarios:
        if numero['telefone'] == telefone_limpo:
            return True
    return False

# valida email de forma simples (contém @ e .)
def validar_email(entrada_email):
    if entrada_email.count('@') == 1 and entrada_email.count('.') == 1:
        return True
    return False

# =========================
# FUNÇÕES DE BUSCA E APOIO
# =========================

# busca os índices dos usuários com o mesmo nome
def buscar_indice(nome_a_buscar):
    lista_indice = []
    for indice, usuario in enumerate(lista_usuarios):
        if usuario['nome'] == nome_a_buscar:
            lista_indice.append(indice)
    return lista_indice

# valida se o índice escolhido pertence à lista de índices encontrados
def validar_indice(indice_escolhido, indices):
    if indice_escolhido not in indices:
        return False
    return True

# salva a edição em um campo específico do usuário
def salva_edicao(indice_escolhido, campo, novo_dado):
    lista_usuarios[indice_escolhido][campo] = novo_dado
    return True

# verifica se a lista de índices não está vazia
def contem_indice(indices):
    if not indices:
        return False
    return True

# exibe os dados dos usuários encontrados
def exibir_dados(indices):
    for indice in indices:
        usuarios = lista_usuarios[indice]
        print(f"Indice: {indice}, Nome:{usuarios['nome']}, Idade:{usuarios['idade']}, "
              f"Telefone:{usuarios['telefone']}, Email:{usuarios['email']}")

# remove o usuário da lista pelo índice
def delete(indice_escolhido):
    lista_usuarios.pop(indice_escolhido)
    return True