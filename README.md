# Painel de Emendas Parlamentares Federais

Dashboard de acompanhamento da execução de emendas parlamentares federais, com foco em **Transferências Especiais**, desenvolvido para a DCGCE (Diretoria Central de Gestão de Convênios de Entrada) — SCC/MG.

---

## Visão Geral

O projeto consolida dados da API **TransfereGov** (Governo Federal) e de bases internas do SIAFI e SIGCON-ENTRADA para alimentar painéis no Power BI que permitem acompanhar:

- Volume e execução de emendas parlamentares (2015–2025)
- Situação dos planos de ação e de trabalho de Transferências Especiais
- Perfil de parlamentares e distribuição geográfica do votos
- Arrecadação e execução orçamentária

---

## Estrutura do Projeto

```
painel_de_emendas_parlamentares_federais/
├── assets/
│   └── Tela de fundo/       # Imagens de fundo dos dashboards
├── data/
│   ├── raw/                 # Dados fonte (SIAFI, emendas, geografia etc.)
│   └── processed/           # Outputs gerados pelos scripts ETL
├── dashboards/
│   ├── painel_de_emendas_v1.pbix   # Dashboard principal (Power BI)
│   └── Mobile.pbix                 # Versão mobile
├── docs/
│   ├── Code Book finalizado.pdf    # Dicionário de dados
│   ├── Code Book MEDIDAS.docx
│   └── Considerações painel de emendas v1.txt
├── scripts/
│   ├── python/
│   │   ├── config.py                  # Constantes (proxy, paths)
│   │   ├── clean_transferencias.py    # Padronização de nomes de executores
│   │   └── .env.example               # Template de variáveis de ambiente
│   └── r/
│       └── api_transferencias.R       # ETL: coleta e consolida dados da API
├── .env.example             # Template de variáveis de ambiente (raiz)
├── .gitignore
└── painel_de_emendas_v1.Rproj
```

> **Nota:** Arquivos de dados (`.xlsx`, `.xls`) e dashboards (`.pbix`) não são versionados. Veja `.gitignore`.

---

## Fluxo de Dados

```
API TransfereGov  ──►  scripts/r/api_transferencias.R
                             │
                             ▼
                     data/processed/
                     Base de controle TEs.xlsx
                             │
                             ▼
              scripts/python/clean_transferencias.py
              (padroniza nomes via data/raw/UO.xlsx)
                             │
                             ▼
                     data/processed/
                     base_de_controle_..._DD-MM-AA.xlsx
                             │
                             ▼
                     dashboards/painel_de_emendas_v1.pbix
```

---

## Pré-requisitos

| Ferramenta | Versão mínima |
|---|---|
| R | 4.x |
| Python | 3.9+ |
| Power BI Desktop | Qualquer versão recente |

**Pacotes R** (instale com `install.packages()`):
`openssl`, `jsonlite`, `jose`, `httr`, `dplyr`, `openxlsx`, `scales`, `formattable`

**Pacotes Python** (instale com `pip`):
```bash
pip install pandas openpyxl python-dotenv requests
```

---

## Configuração

### 1. Variáveis de ambiente (proxy)

```bash
# Na raiz do projeto
cp .env.example .env
```

Edite o `.env` com suas credenciais de rede:

```env
PROXY_USER=seu_usuario
PROXY_PASS=sua_senha
PROXY_HOST=proxycamg.prodemge.gov.br
PROXY_PORT=8080
```

> O arquivo `.env` está no `.gitignore` e nunca deve ser commitado.

### 2. Dados iniciais

Coloque as bases de dados fonte em `data/raw/`:
- `UO.xlsx` — mapeamento de Unidades Orçamentárias (necessário para o script Python)
- Demais bases do SIAFI e de emendas conforme necessário

---

## Como Usar

### Etapa 1 — Coletar dados da API (R)

Execute o script no RStudio ou via terminal:

```r
source("scripts/r/api_transferencias.R")
```

O script consulta a API TransfereGov, consolida os dados e salva o resultado em `data/processed/`.

### Etapa 2 — Padronizar nomes de executores (Python)

```bash
cd scripts/python
python clean_transferencias.py
```

O script lê a base gerada na etapa anterior, aplica o mapeamento de nomes e salva uma nova versão datada em `data/processed/`.

### Etapa 3 — Atualizar o Power BI

Abra `dashboards/painel_de_emendas_v1.pbix` no Power BI Desktop e atualize as fontes de dados apontando para os arquivos em `data/processed/`.

---

## Organização dos Dados

| Pasta | Descrição |
|---|---|
| `data/raw/` | Dados fonte: SIAFI, emendas 2015–2025, geografia, municípios, calendário, arrecadação |
| `data/processed/` | Bases consolidadas geradas pelos scripts ETL |

---

## Contribuição

1. Crie uma branch a partir de `main`: `git checkout -b feature/minha-feature`
2. Faça suas alterações nos scripts em `scripts/`
3. Commit com mensagem descritiva: `git commit -m "feat: descrição da mudança"`
4. Abra um Pull Request

---

## Contato

Desenvolvido pela equipe **DCGCE — SCC/MG**.
