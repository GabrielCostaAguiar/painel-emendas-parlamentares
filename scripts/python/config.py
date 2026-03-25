"""
Configurações globais do projeto.
As credenciais são lidas de variáveis de ambiente definidas no arquivo .env da raiz.
Copie .env.example para .env e preencha com os valores reais.
"""

import os
from dotenv import load_dotenv

# Carrega variáveis do arquivo .env (se existir)
load_dotenv()

# --- Proxy ---
PROXY_USER = os.getenv("PROXY_USER", "")
PROXY_PASS = os.getenv("PROXY_PASS", "")
PROXY_HOST = os.getenv("PROXY_HOST", "proxycamg.prodemge.gov.br")
PROXY_PORT = os.getenv("PROXY_PORT", "8080")

PROXY_URL = f"http://{PROXY_USER}:{PROXY_PASS}@{PROXY_HOST}:{PROXY_PORT}"
NO_PROXY = "localhost,127.0.0.1"

# --- Pastas do projeto (relativas à raiz) ---
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_RAW_DIR = os.path.join(ROOT_DIR, "data", "raw")
DATA_PROCESSED_DIR = os.path.join(ROOT_DIR, "data", "processed")
