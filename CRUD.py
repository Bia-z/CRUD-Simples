'''
Implementar a op��o 2 (procurar contato) da seguinte forma:
Ficar pedindo para digitar um nome at� digitar um nome que existe;
mostrar ent�o na tela TODOS os demais dados daquela pessoa, cujo
nome foi digitado.

Implementar a op��o 3 (atualizar contato) da seguinte forma:
Ficar mostrando um menu oferecendo as op��es de atualizar anivers�rio, ou
endereco, ou telefone, ou celular, ou email, ou finalizar as
atualiza��es; ficar pedindo para digitar a op��o at� digitar uma
op��o v�lida; realizar a atuliza��o solicitada; at� ser escolhida a
op��o de finalizar as atualiza��es.

Implementar a op��o 4 (listar contato) da seguinte forma:
Mostrar na tela os TODOS os dados de CADA um dos contatos presentes
na lista chamada agenda (eventualmente chamada de agd).

Implemenar nas novas op��es, BEM COMO nas j� implementadas, todas as
valida��es cab�veis.

Entregar em aula pr�tica ou dia 25 ou dia 26 ou dia 27, conforme seja
seu dia de aula, na forma de demonstra��o para o professor.
'''


def apresenteSe():
    print('+-------------------------------------------------------------+')
    print('|                                                             |')
    print('| AGENDA PESSOAL DE ANIVERSÁRIOS E FORMAS DE CONTATAR PESSOAS |')
    print('|                                                             |')
    print('|        Prof André Luis dos Reis Gomes de Carvalho           |')
    print('|                                                             |')
    print('|                Versão 1.0 de 22/abril/2026                  |')
    print('|                                                             |')
    print('+-------------------------------------------------------------+')


def umTexto(solicitacao, mensagem, valido):
    digitouDireito = False
    while not digitouDireito:
        txt = input(solicitacao)

        if txt not in valido:
            print(mensagem, '- Favor redigitar...')
        else:
            digitouDireito = True

    return txt


def opcaoEscolhida(mnu):
    print()

    opcoesValidas = []
    posicao = 0
    while posicao < len(mnu):
        print(posicao + 1, ') ', mnu[posicao], sep='')
        opcoesValidas.append(str(posicao + 1))
        posicao += 1

    print()
    return umTexto('Qual � a sua op��o? ', 'Op��o inv�lida', opcoesValidas)


'''
procura nom em agd e, se achou, retorna:
uma lista contendo True e a posicao onde achou;
MAS, se n�o achou, retorna:
uma lista contendo False e a posi��o onde inserir,
aquilo que foi buscado, mas nao foi encontrado,
mantendo a ordena��o da lista.
'''


def ondeEsta(nom, agd):
    inicio = 0
    final = len(agd) - 1

    while inicio <= final:
        meio = (inicio + final) // 2

        if nom.upper() == agd[meio][0].upper():
            return [True, meio]
        elif nom.upper() < agd[meio][0].upper():
            final = meio - 1
        else:  # nom.upper()>agd[meio][0].upper()
            inicio = meio + 1

    return [False, inicio]


def cadastrar(agd):
    chave_para_digitar_ate_acertar_ligada = True
    while chave_para_digitar_ate_acertar_ligada:
        nome = input('\nNome.......: ')

        resposta = ondeEsta(nome, agd)
        achou = resposta[0]
        posicao = resposta[1]

        if achou:
            print('Pessoa j� cadastrada; tente novamente!')
        else:
            chave_para_digitar_ate_acertar_ligada = False

    aniversario = input('Anivers�rio: ')
    endereco = input('Endere�o...: ')
    telefone = input('Telefone...: ')
    celular = input('Celular....: ')
    email = input('e-mail.....: ')

    contato = [nome, aniversario, endereco, telefone, celular, email]

    agd.insert(posicao, contato)
    print('Cadastro realizado com sucesso!')


def procurar(agd):
    procurado = False
    menu = False
    while not procurado and not menu:
        nome = input('\nQuem você está procurando?: ')

        resposta = ondeEsta(nome, agd)
        achou = resposta[0]
        posicao = resposta[1]

        if achou:
            print('Nome.......: ', agd[posicao][0])
            print('Aniversário: ', agd[posicao][1])
            print('Endereço...: ', agd[posicao][2])
            print('Telefone...: ', agd[posicao][3])
            print('Celular....: ', agd[posicao][4])
            print('e-mail.....: ', agd[posicao][5])
            procurado = True
        else:
            nome = input('\nPessoa não encontrada! Tente novamente com enter, ou retorne ao menu digitando 0: ')
            if nome == '0':
                menu = True


