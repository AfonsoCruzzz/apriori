# carregar_dados.py - VERSÃO CORRIGIDA
import pandas as pd
import numpy as np
import os
from pathlib import Path

def carregar_e_limpar_dados():
    """
    Função principal para carregar e limpar todos os ficheiros CSV
    COM CORREÇÃO PARA A ESTRUTURA REAL DOS DADOS
    """
    
    # Obter o diretório atual do script
    current_dir = Path(__file__).parent
    data_dir = current_dir.parent / 'dados'
    
    print(f"📂 Diretório de dados: {data_dir}")
    
    # Verificar se a pasta dados existe
    if not data_dir.exists():
        print("❌ Pasta 'dados' não encontrada!")
        return None
    
    # 1. Carregar dados demográficos
    print("📊 Carregando dados demográficos...")
    
    try:
        # DENSIDADE - estrutura corrigida
        densidade_path = data_dir / 'densidadePOPconcelho.csv'
        print(f"   Procurando: {densidade_path}")
        
        # O ficheiro tem: linha 0: vazia, linha 1: cabeçalho real
        densidade = pd.read_csv(densidade_path, sep=';', encoding='latin-1', skiprows=1)
        print("   ✅ Densidade carregada")
        
        # Mostrar estrutura real
        print(f"   Colunas reais: {list(densidade.columns)}")
        print(f"   Primeiras linhas reais:")
        print(densidade.head(3))
        
        # CORREÇÃO: As colunas reais são diferentes
        # Vamos usar a primeira coluna como 'Freguesia' e a segunda como 'Densidade'
        densidade = densidade.rename(columns={
            densidade.columns[0]: 'Freguesia',
            densidade.columns[1]: 'Densidade'  # Esta é a coluna 'HM' - total
        })
        
        # Manter apenas as colunas que precisamos
        densidade = densidade[['Freguesia', 'Densidade']].dropna()
        
        # Converter densidade para numérico (substituir vírgula por ponto)
        densidade['Densidade'] = densidade['Densidade'].str.replace(',', '.').astype(float)
        
        print(f"   ✅ Densidade processada: {len(densidade)} freguesias")
        
    except Exception as e:
        print(f"❌ Erro ao carregar densidade: {e}")
        return None
    
    try:
        # IDADE MÉDIA - estrutura corrigida
        idade_path = data_dir / 'idadeMconcelho.csv'
        idade = pd.read_csv(idade_path, sep=';', encoding='latin-1')
        print("   ✅ Idade média carregada")
        
        print(f"   Colunas reais: {list(idade.columns)}")
        print(idade.head(2))
        
        # CORREÇÃO: Renomear baseado nas colunas reais
        idade = idade.rename(columns={
            idade.columns[0]: 'Freguesia',
            idade.columns[1]: 'Idade_Media'
        })
        idade = idade[['Freguesia', 'Idade_Media']].dropna()
        
        # Converter idade para numérico
        idade['Idade_Media'] = idade['Idade_Media'].str.replace(',', '.').astype(float)
        
    except Exception as e:
        print(f"❌ Erro ao carregar idade: {e}")
        return None
    
    try:
        # PODER DE COMPRA - estrutura corrigida
        poder_path = data_dir / 'compraConcelhoAT.csv'
        poder_compra = pd.read_csv(poder_path, sep=';', encoding='latin-1')
        print("   ✅ Poder de compra carregado")
        
        print(f"   Colunas reais: {list(poder_compra.columns)}")
        print(poder_compra.head(2))
        
        # CORREÇÃO: Renomear baseado nas colunas reais
        poder_compra = poder_compra.rename(columns={
            poder_compra.columns[0]: 'Concelho',
            poder_compra.columns[1]: 'Poder_Compra'
        })
        
        # Converter poder de compra para numérico
        poder_compra['Poder_Compra'] = poder_compra['Poder_Compra'].str.replace(',', '.').astype(float)
        
    except Exception as e:
        print(f"❌ Erro ao carregar poder de compra: {e}")
        return None
    
    # 2. Carregar dados do mercado automóvel
    print("🚗 Carregando dados do mercado automóvel...")
    
    try:
        # MARCAS MAIS VENDIDAS
        marcas_path = data_dir / 'marcasmaisvendidas.csv'
        marcas = pd.read_csv(marcas_path, sep=';', encoding='latin-1')
        print(f"   Colunas marcas: {list(marcas.columns)}")
        
        marcas = marcas.rename(columns={
            marcas.columns[0]: 'Marca',
            marcas.columns[1]: 'Vendas_Setembro'
        })
        marcas = marcas[['Marca', 'Vendas_Setembro']].dropna()
        print("   ✅ Marcas carregadas")
        
    except Exception as e:
        print(f"❌ Erro ao carregar marcas: {e}")
        marcas = pd.DataFrame()
    
    try:
        # TIPOS DE COMBUSTÍVEL - tem linha extra de cabeçalho
        combustivel_path = data_dir / 'tipodecombustivel.csv'
        combustivel = pd.read_csv(combustivel_path, sep=';', encoding='latin-1', skiprows=1)
        print(f"   Colunas combustivel: {list(combustivel.columns)}")
        
        combustivel = combustivel.rename(columns={
            combustivel.columns[0]: 'Tipo_Energia',
            combustivel.columns[1]: 'Vendas_Ligeiros_Setembro'
        })
        combustivel = combustivel[['Tipo_Energia', 'Vendas_Ligeiros_Setembro']].dropna()
        combustivel['Vendas_Ligeiros_Setembro'] = combustivel['Vendas_Ligeiros_Setembro'].astype(str).str.replace(',', '.').astype(float)

        print("   ✅ Combustível carregado")
        
    except Exception as e:
        print(f"❌ Erro ao carregar combustível: {e}")
        combustivel = pd.DataFrame()
    
    try:
        # LIGEIROS POR ENERGIA
        ligeiros_path = data_dir / 'ligeirosSetembroEnergia.csv'
        ligeiros = pd.read_csv(ligeiros_path, sep=';', encoding='latin-1')
        print(f"   Colunas ligeiros: {list(ligeiros.columns)}")
        print("   ✅ Ligeiros carregados")
        
        # Corrigir encoding dos nomes das colunas
        ligeiros.columns = [col.replace('Gasˇleo', 'Gasoleo')
                           .replace('ElÚtrico', 'Eletrico')
                           .replace('PHEV/Gasˇleo', 'PHEV/Gasoleo')
                           .replace('HEV/Gasˇleo', 'HEV/Gasoleo')
                           .replace('Gasolina/GPL', 'Gasolina_GPL') 
                           for col in ligeiros.columns]
        
    except Exception as e:
        print(f"❌ Erro ao carregar ligeiros: {e}")
        ligeiros = pd.DataFrame()
    
    try:
        # PESADOS POR ENERGIA
        pesados_path = data_dir / 'pesadosSetembroEnergia.csv'
        pesados = pd.read_csv(pesados_path, sep=';', encoding='latin-1')
        print(f"   Colunas pesados: {list(pesados.columns)}")
        print("   ✅ Pesados carregados")
        
    except Exception as e:
        print(f"❌ Erro ao carregar pesados: {e}")
        pesados = pd.DataFrame()
    
    print("\n✅ RESUMO DOS DADOS CARREGADOS:")
    print(f"   • Densidade: {len(densidade)} freguesias")
    print(f"   • Idade: {len(idade)} freguesias") 
    print(f"   • Poder Compra: {len(poder_compra)} concelhos")
    print(f"   • Marcas: {len(marcas)} marcas")
    print(f"   • Ligeiros: {len(ligeiros)} marcas com dados de energia")
    
    return {
        'densidade': densidade,
        'idade': idade,
        'poder_compra': poder_compra,
        'marcas': marcas,
        'combustivel': combustivel,
        'ligeiros': ligeiros,
        'pesados': pesados
    }

# TESTE SIMPLES
if __name__ == "__main__":
    print("🧪 TESTE DE CARREGAMENTO - VERSÃO CORRIGIDA")
    print("=" * 50)
    
    dados = carregar_e_limpar_dados()
    
    if dados is not None:
        print("\n🎉 TODOS OS DADOS CARREGADOS COM SUCESSO!")
        print("=" * 40)
        
        for nome, df in dados.items():
            if df is not None and len(df) > 0:
                print(f"📊 {nome.upper():<12} | Registos: {len(df):>3} | Colunas: {list(df.columns)}")
    else:
        print("\n💥 FALHA NO CARREGAMENTO")