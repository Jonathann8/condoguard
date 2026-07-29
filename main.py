import time  # Importamos para criar um pequeno atraso (delay) visual
import sys   # Importamos para usar o comando de fechar o programa

def exibir_menu():
    """
    Função simples apenas para "desenhar" o menu na tela.
    """
    print("\n" + "="*40)
    print("🏢 SISTEMA CONDOGUARD - PORTARIA")
    print("="*40)
    print("[ 1 ] Registrar Check-in (Entrada de Visitante)")
    print("[ 2 ] Registrar Check-out (Saída de Visitante)")
    print("[ 3 ] Módulo de Encomendas")
    print("[ 4 ] Painel de Fluxo (Relatórios)")
    print("[ 0 ] Sair do Sistema")
    print("="*40)

def iniciar_sistema():
    """
    Função principal que mantém o sistema rodando.
    """
    while True: # O "while True" cria um loop que nunca para, a menos que a gente mande
        exibir_menu()
        
        # O input() pausa o programa e espera o usuário digitar algo e apertar Enter
        opcao = input("Escolha uma opção (0 a 4): ")

        # Estrutura de decisão: avalia o que o porteiro digitou
        if opcao == '1':
            print("\n>> 🚧 Módulo de Check-in em construção...")
            time.sleep(1) # Faz o programa esperar 1 segundo antes de mostrar o menu de novo
            
        elif opcao == '2':
            print("\n>> 🚧 Módulo de Check-out em construção...")
            time.sleep(1)
            
        elif opcao == '3':
            print("\n>> 🚧 Módulo de Encomendas em construção...")
            time.sleep(1)
            
        elif opcao == '4':
            print("\n>> 🚧 Módulo de Relatórios em construção...")
            time.sleep(1)
            
        elif opcao == '0':
            print("\nEncerrando o CondoGuard... Bom turno e até logo! 👋")
            time.sleep(1)
            sys.exit() # Esse comando encerra o programa e quebra o "while True"
            
        else:
            # Caso o usuário digite '9', 'A', ou qualquer coisa fora do esperado
            print("\n❌ Opção inválida! Por favor, digite um número de 0 a 4.")
            time.sleep(1.5)

# Ponto de partida do arquivo
if __name__ == "__main__":
    iniciar_sistema()