# ⚡ Velocidade_Net — Internet Speed Test

Aplicativo de **desktop para Windows** que mede a velocidade da sua conexão com a internet. Com um clique em **Iniciar Teste**, ele mostra a velocidade de **download** e de **upload** em Mbps, em uma janela simples e leve.

Feito em **Python**, com interface **Tkinter** e testes feitos pela biblioteca **speedtest-cli**.

## Funcionalidades

- Teste de **download** e **upload** com um clique
- Resultado em **Mbps**, com duas casas decimais
- Mensagem "Testando..." enquanto a medição está em andamento (a janela **não trava** durante o teste)
- Botão desativado durante o teste, para não iniciar duas medições ao mesmo tempo
- Aviso de **"Erro"** caso o teste não consiga ser concluído (por exemplo, sem internet)
- Janela compacta (370 × 200), com ícones de velocímetro, download e upload
- Pode ser transformado em um **executável (.exe)**, que roda sem precisar do Python instalado

## Como funciona

1. O app se conecta a um servidor de teste de velocidade, usando a biblioteca `speedtest-cli`.
2. Mede a velocidade de download e depois a de upload, em segundo plano.
3. Converte o resultado de bits por segundo para Mbps (dividindo por 1024 × 1024) e mostra na tela.

> **Observação:** como a conversão usa 1024 × 1024, os valores podem ficar um pouco abaixo dos mostrados por sites e apps que dividem por 1.000.000.

## Requisitos

- Windows
- Python 3.12 ou mais novo (indicado em `.python-version` e `pyproject.toml`)
- Bibliotecas:
  - [`Pillow`](https://pypi.org/project/pillow/) 12.1.1: carrega e redimensiona os ícones
  - [`speedtest-cli`](https://pypi.org/project/speedtest-cli/) 2.1.3: faz o teste de velocidade (é importada no código como `speedtest`)
  - [`PyInstaller`](https://pyinstaller.org/): só é necessário para gerar o `.exe`
- O **Tkinter** já vem junto com o Python no Windows.

## Estrutura do projeto

```
Velocidade_Net/
├── Internet_Test.py     # Programa principal (interface e teste de velocidade)
├── Internet_Test.spec   # Configuração do PyInstaller para gerar o .exe
├── Test-Net.ico         # Ícone do executável
├── speed-icon.png       # Logo (velocímetro) do topo da janela
├── down-icon.png        # Ícone de download
├── up-icon.png          # Ícone de upload
├── teste.py             # Rascunho da função de teste (sem interface)
├── pyproject.toml       # Dados do projeto e dependências (uv)
├── requirements.txt     # Dependências para instalar com pip
├── .python-version      # Versão do Python usada no projeto
└── README.md            # Este arquivo
```

> Os arquivos de imagem (`.png`) precisam ficar **na mesma pasta** do `Internet_Test.py`.

## Como executar

### Opção 1 — com uv (recomendada)

```bash
uv sync
uv run python Internet_Test.py
```

O `uv` cria o ambiente virtual e instala as dependências do `pyproject.toml` automaticamente.

### Opção 2 — com pip

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python Internet_Test.py
```

Depois, é só clicar em **Iniciar Teste** e aguardar o resultado.

## Como gerar o executável (.exe)

Com o ambiente virtual ativo:

```bash
pip install pyinstaller
pyinstaller Internet_Test.spec
```

Com o uv, em um comando só:

```bash
uv run --with pyinstaller pyinstaller Internet_Test.spec
```

O executável será criado em `dist/Internet_Test.exe`. Ele é gerado **sem janela de console** (`console=False`), usa o ícone `Test-Net.ico` e leva os três PNGs dentro dele. Rode o comando na pasta onde estão o `.spec` e as imagens.

## Dicas e solução de problemas

- **Aparece "Erro" no lugar dos valores:** confira se o computador está conectado à internet e tente de novo. Se persistir, atualize a biblioteca com `pip install --upgrade speedtest-cli`.
- **"Erro" mesmo com internet funcionando:** veja se não há um pacote chamado `speedtest` (sem o `-cli`) instalado no ambiente. Ele esconde o `speedtest-cli`. Para tirar: `pip uninstall speedtest`.
- **Resultados muito diferentes de outros sites:** feche downloads, streaming e outros aparelhos que estejam usando a rede, e repita o teste algumas vezes. Os servidores e a conversão para Mbps podem variar.

## Tecnologias

- Python 3.12
- Tkinter (interface gráfica)
- Pillow (imagens)
- speedtest-cli (medição de velocidade)
- PyInstaller (geração do executável)
- uv (gerenciador de ambiente e dependências)

---

Desenvolvido por [Carlos Hisaba](https://hisaba-dev.com/).  
© 2026 Todos os direitos reservados.
