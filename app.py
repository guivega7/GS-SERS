import random
import pandas as pd

# --- 1. SIMULAÇÃO DE DADOS (Opção C) ---
def gerar_dados_simulados():
    dados = []
    # Simula 24 horas de um escritório
    for hora in range(24):
        # Pessoas no escritório (mais gente entre 9h e 18h)
        pessoas = random.randint(5, 50) if 9 <= hora <= 18 else random.randint(0, 5)
        
        # Consumo base (servidores) + consumo por pessoa
        consumo_kwh = 10 + (pessoas * 0.5)
        
        # Se tiver pouca gente (menos de 5) e der "azar" (30% de chance),
        # fingimos que alguém esqueceu o ar condicionado ligado (+5 kWh)
        if pessoas < 5 and random.random() < 0.30:
            consumo_kwh += 5 
        
        # Geração Solar (simulação: sol apenas entre 6h e 18h)
        geracao_solar_kwh = random.uniform(10, 20) if 6 <= hora <= 17 else 0
        
        dados.append({
            "Hora": f"{hora}:00",
            "Pessoas_Presentes": pessoas,
            "Consumo_kWh": round(consumo_kwh, 2),
            "Geracao_Solar_kWh": round(geracao_solar_kwh, 2)
        })
    
    return pd.DataFrame(dados)

# --- 2. ANÁLISE DE DADOS (Opção A) ---
def analisar_eficiencia(df):
    print("=== RELATÓRIO ECOWORK ANALYTICS ===\n")
    
    # Calcula balanço energético
    df['Saldo_Energetico'] = df['Geracao_Solar_kWh'] - df['Consumo_kWh']
    
    # Identifica desperdício: Pouca gente, mas consumo alto (> 12 kWh)
    # Agora isso vai funcionar porque criamos o cenário de desperdício acima
    desperdicio = df[(df['Pessoas_Presentes'] < 5) & (df['Consumo_kWh'] > 12)]
    
    print(f"Total Consumido no dia: {df['Consumo_kWh'].sum():.2f} kWh")
    print(f"Total Gerado (Solar): {df['Geracao_Solar_kWh'].sum():.2f} kWh")
    
    # Contagem segura de horas com saldo positivo
    horas_autossuficientes = df[df['Saldo_Energetico'] > 0].shape[0]
    print(f"Autossuficiência atingida: {horas_autossuficientes} horas do dia.\n")
    
    if not desperdicio.empty:
        print("ALERTA DE DESPERDÍCIO DETECTADO NOS HORÁRIOS:")
        print(desperdicio[['Hora', 'Pessoas_Presentes', 'Consumo_kWh']].to_string(index=False))
        print("\nSugestão: Ativar desligamento automático nestes horários.")
    else:
        print("Eficiência energética dentro do esperado (Nenhum desperdício detectado hoje).")
        
    # Salva os dados
    df.to_csv("dados_energia_escritorio.csv", index=False)
    print("\nArquivo 'dados_energia_escritorio.csv' gerado com sucesso.")

# Execução
if __name__ == "__main__":
    df_dados = gerar_dados_simulados()
    analisar_eficiencia(df_dados)