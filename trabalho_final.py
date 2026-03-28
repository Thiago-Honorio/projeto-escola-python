#Thiago Honório de Almeida

import json
import os

def ler_arquivo(arquivo):
    if not os.path.exists(arquivo):
        return {}
    with open(arquivo, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def salvar_no_arquivo(arquivo, dados):
    with open(arquivo, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

def criar_escola_vazia(endereco):
    with open(endereco, 'w', encoding='utf-8') as f:
        json.dump({}, f)
    print(f"Arquivo '{endereco}' criado.")
    return endereco

def adicionar_aluno(arquivo, matricula, nome, idade):
    try:
        idade_validada = int(idade)
    except ValueError:
        print(f"Erro: A idade '{idade}' é inválida. Use apenas números inteiros.")
        return

    dados = ler_arquivo(arquivo)
    matricula = str(matricula)
    
    if matricula in dados:
        print(f"Erro: Matrícula {matricula} já cadastrada.")
        return

    dados[matricula] = {
        "nome": nome,
        "idade": idade_validada,
        "boletim": {}
    }
    salvar_no_arquivo(arquivo, dados)
    print(f"Aluno {nome} adicionado.")

def cadastrar_nota_aluno(arquivo, matricula, disciplina, nota):
    try:
        nota_validada = float(nota)
    except ValueError:
        print(f"Erro: A nota '{nota}' é inválida. Use números (ex: 7.5).")
        return

    dados = ler_arquivo(arquivo)
    matricula = str(matricula)
    
    if matricula in dados:
        boletim = dados[matricula]["boletim"]
        if disciplina not in boletim:
            boletim[disciplina] = []
        
        boletim[disciplina].append(nota_validada)
        salvar_no_arquivo(arquivo, dados)
        print(f"Nota {nota_validada} adicionada em {disciplina}.")
    else:
        print("Aluno não encontrado.")

def alterar_cadastro(arquivo, matricula, dado_a_substituir, novo_valor):
    dados = ler_arquivo(arquivo)
    matricula = str(matricula)
    
    if matricula in dados:
        if dado_a_substituir == "idade":
            try:
                novo_valor = int(novo_valor)
            except ValueError:
                print("Erro: A nova idade deve ser um número inteiro.")
                return
        
        if dado_a_substituir in ["nome", "idade"]:
            dados[matricula][dado_a_substituir] = novo_valor
            salvar_no_arquivo(arquivo, dados)
            print(f"Campo {dado_a_substituir} alterado.")
        else:
            print("Campo inválido.")
    else:
        print("Aluno não encontrado.")

def alterar_nota_aluno(arquivo, matricula, disciplina, nova_nota):
    try:
        nota_validada = float(nova_nota)
    except ValueError:
        print("Erro: A nova nota deve ser um número.")
        return

    dados = ler_arquivo(arquivo)
    matricula = str(matricula)
    
    if matricula in dados and disciplina in dados[matricula]["boletim"]:
        notas = dados[matricula]["boletim"][disciplina]
        if notas:
            notas[-1] = nota_validada
            salvar_no_arquivo(arquivo, dados)
            print(f"Nota atualizada para {nota_validada}.")
    else:
        print("Dados não encontrados.")

def buscar_aluno(arquivo, matricula):
    dados = ler_arquivo(arquivo)
    return dados.get(str(matricula), "Aluno não encontrado.")

def calcula_notas(arquivo, matricula, disciplina):
    dados = ler_arquivo(arquivo)
    matricula = str(matricula)
    if matricula in dados and disciplina in dados[matricula]["boletim"]:
        notas = dados[matricula]["boletim"][disciplina]
        if not notas: return None
        return {"media": sum(notas)/len(notas), "min": min(notas), "max": max(notas)}
    return None

def calcula_situacao(arquivo, matricula, disciplina):
    res = calcula_notas(arquivo, matricula, disciplina)
    if res:
        situacao = "Aprovado" if res["media"] >= 7 else "Reprovado"
        return f"Média: {res['media']:.1f} - {situacao}"
    return "Sem dados."

def apaga_aluno(arquivo, matricula):
    dados = ler_arquivo(arquivo)
    if str(matricula) in dados:
        del dados[str(matricula)]
        salvar_no_arquivo(arquivo, dados)
        print("Aluno removido.")

def quantidade_alunos(arquivo):
    return len(ler_arquivo(arquivo))
