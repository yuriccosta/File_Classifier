# Classifier

A ideia do projeto é 


# Classifier

Projeto simples para organizar arquivos locais usando regras definidas pelo usuário.

Resumo
- Organiza arquivos movendo-os para pastas de destino com base em uma classificação automática.
- Classificação inicial feita apenas pelo nome do arquivo, usando um modelo local via Ollama.

Recursos
- Classifica arquivos em categorias (Computação, Trabalho, Documentos, Vídeos, Gerais) conforme regras definidas.
- Processa arquivos em lotes e gera uma resposta JSON com a categoria de cada item.
- Move os arquivos para pastas correspondentes dentro da mesma pasta base.

Requisitos
- Python 3.8+
- Ollama instalado e em execução (modelo local configurado)
- Biblioteca Python `ollama` (instale com `pip install ollama`)

Configuração
- Ajuste o modelo em `classificador.py` na variável `AI_MODEL` se necessário.
- Por padrão o script aponta para a pasta `Downloads` do usuário (`/home/zzalfa/Downloads`). Altere a variável `folder` em `main()` para outro caminho se desejar.

Uso
1. (Opcional) crie e ative um ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate
pip install ollama
```

2. Execute o organizador:

```bash
python classificador.py
```

Como funciona
- O script lê os nomes dos arquivos na pasta configurada e envia lotes para o modelo via Ollama.
- O modelo deve retornar um JSON onde cada chave é o índice/nome do arquivo enviado e o valor é a categoria escolhida.
- O script então cria as pastas de destino (se necessário) e move os arquivos para elas.

Observações
- O funcionamento depende do modelo local (Ollama) e do formato exato do JSON retornado; o prompt no script força um formato específico.
- Teste primeiro em uma cópia da pasta ou com alguns arquivos para evitar movimentos indesejados.

Contribuições
- Ajuste as regras no texto `category` em `classificador.py` para mudar a lógica de classificação.

Licença
- Sem licença específica. Use conforme desejar.

Inicialmente vamos tentar classificar arquivos olhando apenas seu nome utilizando um modelo local com Ollama.
