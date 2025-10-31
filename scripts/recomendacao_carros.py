# recomendacao_carros.py
import pandas as pd
import numpy as np

def preparar_dados_automoveis(dados):
    """
    Prepara os dados do mercado automóvel para análise
    """
    print("\n🚗 Preparando dados do mercado automóvel...")
    
    ligeiros = dados['ligeiros'].copy()
    
    # Calcular totais por marca e identificar energia preferida
    colunas_vendas = [col for col in ligeiros.columns if col != 'Marca']
    ligeiros['Total_Vendas'] = ligeiros[colunas_vendas].sum(axis=1)
    
    # Identificar energia preferida por marca
    def encontrar_energia_preferida(linha):
        colunas_energia = [col for col in colunas_vendas if col != 'Total_Vendas']
        return linha[colunas_energia].idxmax()
    
    ligeiros['Energia_Preferida'] = ligeiros.apply(encontrar_energia_preferida, axis=1)
    
    # Categorizar marcas por volume de vendas
    ligeiros['Categoria_Marca'] = pd.cut(ligeiros['Total_Vendas'],
                                        bins=[0, 200, 800, float('inf')],
                                        labels=['Pequena', 'Média', 'Grande'])
    
    print(f"   ✅ Processadas {len(ligeiros)} marcas")
    print(f"   📊 Distribuição por categoria: {ligeiros['Categoria_Marca'].value_counts().to_dict()}")
    
    return ligeiros

def recomendar_mix_automoveis(df_ligeiros, perfil_freguesia):
    """
    Recomenda mix de automóveis baseado no perfil da freguesia
    """
    # Estratégias por perfil
    if perfil_freguesia['Poder_Compra_Cat'] == 'Alto' and perfil_freguesia['Idade_Cat'] == 'Jovem':
        # Perfil jovem com alto poder de compra: tecnologia e performance
        energias_prioritarias = ['Eletrico (BEV)', 'PHEV/Gasolina', 'HEV/Gasolina']
        categorias_prioritarias = ['Grande', 'Média']
        estrategia = "Tecnologia e performance para jovens com alto poder de compra"
        
    elif perfil_freguesia['Poder_Compra_Cat'] == 'Alto' and perfil_freguesia['Idade_Cat'] == 'Adulto':
        # Perfil adulto com alto poder de compra: conforto e família
        energias_prioritarias = ['Eletrico (BEV)', 'PHEV/Gasolina', 'HEV/Gasolina']
        categorias_prioritarias = ['Grande', 'Média']
        estrategia = "Conforto e tecnologia para famílias com alto poder de compra"
        
    elif perfil_freguesia['Poder_Compra_Cat'] == 'Alto' and perfil_freguesia['Idade_Cat'] == 'Sénior':
        # Perfil sénior com alto poder de compra: conforto e segurança
        energias_prioritarias = ['HEV/Gasolina', 'Eletrico (BEV)', 'Gasolina']
        categorias_prioritarias = ['Grande']
        estrategia = "Conforto e segurança para séniores com alto poder de compra"
        
    elif perfil_freguesia['Poder_Compra_Cat'] == 'Médio':
        # Poder de compra médio: equilíbrio custo-benefício
        energias_prioritarias = ['HEV/Gasolina', 'Gasolina', 'Gasolina_GPL']
        categorias_prioritarias = ['Média', 'Pequena']
        estrategia = "Equilíbrio custo-benefício para poder de compra médio"
        
    else:
        # Poder de compra baixo: economia
        energias_prioritarias = ['Gasolina', 'Gasolina_GPL', 'HEV/Gasolina']
        categorias_prioritarias = ['Pequena', 'Média']
        estrategia = "Economia e eficiência para poder de compra baixo"
    
    # Ajustar por densidade
    if perfil_freguesia['Densidade_Cat'] == 'Alta':
        # Áreas urbanas: mais elétricos e híbridos
        if 'Eletrico (BEV)' not in energias_prioritarias:
            energias_prioritarias.insert(0, 'Eletrico (BEV)')
        estrategia += " | Foco em veículos urbanos"
    
    # Filtrar marcas baseado nas prioridades
    recomendacoes = df_ligeiros[
        (df_ligeiros['Energia_Preferida'].isin(energias_prioritarias)) &
        (df_ligeiros['Categoria_Marca'].isin(categorias_prioritarias))
    ].nlargest(8, 'Total_Vendas')
    
    return recomendacoes, estrategia, energias_prioritarias

