import pathlib as pl
import shutil as sh
import ollama as ol
import json

category = """
PASTAS ESTRITAMENTE PERMITIDAS:
- Computação
- RPG_e_Jogos
- Vídeos
- Documentos
- Gerais

LÓGICA DE CLASSIFICAÇÃO:
- Use "Computação" para: arquivos de programação (.py, .deb), eletrônica (PCB, circuitos), matemática ou hardware.
- Use "RPG_e_Jogos" para: arquivos de jogos (doom), RPG (blades in the dark), mapas ou mundos ficcionais.
- Use "Vídeos" para: arquivos de mídia como .mp4 e .mkv.
- Use "Documentos" para: PDFs de leitura, textos, planilhas e atas. (NÃO use se for de Computação ou RPG).
- Use "Gerais" para: Qualquer coisa que não se encaixe nas regras acima.
"""

def getBestOrganization(files: str):

    system_rule = f"""
    Você é um organizador de arquivos automatizado.
    Sua tarefa é classificar os arquivos lendo as regras abaixo.
    
    {category}
    REGRA CRÍTICA DE FORMATAÇÃO:
    O seu retorno DEVE OBRIGATORIAMENTE seguir este exato formato de exemplo. 
    A chave é SEMPRE o nome do arquivo. NÃO agrupe os arquivos em listas.

    EXEMPLO DE RESPOSTA ESPERADA:
    {{
        "arquivo1.pdf": "Documentos",
        "script.py": "Computação",
        "video.mp4": "Vídeos"
    }}
    """


    response: ol.ChatResponse = ol.chat(model='qwen2.5:1.5b', messages=[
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

    print(response['message']['content'])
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
    folder = pl.Path('/home/zzalfa/Yuri/Classifier/testfolder')

    # Grab the name of all the files first
    files = [file.name for file in folder.iterdir() if file.is_file()]

    size = 5
    
    for i in range(0, len(files), size):

        jsonResponse = getBestOrganization(str(files[i: i + size]))
        Organize(jsonResponse, folder)



if __name__ == "__main__":
    main()