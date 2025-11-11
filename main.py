# Listas para armazenar usuários e contas
usuarios = []
contas = []

# Função para criar usuário
def criar_usuario(*, nome, data_nascimento, cpf, endereco):
    """Cria um usuário garantindo CPF único e armazenando apenas números"""
    cpf_numeros = ''.join(filter(str.isdigit, cpf))
    for usuario in usuarios:
        if usuario['cpf'] == cpf_numeros:
            print("Usuário já cadastrado com esse CPF!")
            return None
    usuario = {
        "nome": nome,
        "data_nascimento": data_nascimento,
        "cpf": cpf_numeros,
        "endereco": endereco
    }
    usuarios.append(usuario)
    print(f"Usuário {nome} cadastrado com sucesso!")
    return usuario

# Função para criar conta corrente
def criar_conta_corrente(*, usuario):
    """Cria uma conta associada a um usuário"""
    if usuario not in usuarios:
        print("Usuário não cadastrado. Não é possível criar conta.")
        return None
    numero_conta = len(contas) + 1
    conta = {
        "agencia": "0001",
        "numero_conta": numero_conta,
        "usuario": usuario
    }
    contas.append(conta)
    print(f"Conta {numero_conta} criada para o usuário {usuario['nome']}.")
    return conta

# Função de saque (keyword only)
def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    """Realiza saque com limites e histórico"""
    if valor <= 0:
        print("Operação falhou! Valor inválido.")
        return saldo, extrato, numero_saques

    if valor > saldo:
        print("Operação falhou! Saldo insuficiente.")
        return saldo, extrato, numero_saques

    if valor > limite:
        print("Operação falhou! Valor excede limite de saque.")
        return saldo, extrato, numero_saques

    if numero_saques >= limite_saques:
        print("Operação falhou! Número máximo de saques excedido.")
        return saldo, extrato, numero_saques

    saldo -= valor
    extrato += f"Saque: R$ {valor:.2f}\n"
    numero_saques += 1
    return saldo, extrato, numero_saques

# Função de depósito (positional only)
def depositar(saldo, valor, extrato, /):
    """Realiza depósito com histórico"""
    if valor <= 0:
        print("Operação falhou! Valor inválido.")
        return saldo, extrato
    saldo += valor
    extrato += f"Depósito: R$ {valor:.2f}\n"
    return saldo, extrato

# Função de extrato (posicionais + keyword)
def mostrar_extrato(saldo, *, extrato):
    """Mostra extrato e saldo"""
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

# -------------------
# Exemplo de uso:
# -------------------
saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

menu = """\n[d] Depositar\n[s] Sacar\n[e] Extrato\n[q] Sair\n=> """

while True:
    opcao = input(menu)

    if opcao == "d":
        valor = float(input("Informe o valor do depósito: "))
        saldo, extrato = depositar(saldo, valor, extrato)

    elif opcao == "s":
        valor = float(input("Informe o valor do saque: "))
        saldo, extrato, numero_saques = sacar(
            saldo=saldo,
            valor=valor,
            extrato=extrato,
            limite=limite,
            numero_saques=numero_saques,
            limite_saques=LIMITE_SAQUES
        )

    elif opcao == "e":
        mostrar_extrato(saldo, extrato=extrato)

    elif opcao == "q":
        break

    else:
        print("Operação inválida, selecione novamente.")
