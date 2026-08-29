#atividade 1
import json
import os

ARQUIVO = "personagem.json"

def ler_dados_do_usuario():
    print("=== Cadastro de Personagem (Guerreiro) ===")
    nome = input("Nome do personagem: ")
    classe = input("Classe (ex: Guerreiro, Mago, Arqueiro): ")

    while True:
        try:
            nivel = int(input("Nível (número inteiro): "))
            vida = int(input("Pontos de vida: "))
            ataque = int(input("Poder de ataque: "))
            defesa = int(input("Poder de defesa: "))
            break
        except ValueError:
            print("Por favor, digite apenas números inteiros para nível, vida, ataque e defesa.\n")

    arma = input("Arma equipada: ")

    personagem = {
        "nome": nome,
        "classe": classe,
        "nivel": nivel,
        "vida": vida,
        "ataque": ataque,
        "defesa": defesa,
        "arma": arma,
    }
    return personagem

def gravar_personagem(personagem, arquivo=ARQUIVO):
    with open(arquivo, "w", encoding="utf-8") as f:
        json.dump(personagem, f, ensure_ascii=False, indent=4)
    print(f"\nDados gravados com sucesso em '{arquivo}'.")

def ler_e_apresentar_personagem(arquivo=ARQUIVO):
    if not os.path.exists(arquivo):
        print(f"O arquivo '{arquivo}' ainda não existe.")
        return

    with open(arquivo, "r", encoding="utf-8") as f:
        personagem = json.load(f)

    print("\n=== Ficha do Personagem ===")
    print(f"Nome    : {personagem['nome']}")
    print(f"Classe  : {personagem['classe']}")
    print(f"Nível   : {personagem['nivel']}")
    print(f"Vida    : {personagem['vida']}")
    print(f"Ataque  : {personagem['ataque']}")
    print(f"Defesa  : {personagem['defesa']}")
    print(f"Arma    : {personagem['arma']}")

def main():
    personagem = ler_dados_do_usuario()
    gravar_personagem(personagem)
    ler_e_apresentar_personagem()
if __name__ == "__main__":
    main()
