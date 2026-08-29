#atividade 2
import random
import json
import csv

QTD_NUMEROS = 20
LIMITE_INFERIOR = 1
LIMITE_SUPERIOR = 100

ARQUIVO_TXT = "numeros.txt"
ARQUIVO_JSON = "numeros.json"
ARQUIVO_CSV = "numeros.csv"

def gerar_numeros(qtd=QTD_NUMEROS, minimo=LIMITE_INFERIOR, maximo=LIMITE_SUPERIOR):
    return [random.randint(minimo, maximo) for _ in range(qtd)]

def calculo_multip(numeros):
    dados = []
    for valor in numeros:
        dados.append({
            "valor_original": valor,
            "valor_x2": valor * 2,
            "valor_x10": valor * 10,
        })
    return dados

def salvar_txt(dados, arquivo=ARQUIVO_TXT):
    with open(arquivo, "w", encoding="utf-8") as f:
        f.write("valor_original\tvalor_x2\tvalor_x10\n")
        for item in dados:
            f.write(f"{item['valor_original']}\t{item['valor_x2']}\t{item['valor_x10']}\n")
    print(f"Arquivo TXT gerado: {arquivo}")

def salvar_json(dados, arquivo=ARQUIVO_JSON):
    with open(arquivo, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)
    print(f"Arquivo JSON gerado: {arquivo}")

def salvar_csv(dados, arquivo=ARQUIVO_CSV):
    with open(arquivo, "w", newline="", encoding="utf-8") as f:
        campos = ["valor_original", "valor_x2", "valor_x10"]
        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        writer.writerows(dados)
    print(f"Arquivo CSV gerado: {arquivo}")

def apresentar_dados(dados):
    print(f"\n{'Original':<10}{'x2':<10}{'x10':<10}")
    print("-" * 30)
    for item in dados:
        print(f"{item['valor_original']:<10}{item['valor_x2']:<10}{item['valor_x10']:<10}")

def main():
    numeros = gerar_numeros()
    dados = calculo_multip(numeros)

    apresentar_dados(dados)

    salvar_txt(dados)
    salvar_json(dados)
    salvar_csv(dados)

if __name__ == "__main__":
    main()
