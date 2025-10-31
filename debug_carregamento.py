# debug_carregamento.py (coloca na pasta principal)
import os
import pandas as pd

print("🔍 DEBUG - LISTANDO FICHEIROS")
print("=" * 50)

# Listar ficheiros no diretório atual
current_dir = os.getcwd()
print(f"Diretório atual: {current_dir}")

print("\n📁 Conteúdo do diretório:")
for item in os.listdir(current_dir):
    print(f"  {item}")

# Verificar se existe pasta dados
data_dir = os.path.join(current_dir, 'dados')
if os.path.exists(data_dir):
    print(f"\n📂 Conteúdo da pasta 'dados':")
    for item in os.listdir(data_dir):
        print(f"  {item}")
else:
    print(f"\n❌ Pasta 'dados' não encontrada em: {data_dir}")

# Tentar carregar um ficheiro específico
try:
    test_file = os.path.join(data_dir, 'densidadePOPconcelho.csv')
    if os.path.exists(test_file):
        print(f"\n🧪 Testando carregamento de: {test_file}")
        df_test = pd.read_csv(test_file, sep=';', encoding='latin-1', nrows=5)
        print("✅ Carregamento bem-sucedido!")
        print(df_test)
    else:
        print(f"\n❌ Ficheiro não encontrado: {test_file}")
except Exception as e:
    print(f"❌ Erro no carregamento: {e}")