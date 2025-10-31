# main.py
import sys
import os
from pathlib import Path

# Adicionar a pasta scripts ao path
current_dir = Path(__file__).parent
scripts_dir = current_dir / 'scripts'
sys.path.append(str(scripts_dir))

def main():
    print("🚗 ANÁLISE COMPLETA PARA STAND AUTOMÓVEL")
    print("=" * 60)
    print("📍 Objetivo: Encontrar as 3 melhores freguesias no Porto")
    print("              e recomendar mix ideal de automóveis")
    print("=" * 60)
    
    try:
        from scripts.carregar_dados import carregar_e_limpar_dados
        from scripts.mapeamento_concelhos import criar_dataset_consolidado, mapeamento_concelho_freguesia
        from scripts.apriori_analise import main_apriori
        from scripts.recomendacao_carros import analisar_recomendacoes_automoveis
        
        # 1. Carregar dados
        print("\n📥 FASE 1: Carregamento de dados...")
        dados = carregar_e_limpar_dados()
        if not dados:
            print("❌ Falha no carregamento. Verifique os ficheiros.")
            return
        
        # 2. Consolidar freguesias
        print("\n🔄 FASE 2: Consolidação de freguesias...")
        df_freguesias = criar_dataset_consolidado(dados, mapeamento_concelho_freguesia)
        print(f"   ✅ {len(df_freguesias)} freguesias consolidadas")
        
        # 3. Análise Apriori para melhores freguesias
        print("\n🔍 FASE 3: Análise Apriori...")
        melhores, regras, df_categorizado = main_apriori(df_freguesias)
        
        if melhores:
            # 4. Recomendações de automóveis
            print("\n🚗 FASE 4: Recomendações de automóveis...")
            analisar_recomendacoes_automoveis(melhores, df_categorizado, dados)
            
            print("\n" + "="*60)
            print("🎉 ANÁLISE CONCLUÍDA COM SUCESSO!")
            print("="*60)
            print("\n💡 PRÓXIMOS PASSOS:")
            print("   1. Contactar câmara municipal das freguesias selecionadas")
            print("   2. Analisar disponibilidade de espaços comerciais")
            print("   3. Estudar concorrência local")
            print("   4. Desenvolver plano de negócio detalhado")
            
        else:
            print("❌ Não foi possível completar a análise Apriori")
            
    except Exception as e:
        print(f"❌ Erro durante a análise: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()