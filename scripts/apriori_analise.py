# apriori_analise.py
import pandas as pd
import numpy as np
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder
import warnings
warnings.filterwarnings('ignore')

def categorizar_dados_apriori(df):
    """
    Categoriza os dados para uso no algoritmo Apriori
    """
    df_cat = df.copy()
    
    # Analisar estatísticas para definir limiares inteligentes
    print("📈 Estatísticas dos dados:")
    print(f"Densidade - Média: {df['Densidade'].mean():.2f}, Mediana: {df['Densidade'].median():.2f}")
    print(f"Idade Média - Média: {df['Idade_Media'].mean():.2f}, Mediana: {df['Idade_Media'].median():.2f}")
    print(f"Poder Compra - Média: {df['Poder_Compra'].mean():.2f}, Mediana: {df['Poder_Compra'].median():.2f}")
    
    # Categorização baseada em análise dos dados
    # Densidade
    df_cat['Densidade_Cat'] = pd.cut(df_cat['Densidade'], 
                                    bins=[0, 1000, 3000, float('inf')],
                                    labels=['Baixa', 'Média', 'Alta'])
    
    # Idade média
    df_cat['Idade_Cat'] = pd.cut(df_cat['Idade_Media'],
                                bins=[0, 43, 47, float('inf')],
                                labels=['Jovem', 'Adulto', 'Sénior'])
    
    # Poder de compra
    df_cat['Poder_Compra_Cat'] = pd.cut(df_cat['Poder_Compra'],
                                       bins=[0, 95, 110, float('inf')],
                                       labels=['Baixo', 'Médio', 'Alto'])
    
    print("\n📊 Distribuição das categorias:")
    print(f"   Densidade: {df_cat['Densidade_Cat'].value_counts().to_dict()}")
    print(f"   Idade: {df_cat['Idade_Cat'].value_counts().to_dict()}")
    print(f"   Poder Compra: {df_cat['Poder_Compra_Cat'].value_counts().to_dict()}")
    
    return df_cat

def criar_transacoes_apriori(df_categorizado):
    """
    Cria transações para o algoritmo Apriori
    """
    transacoes = []
    
    for _, row in df_categorizado.iterrows():
        transacao = [
            f"Densidade_{row['Densidade_Cat']}",
            f"PoderCompra_{row['Poder_Compra_Cat']}",
            f"Idade_{row['Idade_Cat']}",
            f"Concelho_{row['Concelho']}",
            f"Freguesia_{row['Freguesia']}"
        ]
        transacoes.append(transacao)
    
    print(f"✅ Criadas {len(transacoes)} transações para análise")
    return transacoes

def aplicar_algoritmo_apriori(transacoes, min_support=0.1, min_confidence=0.6):
    """
    Aplica o algoritmo Apriori e gera regras de associação
    """
    print(f"\n🔍 Aplicando algoritmo Apriori...")
    print(f"   Min Support: {min_support}, Min Confidence: {min_confidence}")
    
    # Converter transações para formato binário
    te = TransactionEncoder()
    te_array = te.fit(transacoes).transform(transacoes)
    df_transacoes = pd.DataFrame(te_array, columns=te.columns_)
    
    print(f"   Dataset de transações: {df_transacoes.shape}")
    
    # Aplicar algoritmo Apriori
    frequent_itemsets = apriori(df_transacoes, min_support=min_support, 
                               use_colnames=True, max_len=4)
    
    print(f"   ✅ Encontrados {len(frequent_itemsets)} itemsets frequentes")
    
    if len(frequent_itemsets) > 0:
        # Gerar regras de associação
        regras = association_rules(frequent_itemsets, metric="confidence", 
                                 min_threshold=min_confidence)
        
        print(f"   ✅ Geradas {len(regras)} regras de associação")
        
        # Ordenar regras por lift (mais relevantes primeiro)
        regras = regras.sort_values('lift', ascending=False)
        
        return regras, df_transacoes, frequent_itemsets
    else:
        print("   ⚠️  Nenhum itemset frequente encontrado. Ajuste o min_support.")
        return None, df_transacoes, frequent_itemsets

