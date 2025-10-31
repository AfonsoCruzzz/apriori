# mapeamento_concelhos.py
import pandas as pd

# Mapeamento concelho-freguesia (baseado na análise dos dados)
mapeamento_concelho_freguesia = {
    'Espinho': ['Espinho', 'Paramos', 'Silvalde', 'União das freguesias de Anta e Guetim'],
    'Gondomar': ['Baguim do Monte (Rio Tinto)', 'Lomba', 'Rio Tinto', 
                'União das freguesias de Fânzeres e São Pedro da Cova',
                'União das freguesias de Foz do Sousa e Covelo',
                'União das freguesias de Gondomar (São Cosme), Valbom e Jovim',
                'União das freguesias de Melres e Medas'],
    'Maia': ['Águas Santas', 'Castêlo da Maia', 'Cidade da Maia', 'Folgosa',
            'Milheirós', 'Moreira', 'Nogueira e Silva Escura', 'Pedrouços',
            'São Pedro Fins', 'Vila Nova da Telha'],
    'Matosinhos': ['União das freguesias de Custóias, Leça do Balio e Guifões',
                  'União das freguesias de Matosinhos e Leça da Palmeira',
                  'União das freguesias de Perafita, Lavra e Santa Cruz do Bispo',
                  'União das freguesias de São Mamede de Infesta e Senhora da Hora'],
    'Porto': ['Bonfim', 'Campanhã', 'Paranhos', 'Ramalde',
             'União das freguesias de Aldoar, Foz do Douro e Nevogilde',
             'União das freguesias de Cedofeita, Santo Ildefonso, Sé, Miragaia, São Nicolau e Vitória',
             'União das freguesias de Lordelo do Ouro e Massarelos'],
    'Póvoa de Varzim': ['Balazar', 'Estela', 'Laundos', 'Rates',
                       'União das freguesias da Póvoa de Varzim, Beiriz e Argivai',
                       'União das freguesias de Aguçadoura e Navais',
                       'União das freguesias de Aver-o-Mar, Amorim e Terroso'],
    'Valongo': ['Alfena', 'Ermesinde', 'União das freguesias de Campo e Sobrado', 'Valongo'],
    'Vila do Conde': ['Árvore', 'Aveleda', 'Azurara', 'Fajozes', 'Gião', 'Guilhabreu',
                     'Junqueira', 'Labruge', 'Macieira da Maia', 'Mindelo', 'Modivas',
                     'União das freguesias de Bagunte, Ferreiró, Outeiro Maior e Parada',
                     'União das freguesias de Fornelo e Vairão',
                     'União das freguesias de Malta e Canidelo',
                     'União das freguesias de Retorta e Tougues',
                     'União das freguesias de Rio Mau e Arcos',
                     'União das freguesias de Touguinha e Touguinhó',
                     'União das freguesias de Vilar e Mosteiró', 'Vila Chã',
                     'Vila do Conde', 'Vilar de Pinheiro'],
    'Vila Nova de Gaia': ['Arcozelo', 'Avintes', 'Canelas', 'Canidelo', 'Madalena',
                         'Oliveira do Douro', 'São Félix da Marinha',
                         'União das freguesias de Grijó e Sermonde',
                         'União das freguesias de Gulpilhares e Valadares',
                         'União das freguesias de Mafamude e Vilar do Paraíso',
                         'União das freguesias de Pedroso e Seixezelo',
                         'União das freguesias de Sandim, Olival, Lever e Crestuma',
                         'União das freguesias de Santa Marinha e São Pedro da Afurada',
                         'União das freguesias de Serzedo e Perosinho', 'Vilar de Andorinho']
}

def criar_dataset_consolidado(dados, mapeamento):
    """
    Cria dataset consolidado com todas as freguesias e seus dados
    """
    dados_consolidados = []
    
    for concelho, freguesias in mapeamento.items():
        # Buscar poder de compra do concelho
        poder_concelho = dados['poder_compra'][dados['poder_compra']['Concelho'] == concelho]
        if len(poder_concelho) > 0:
            poder_valor = poder_concelho['Poder_Compra'].values[0]
        else:
            poder_valor = None
            print(f"⚠️  Poder de compra não encontrado para: {concelho}")
        
        for freguesia in freguesias:
            # Buscar idade média
            idade_freg = dados['idade'][dados['idade']['Freguesia'] == freguesia]
            if len(idade_freg) > 0:
                idade_valor = idade_freg['Idade_Media'].values[0]
            else:
                idade_valor = None
                print(f"⚠️  Idade não encontrada para: {freguesia}")
            
            # Buscar densidade
            dens_freg = dados['densidade'][dados['densidade']['Freguesia'] == freguesia]
            if len(dens_freg) > 0:
                dens_valor = dens_freg['Densidade'].values[0]
            else:
                dens_valor = None
                print(f"⚠️  Densidade não encontrada para: {freguesia}")
            
            # Só adicionar se tiver todos os dados
            if idade_valor is not None and dens_valor is not None and poder_valor is not None:
                dados_consolidados.append({
                    'Freguesia': freguesia,
                    'Concelho': concelho,
                    'Poder_Compra': poder_valor,
                    'Idade_Media': idade_valor,
                    'Densidade': dens_valor
                })
    
    df_consolidado = pd.DataFrame(dados_consolidados)
    print(f"✅ Dataset consolidado criado com {len(df_consolidado)} freguesias")
    return df_consolidado

# Teste
if __name__ == "__main__":
    from carregar_dados import carregar_e_limpar_dados
    dados = carregar_e_limpar_dados()
    if dados:
        df_freguesias = criar_dataset_consolidado(dados, mapeamento_concelho_freguesia)
        print(df_freguesias.head())