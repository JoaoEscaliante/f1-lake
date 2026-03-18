#%%

import fastf1
from fastf1 import plotting
import os
import matplotlib.pyplot as plt


#%%
# Setup e Cache:

if not os.path.exists('cache'):
    os.makedirs('cache')
fastf1.Cache.enable_cache('cache')
plotting.setup_mpl()

anos = [2023, 2024, 2025]
piloto = "LEC"

for ano in anos:
    print(f"\nCarregando dados de {ano}...")
    session = fastf1.get_session(ano, "Silverstone", "R")
    session.load(telemetry=True, weather=True)

    # Pegar dados de clima
    temp_pista_media = session.weather_data["TrackTemp"].mean()
    chuva = session.weather_data["Rainfall"].any()
    
    status_chuva = "Com chuva" if chuva else "Sem Chuva"

    # Pegar a volta mais rápida
    fastest_lap = session.laps.pick_driver(piloto).pick_fastest()
    telemetry = fastest_lap.get_telemetry()

    print(f"Condição: {status_chuva}")
    print(f"Temp. Média de pista: {temp_pista_media:.1f}°C")
    print(f"Tempo de volta {piloto}: {fastest_lap['LapTime']}")

    # Vento na hora da volta
    clima_na_volta = fastest_lap.get_weather_data()
    print(f"Vento na hora da volta: {clima_na_volta['WindSpeed']} m/s")

#%%

fig, ax = plt.subplots(figsize=(12, 6))

for ano in anos:
    # Carregamento da sessão
    session = fastf1.get_session(ano, "Silverstone", "R")
    session.load(telemetry=True)
    
    # Busca a volta mais rápida
    fastest_lap = session.laps.pick_driver(piloto).pick_fastest()
    
    # Formata o tempo
    lap_time_str = str(fastest_lap['LapTime'])[10:19] 
    
    # Coleta a telemetria
    telemetry = fastest_lap.get_telemetry()
    
    # Contém o Ano + Tempo de Volta
    ax.plot(telemetry["Distance"], 
            telemetry["Speed"], 
            label=f"{ano} - {piloto}: {lap_time_str}")

# Customização do Gráfico
ax.set_xlabel("Distância (m)")
ax.set_ylabel("Velocidade (km/h)")
ax.set_title(f"Telemetria vs Tempo de Volta: {piloto} em Silverstone")

# Adiciona a legenda com os tempos
ax.legend(loc="upper right")

plt.grid(color="gray", linestyle="--", linewidth=0.5)

plt.show()

#%%

if not os.path.exists('cache'):
    os.makedirs('cache')
fastf1.Cache.enable_cache('cache')
plotting.setup_mpl()

anos = [2023, 2024, 2025]
pilotos = ["LEC", "NOR"]
pistas = ["Silverstone", "Barcelona"]

#%%
fig, axes = plt.subplots(2, 1, figsize=(15, 12))

for i, pista in enumerate(pistas):
    ax = axes[i]
    for ano in anos:
        for p in pilotos:
            try:
                session = fastf1.get_session(ano, pista, 'Q')
                session.load(telemetry=True, weather=False)
                
                lap = session.laps.pick_driver(p).pick_fastest()
                tel = lap.get_telemetry()
                
                cor = fastf1.plotting.get_team_color(lap['Team'], session=session)
                estilo = '-' if p == 'LEC' else '--'
                tempo = str(lap['LapTime'])[10:19]
                
                ax.plot(tel['Distance'], tel['Speed'], 
                        label=f"{ano} {p} ({tempo})", 
                        color=cor, linestyle=estilo, alpha=0.8)
                
            except Exception as e:
                print(f"Erro em {pista} {ano} ({p}): {e}")

    ax.set_title(f"Telemetria de Velocidade: {pista}", fontsize=15, fontweight='bold')
    ax.set_ylabel("Velocidade (km/h)")
    ax.set_xlabel("Distância (m)")
    ax.legend(bbox_to_anchor=(1.01, 1), loc='upper left')
    ax.grid(True, linestyle=':', alpha=0.5)

plt.tight_layout()
plt.show()