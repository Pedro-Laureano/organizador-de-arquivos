# Organizador de arquivos

Script em Python que organiza os arquivos soltos de uma pasta por tipo e mês. Por padrão ele só simula, e tudo que move pode ser desfeito.

```
foto.jpg       ->  Imagens/2026-12/foto.jpg
relatorio.pdf  ->  Documentos/2026-12/relatorio.pdf
dados.xyz      ->  Outros/2026-12/dados.xyz
```

## Como usar

Requer Python 3.12 ou mais recente. O programa usa só a biblioteca padrão, então não há nada para instalar.

```powershell
git clone https://github.com/Pedro-Laureano/organizador-de-arquivos.git
cd organizador-de-arquivos
python organizador.py exemplo
```

| Comando | O que faz |
|---|---|
| `python organizador.py PASTA` | Mostra o que seria movido, sem mover nada |
| `python organizador.py PASTA --aplicar` | Move os arquivos |
| `python organizador.py PASTA --desfazer` | Devolve os arquivos ao lugar original |

A pasta `exemplo` tem arquivos fictícios para testar sem risco.

## Como funciona

1. **Planeja:** define o destino de cada arquivo pela extensão e pela data de modificação.
2. **Registra:** grava o plano em `.organizador.json` antes de mover, para que dê para desfazer mesmo se o programa for interrompido.
3. **Move:** se o nome já existir no destino, usa `foto (1).jpg` em vez de sobrescrever.

Subpastas, arquivos que começam com ponto e downloads incompletos são ignorados.

## Limitações

- O tipo é definido pela extensão, não pelo conteúdo do arquivo.
- `--desfazer` reverte todas as execuções registradas, não só a última, e não remove as pastas vazias.

## Testes

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.venv\Scripts\python.exe -m pytest
```
