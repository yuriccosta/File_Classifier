import pathlib as pl
import shutil as sh
import ollama as ol
import json

category = """
- Computação: Prioridade ALTA. Qualquer arquivo sobre programação (ex: .py, .deb), eletrônica (ex: PCB, circuitos), matemática (ex: álgebra), inteligência artificial (ex: mnist) ou componentes de hardware.
- RPG_e_Jogos: Prioridade ALTA. Qualquer arquivo relacionado a jogos (ex: doom), sistemas de RPG (ex: blades in the dark), mundos ficcionais ou mapas (ex: Eternia).
- Vídeos: Arquivos de mídia com extensão .mp4, .mkv, etc.
- Documentos: APENAS textos e PDFs genéricos de leitura, atas de reunião, panfletos políticos e exercícios. Se for de Computação ou RPG, NÃO coloque aqui.
- Gerais: Tudo que sobrar e não se encaixar em nada acima.
"""

def getBestOrganization(files: str):

    system_rule = f"""
    Você é um organizador de arquivos automatizado.
    Sua tarefa é analisar os nomes dos arquivos fornecidos e categorizá-los em pastas lógicas.
    Retorne ESTRITAMENTE um objeto JSON onde a chave é o nome do arquivo e o valor é o nome da pasta sugerida.
    
    REGRA CRÍTICA: Você DEVE classificar os arquivos usando APENAS os seguintes nomes de pastas exatos:
    {category}

    Nunca invente categorias novas. Não adicione nenhum texto antes ou depois do JSON.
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