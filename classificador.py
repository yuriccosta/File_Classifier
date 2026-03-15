import pathlib as pl
import shutil as sh
import ollama as ol
import json


AI_MODEL = 'qwen2.5:7b'

category = """
PASTAS ESTRITAMENTE PERMITIDAS:
- Computação
- Trabalho
- Documentos
- Vídeos
- Gerais

LÓGICA DE CLASSIFICAÇÃO (A semântica do nome importa MAIS que a extensão do arquivo):
- Use "Computação" para: TUDO do curso da UESC. Projetos de programação (.py, .java, .c), sistemas embarcados (RP2040, TinyML, BitDogLab, TCC, estufa meteorológica), matemática (álgebra, cálculo), engenharia de software, listas de exercícios, atividades de casa, provas e IA. REGRA: Se a palavra "relatório" ou "projeto" vier acompanhada de um tema de computação, coloque AQUI.
- Use "Trabalho" para: Documentos profissionais e metodologias. Exemplos: Embarcatech, Scrum, certificados de conclusão, planilhas financeiras ou de gestão e arquivos de assinaturas digitais. 
- Use "Documentos" para: Textos genéricos (.pdf, .docx, .txt) que NÃO sejam da UESC, NÃO sejam de Computação e NÃO sejam de Trabalho. Exemplo: atas de reunião genéricas, passagens de transporte (Rota/Viametro), contas ou leitura de lazer.
- Use "Vídeos" para: Arquivos exclusivamente de mídia visual (.mp4, .mkv, .avi).
- Use "Gerais" para: Tudo que sobrar. Zip/Rar genéricos, imagens soltas (.jpeg, .png), instaladores (.exe, .deb) e arquivos temporários (cookies).
"""

def getBestOrganization(files: str):

    system_rule = f"""
    Você é um organizador de arquivos automatizado.
    Sua tarefa é classificar os arquivos lendo rigorosamente as regras abaixo.
    
    {category}

    REGRA CRÍTICA DE FORMATAÇÃO:
    Retorne ESTRITAMENTE um objeto JSON. Não crie listas dentro do JSON. Use este esquema estrutural como base:

    {{
        "nome_exato_do_arquivo.extensao": "Nome_da_Pasta_Escolhida"
    }}
    MANTENHA OS NOMES DOS ARQUIVOS EXATAMENTE COMO FORAM ENVIADOS. 
    NUNCA altere os espaços em branco. NÃO substitua espaços por "%20" ou "_".
    """


    response: ol.ChatResponse = ol.chat(model=AI_MODEL, messages=[
        {
            'role': 'system',
            'content': system_rule,
        },
        {
            'role': 'user',
            'content': files,
        },
    ],
    format='json',
    options={'temperature': 0.0}
    )

    return response['message']['content']


def Organize(jsonStr: str, basePath):
    try:
        dictFiles: dict = json.loads(jsonStr)
    except json.JSONDecodeError:
        print("Erro: A IA não gerou um objeto JSON válido")
        return False

    
    for fileName, fileCategory in dictFiles.items():
        filePath: pl.Path = basePath / fileName
        newFolder: pl.Path = basePath / fileCategory

        newFolder.mkdir(exist_ok=True)

        finalPath = newFolder / fileName

        if filePath.exists():
            sh.move(filePath, finalPath)
            print(f"Movido: {fileName} -> [{fileCategory}]")
        else:
            print(f"Arquivo não existe ou foi movido: {fileName}")


def main():
    # Path
    folder = pl.Path('/home/zzalfa/Downloads')

    # Grab the name of all the files first
    files = [file.name for file in folder.iterdir() 
            if file.is_file() 
            and not file.name.startswith('.')
            and not file.name.endswith('.part')]
    
    print("Arquivos lidos")

    size = 5
    
    for i in range(0, len(files), size):
        print(i, ": " , end='')
        jsonResponse = getBestOrganization(str(files[i: i + size]))
        print(jsonResponse)
        Organize(jsonResponse, folder)




if __name__ == "__main__":
    main()