def analisar_tendencias_mercado(dados_automoveis):
    """
    Analisa tendências gerais do mercado automóvel
    """
    combustivel = dados_automoveis['combustivel']
    ligeiros = dados_automoveis['ligeiros']
    
    print("\n📈 TENDÊNCIAS DO MERCADO AUTOMÓVEL:")
    print("=" * 40)
    
    # Análise por tipo de energia
    print("🔌 DISTRIBUIÇÃO POR ENERGIA (Setembro 2025):")
    for _, row in combustivel.iterrows():
        print(f"   • {row['Tipo_Energia']}: {row['Vendas_Ligeiros_Setembro']} unidades")
    
    # Top marcas
    if 'Total_Vendas' in ligeiros.columns:
        top_marcas = ligeiros.nlargest(5, 'Total_Vendas')[['Marca', 'Total_Vendas', 'Energia_Preferida']]
        print(f"\n🏁 TOP 5 MARCAS (Setembro 2025):")
        for _, marca in top_marcas.iterrows():
            print(f"   • {marca['Marca']}: {marca['Total_Vendas']} vendas ({marca['Energia_Preferida']})")

def analisar_recomendacoes_automoveis(melhores_freguesias, df_categorizado, dados_automoveis):
    """
    Analisa e exibe recomendações de automóveis para as melhores freguesias
    """
    df_ligeiros = preparar_dados_automoveis(dados_automoveis)
    
    # Mostrar tendências de mercado primeiro
    analisar_tendencias_mercado(dados_automoveis)
    
    print("\n" + "="*70)
    print("🚗 RECOMENDAÇÕES DE MIX DE AUTOMÓVEIS POR FREGUESIA")
    print("="*70)
    
    for freguesia, pontuacao in melhores_freguesias:
        dados_freguesia = df_categorizado[df_categorizado['Freguesia'] == freguesia].iloc[0]
        
        print(f"\n📍 {freguesia} ({dados_freguesia['Concelho']})")
        print(f"   🎯 Pontuação Apriori: {pontuacao:.2f}")
        print(f"   👥 Perfil: Poder {dados_freguesia['Poder_Compra_Cat']} | "
              f"Idade {dados_freguesia['Idade_Cat']} | Densidade {dados_freguesia['Densidade_Cat']}")
        
        # Obter recomendações
        recomendacoes, estrategia, energias_prioritarias = recomendar_mix_automoveis(df_ligeiros, dados_freguesia)
        
        print(f"   💡 Estratégia: {estrategia}")
        
        print(f"   🔌 Energias Prioritárias:")
        for energia in energias_prioritarias[:3]:  # Mostrar top 3
            count = len(recomendacoes[recomendacoes['Energia_Preferida'] == energia])
            print(f"      • {energia}: {count} marcas")
        
        print(f"   🏁 TOP 5 MARCAS RECOMENDADAS:")
        for i, (_, marca) in enumerate(recomendacoes.head(5).iterrows(), 1):
            print(f"      {i}. {marca['Marca']} | {marca['Energia_Preferida']} | "
                  f"{marca['Total_Vendas']} vendas | {marca['Categoria_Marca']}")
        
        print("-" * 50)

# Teste
if __name__ == "__main__":
    from mapeamento_concelhos import criar_dataset_consolidado, mapeamento_concelho_freguesia
    from carregar_dados import carregar_e_limpar_dados
    from apriori_analise import main_apriori
    
    dados = carregar_e_limpar_dados()
    if dados:
        df_freguesias = criar_dataset_consolidado(dados, mapeamento_concelho_freguesia)
        melhores, regras, df_categorizado = main_apriori(df_freguesias)
        
        if melhores:
            analisar_recomendacoes_automoveis(melhores, df_categorizado, dados)