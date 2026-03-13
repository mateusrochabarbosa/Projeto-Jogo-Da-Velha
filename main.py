import os
import random

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

class JogoDaVelha:
    def __init__(self):
        self.tabuleiro = [[' ' for _ in range(3)] for _ in range(3)]
        self.concluido = ""

    def mostrar_tabuleiro(self):
        print("")
        print(" " + self.tabuleiro[0][0] + " | " + self.tabuleiro[0][1] + " | " + self.tabuleiro[0][2])
        print("-----------")
        print(" " + self.tabuleiro[1][0] + " | " + self.tabuleiro[1][1] + " | " + self.tabuleiro[1][2])
        print("-----------")
        print(" " + self.tabuleiro[2][0] + " | " + self.tabuleiro[2][1] + " | " + self.tabuleiro[2][2])

    def resetar_tabuleiro(self):
        self.tabuleiro = [[' ' for _ in range(3)] for _ in range(3)]
        self.concluido = ""

    def verificar_resultado(self):
        dicionario_vitorias = {'X': False, 'O': False}
        
        for i in ['X', 'O']:

            # Verificar linhas
            dicionario_vitorias[i] = (self.tabuleiro[0][0] == self.tabuleiro[0][1] == self.tabuleiro[0][2] == i)
            dicionario_vitorias[i] = (self.tabuleiro[1][0] == self.tabuleiro[1][1] == self.tabuleiro[1][2] == i) or dicionario_vitorias[i]
            dicionario_vitorias[i] = (self.tabuleiro[2][0] == self.tabuleiro[2][1] == self.tabuleiro[2][2] == i) or dicionario_vitorias[i]

            # Verificar colunas
            dicionario_vitorias[i] = (self.tabuleiro[0][0] == self.tabuleiro[1][0] == self.tabuleiro[2][0] == i) or dicionario_vitorias[i]
            dicionario_vitorias[i] = (self.tabuleiro[0][1] == self.tabuleiro[1][1] == self.tabuleiro[2][1] == i) or dicionario_vitorias[i]
            dicionario_vitorias[i] = (self.tabuleiro[0][2] == self.tabuleiro[1][2] == self.tabuleiro[2][2] == i) or dicionario_vitorias[i]

            # Verificar diagonais
            dicionario_vitorias[i] = (self.tabuleiro[0][0] == self.tabuleiro[1][1] == self.tabuleiro[2][2] == i) or dicionario_vitorias[i]
            dicionario_vitorias[i] = (self.tabuleiro[0][2] == self.tabuleiro[1][1] == self.tabuleiro[2][0] == i) or dicionario_vitorias[i]

        if dicionario_vitorias['X']:
            self.concluido = "X"
            return "X"
        
        elif dicionario_vitorias['O']:
            self.concluido = "O"
            return "O"

        campo_preenchido = 0
        for i in range(3):
            for j in range(3):
                if self.tabuleiro[i][j] != ' ':
                    campo_preenchido += 1

        if campo_preenchido == 9:
            self.concluido = "Empate"
            return "Empate"
        
        return False

    def jogada_pessoa(self):
        while True:
            try:
                print("\nDigite uma linha: (0, 1 ou 2)")
                linha = int(input())

                print("\nDigite uma coluna: (0, 1 ou 2)")
                coluna = int(input())

                if linha > 2 or linha < 0 or coluna > 2 or coluna < 0:
                    print("\nPosição inválida! Use apenas 0, 1 ou 2.")
                    continue

                if self.tabuleiro[linha][coluna] != ' ':
                    print("\nPosição já preenchida!")
                    continue

                self.tabuleiro[linha][coluna] = 'X'
                break

            except Exception as e:
                print(f"Erro: {e}")

    def jogada_maquina(self):
        movimentos = []
        for i in range(3):
            for j in range(3):
                if self.tabuleiro[i][j] == ' ':
                    movimentos.append((i, j))

        if len(movimentos) > 0:
            linha, coluna = random.choice(movimentos)
            self.tabuleiro[linha][coluna] = 'O'

jogo = JogoDaVelha()
jogando_novamente = True

while jogando_novamente:
    limpar_tela()

    print("===== JOGO DA VELHA =====")

    jogo.mostrar_tabuleiro()
    
    while jogo.concluido == "":
        
        # Vez do jogador
        jogo.jogada_pessoa()
        limpar_tela()
        jogo.mostrar_tabuleiro()
        
        resultado = jogo.verificar_resultado()
        if resultado:
            if resultado == "X":
                print("\nVocê venceu, parabéns!")
            elif resultado == "O":
                print("\nA máquina venceu!")
            else:
                print("\nEmpate!")
            break
        
        # Vez da máquina
        jogo.jogada_maquina()
        limpar_tela()
        jogo.mostrar_tabuleiro()
        
        resultado = jogo.verificar_resultado()
        if resultado:
            if resultado == "X":
                print("\nVocê venceu, parabéns!")
            elif resultado == "O":
                print("\nA máquina venceu!")
            else:
                print("\nEmpate!")
            break
    
    print("\nDigite '1' para sair ou qualquer outra tecla para jogar novamente.")
    try:
        opcao = int(input())
        if opcao == 1:
            jogando_novamente = False
            print("\nObrigado por jogar!")
        else:
            jogo.resetar_tabuleiro()
    except ValueError:
        print("\nOpção inválida! Jogando novamente...")
        jogo.resetar_tabuleiro()