def atualizar(agd):
    procurado = False
    while not procurado:
        nome = input('Qual contato gostaria de atualizar?: ')
        resposta = ondeEsta(nome, agd)
        achou = resposta[0]
        posicao = resposta[1]
        if achou:
            print('1) Nome........: ')
            print('2) Aniversário.: ')
            print('3) Endereço....: ')
            print('4) Telefone....: ')
            print('5) Celular.....: ')
            print('6) e-mail......: ')
            print('7) Voltar ao menu')

            opcao_valida = False
            while not opcao_valida:
                opcao = input('O que você gostaria de atualizar? ')
                if opcao == '1':
                    agd[posicao][0] = input('Digite o nome para o qual quer atualizar: ')
                    print('Atulizado com sucesso!')
                elif opcao == '2':
                    agd[posicao][1] = input('Digite a nova data de aniversário: ')
                    print('Atulizado com sucesso!')
                elif opcao == '3':
                    agd[posicao][2] = input('Digite o endereço para o qual quer atualizar: ')
                    print('Atulizado com sucesso!')
                elif opcao == '4':
                    agd[posicao][3] = input('Digite o telefone para o qual quer atualizar: ')
                    print('Atulizado com sucesso!')
                elif opcao == '5':
                    agd[posicao][4] = input('Digite o celular para o qual quer atualizar: ')
                    print('Atulizado com sucesso!')
                elif opcao == '6':
                    agd[posicao][5] = input('Digite o email para o qual quer atualizar: ')
                    print('Atulizado com sucesso!')
                elif opcao == '7':
                    opcao_valida = True
                    procurado = True
                else:
                    print('Opcao invalida!')
        else:
            nome = input('Pessoa não encontrada! Tente novamente digitando enter, ou retorne ao menu digitando 0: ')
            if nome == '0':
                procurado = True



def listar(agd):
    if len(agd) == 0:
        print("Agenda vazia!")
    else:
        posicao = 0
        while posicao < len(agd):
            print('-----------------------------')
            print('Nome.......: ', agd[posicao][0])
            print('Anivers�rio: ', agd[posicao][1])
            print('Endere�o...: ', agd[posicao][2])
            print('Telefone...: ', agd[posicao][3])
            print('Celular....: ', agd[posicao][4])
            print('e-mail.....: ', agd[posicao][5])
            posicao += 1
        print('-----------------------------')


def excluir(agd):
    procurado = False
    while not procurado:
        nome = input('Qual contato gostaria de apagar: ')
        resposta = ondeEsta(nome, agd)
        achou = resposta[0]
        posicao = resposta[1]
        if achou:
            print('Contato encontrado!')
            print(agd[posicao])
            confirmacao_valida = False
            while not confirmacao_valida:
                confirmacao = input('Confirme a exclusão digitando S ou N: ')
                if confirmacao.upper() == 'S':
                    agd.pop(posicao)
                    print('Contato excluido com sucesso!')
                    procurado = True
                    confirmacao_valida = True
                elif confirmacao.upper() == 'N':
                    print('A exclusão não foi realizada')
                    procurado = True
                    confirmacao_valida = True
                else:
                    print('Opcao invalida!')
        else:
            print('Pessoa não encontrada!')
            sair_valido = False
            while not sair_valido:
                sair = input('Deseja voltar ao menu? S ou N: ')
                if sair.upper() == 'S':
                    procurado = True
                    sair_valido = True
                elif sair.upper() == 'N':
                    sair_valido = True
                else:
                    print('Opcao invalida!')


# daqui para cima, definimos subprogramas (ou m�dulos, � a mesma coisa)
# daqui para baixo, implementamos o programa (nosso CRUD, C=create(cadastrar), R=read(recuperar), U=update(atualizar), D=delete(remover,apagar)

apresenteSe()

agenda = []

menu = ['Cadastrar Contato', \
        'Procurar Contato', \
        'Atualizar Contato', \
        'Listar Contatos', \
        'Excluir Contato', \
        'Sair do Programa']

chave_para_executar_opcoes_ate_escolher_sair_ligada = True
while chave_para_executar_opcoes_ate_escolher_sair_ligada:
    opcao = int(opcaoEscolhida(menu))

    if opcao == 1:
        cadastrar(agenda)
    elif opcao == 2:
        procurar(agenda)
    elif opcao == 3:
        atualizar(agenda)
    elif opcao == 4:
        listar(agenda)
    elif opcao == 5:
        excluir(agenda)
    else:  # opcao==6
        chave_para_executar_opcoes_ate_escolher_sair_ligada = False

print('PROGRAMA ENCERRADO COM SUCESSO!')
