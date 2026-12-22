# ============================================================
# Projeto: Loja Aurora
#
# Curso: Análise de Dados
# Módulo: Projeto de analise de dados
# Instituição: CEASE Digital
#
# Aluna:
#   - Samiris Santos
#   - Beatriz Mota
#
# connection.py
# Ficheiro de configuração
#
# ============================================================

#Importação das bibliotecas
import os
from dotenv import load_dotenv

# le o .env da raiz e diz as credenciais
load_dotenv()

host = os.getenv("MYSQL_HOST")
port = int(os.getenv("MYSQL_PORT"))
user = os.getenv("MYSQL_USER")
password = os.getenv("MYSQL_PASSWORD")
database = os.getenv("MYSQL_DATABASE")