def encontrar_melhores_freguesias(regras, df_categorizado, top_n=3):
    """
    Encontra as melhores freguesias baseado nas regras de associação
    """
    print(f"\n🏆 Analisando {len(regras)} regras para encontrar melhores freguesias...")
    
    # Critérios desejáveis para um stand automóvel
    criterios_desejaveis = {
        'Densidade_Alta': 3.0,      # Muitos potenciais clientes
        'Densidade_Média': 1.5,     # Densidade razoável
        'PoderCompra_Alto': 3.0,    # Capacidade de comprar carros
        'PoderCompra_Médio': 1.5,   # Poder de compra razoável
        'Idade_Adulto': 2.0,        # Idade típica de compra de carro
        'Concelho_Porto': 2.0,      # Localização central
        'Concelho_Matosinhos': 1.5,
        'Concelho_Vila Nova de Gaia': 1.2
    }
    
    # Pontuar cada freguesia
    pontuacao_freguesias = {}
    
    for freguesia in df_categorizado['Freguesia']:
        item_freguesia = f"Freguesia_{freguesia}"
        pontuacao = 0
        
        # Verificar regras onde a freguesia é consequente
        for _, regra in regras.iterrows():
            antecedentes = regra['antecedents']
            consequentes = regra['consequents']
            confianca = regra['confidence']
            lift = regra['lift']
            
            # Se a freguesia está nos consequentes
            if item_freguesia in consequentes:
                # Pontuar baseado nos antecedentes (critérios desejáveis)
                for criterio, peso in criterios_desejaveis.items():
                    if criterio in antecedentes:
                        # Pontuação = confiança × lift × peso do critério
                        pontuacao += confianca * lift * peso
        
        # Adicionar pontuação base baseada nas características diretas
        freguesia_data = df_categorizado[df_categorizado['Freguesia'] == freguesia].iloc[0]
        
        for criterio, peso in criterios_desejaveis.items():
            if (f"Densidade_{freguesia_data['Densidade_Cat']}" == criterio or
                f"PoderCompra_{freguesia_data['Poder_Compra_Cat']}" == criterio or
                f"Idade_{freguesia_data['Idade_Cat']}" == criterio or
                f"Concelho_{freguesia_data['Concelho']}" == criterio):
                pontuacao += peso * 0.5  # Pontuação base menor
        
        pontuacao_freguesias[freguesia] = pontuacao
    
    # Ordenar por pontuação
    melhores = sorted(pontuacao_freguesias.items(), key=lambda x: x[1], reverse=True)[:top_n]
    
    return melhores, pontuacao_freguesias

def analisar_melhores_freguesias(melhores_freguesias, df_categorizado):
    """
    Analisa e exibe as melhores freguesias
    """
    print("\n" + "="*70)
    print("🏆 TOP 3 MELHORES FREGUESIAS PARA STAND AUTOMÓVEL")
    print("="*70)
    
    for i, (freguesia, pontuacao) in enumerate(melhores_freguesias, 1):
        dados_freg = df_categorizado[df_categorizado['Freguesia'] == freguesia].iloc[0]
        print(f"\n{i}º LUGAR: {freguesia}")
        print(f"   📍 Pontuação: {pontuacao:.2f}")
        print(f"   🏙️  Concelho: {dados_freg['Concelho']}")
        print(f"   👥 Densidade: {dados_freg['Densidade']:.0f} hab/km² ({dados_freg['Densidade_Cat']})")
        print(f"   💰 Poder de Compra: {dados_freg['Poder_Compra']} ({dados_freg['Poder_Compra_Cat']})")
        print(f"   👨‍👩‍👧‍👦 Idade Média: {dados_freg['Idade_Media']} anos ({dados_freg['Idade_Cat']})")
        print("-" * 50)

def mostrar_regras_importantes(regras, melhores_freguesias, top_regras=5):
    """
    Mostra as regras mais importantes encontradas
    """
    print(f"\n🔍 TOP {top_regras} REGRAS MAIS RELEVANTES:")
    print("="*50)
    
    for i, (_, regra) in enumerate(regras.head(top_regras).iterrows(), 1):
        antecedentes = list(regra['antecedents'])
        consequentes = list(regra['consequents'])
        support = regra['support']
        confidence = regra['confidence']
        lift = regra['lift']
        
        print(f"{i}. SE {antecedentes} → ENTÃO {consequentes}")
        print(f"   📊 Suporte: {support:.3f}, Confiança: {confidence:.3f}, Lift: {lift:.3f}")
        print()

# Função principal
def main_apriori(df_freguesias):
    """
    Executa a análise completa Apriori
    """
    print("\n🚀 INICIANDO ANÁLISE APRIORI")
    print("=" * 50)
    
    # 1. Categorizar dados
    df_categorizado = categorizar_dados_apriori(df_freguesias)
    
    # 2. Criar transações
    transacoes = criar_transacoes_apriori(df_categorizado)
    
    # 3. Aplicar Apriori
    regras, df_transacoes, frequent_itemsets = aplicar_algoritmo_apriori(
        transacoes, min_support=0.1, min_confidence=0.6
    )
    
    if regras is not None and len(regras) > 0:
        # 4. Encontrar melhores freguesias
        melhores, todas_pontuacoes = encontrar_melhores_freguesias(regras, df_categorizado)
        
        # 5. Analisar resultados
        analisar_melhores_freguesias(melhores, df_categorizado)
        
        # 6. Mostrar regras importantes
        mostrar_regras_importantes(regras, melhores)
        
        return melhores, regras, df_categorizado
    else:
        print("❌ Não foi possível gerar regras. Tente ajustar os parâmetros.")
        return None, None, df_categorizado

# Teste
if __name__ == "__main__":
    from mapeamento_concelhos import criar_dataset_consolidado, mapeamento_concelho_freguesia
    from carregar_dados import carregar_e_limpar_dados
    
    dados = carregar_e_limpar_dados()
    if dados:
        df_freguesias = criar_dataset_consolidado(dados, mapeamento_concelho_freguesia)
        melhores, regras, df_categorizado = main_apriori(df_freguesias)