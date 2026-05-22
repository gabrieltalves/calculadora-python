import time


def linha():
    print('-' * 30)


print("Bem-vindo(a) à Calculadora Python!")

while True:
    # 1. TRATAMENTO DE ERROS: Garante que o usuário digite apenas números
    try:
        n1 = float(input('\nDigite o primeiro número: '))
        n2 = float(input('Digite o segundo número: '))
    except ValueError:
        print('Erro: Por favor, digite apenas números válidos!')
        time.sleep(1)
        continue  # Volta para o início do laço e pede os números novamente

    escolhendo_operacao = True

    # 2. SUB-LOOP DO MENU: Permite fazer várias contas com os mesmos números
    while escolhendo_operacao:
        print('\n')
        linha()
        print(f'   NÚMEROS ATUAIS: {n1} e {n2}')
        linha()
        print('[1] ADIÇÃO')
        print('[2] SUBTRAÇÃO')
        print('[3] MULTIPLICAÇÃO')
        print('[4] DIVISÃO')
        print('[5] INSERIR NOVOS NÚMEROS')
        print('[6] SAIR DO PROGRAMA')
        linha()

        op = input('Qual operação deseja? ').strip()

        if op == '1':
            print(f'\nResultado: {n1} + {n2} = {n1 + n2}')
        elif op == '2':
            print(f'\nResultado: {n1} - {n2} = {n1 - n2}')
        elif op == '3':
            print(f'\nResultado: {n1} * {n2} = {n1 * n2}')
        elif op == '4':
            # 3. VALIDAÇÃO MATEMÁTICA: Impede divisão por zero
            if n2 == 0:
                print('\nErro: Não é possível realizar divisão por zero!')
            else:
                print(f'\nResultado: {n1} / {n2} = {n1 / n2:.2f}')
        elif op == '5':
            print('\nLimpando a memória para novos números...')
            escolhendo_operacao = False
        elif op == '6':
            print('\nFinalizando a calculadora. Até logo!')
            exit()  # Finaliza o programa
        else:
            # 4. OPÇÃO INVÁLIDA: Cobre qualquer número fora de 1 a 6 ou letras
            print('\nOpção inválida! Tente novamente.')


        if escolhendo_operacao:
            time.sleep(2)