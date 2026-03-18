#%%
import fastf1
from fastf1 import plotting
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection

#%%
plotting.setup_mpl()
fastf1.Cache.enable_cache('cache')

piloto = 'LEC'
anos = [2024, 2025]
# Adicione aqui os nomes das pistas conforme a API (Ex: 'Monaco', 'Interlagos', 'Suzuka')
pistas = ['Silverstone', 'Barcelona', 'Monaco', 'Monza']

#%%

def plot_track_map(pista, ano, piloto):
    session = fastf1.get_session(ano, pista, 'Q')
    session.load(telemetry=True)
    lap = session.laps.pick_driver(piloto).pick_fastest()
    tel = lap.get_telemetry()

    x = tel['X'].values
    y = tel['Y'].values
    points = np.array([x, y]).T.reshape(-1, 1, 2)
    segments = np.concatenate([points[:-1], points[1:]], axis=1)

    # 
    fig, ax = plt.subplots(1, 2, figsize=(18, 8))
    
    # Mapa de Acelerador
    lc_throttle = LineCollection(segments, cmap='RdYlGn', norm=plt.Normalize(0, 100))
    lc_throttle.set_array(tel['Throttle'])
    lc_throttle.set_linewidth(5)
    line_t = ax[0].add_collection(lc_throttle)
    ax[0].set_title(f'Uso do Acelerador - {pista}')
    plt.colorbar(line_t, ax=ax[0], label='Acelerador %')

    # Mapa de Frenagem
    lc_brake = LineCollection(segments, cmap='Reds', norm=plt.Normalize(0, 1))
    lc_brake.set_array(tel['Brake'])
    lc_brake.set_linewidth(5)
    line_b = ax[1].add_collection(lc_brake)
    ax[1].set_title(f'Pontos de Frenagem - {pista}')
    plt.colorbar(line_b, ax=ax[1], label='Freio (On/Off)')

    for a in ax:
        a.axis('equal') # Agora o axis equal funciona perfeitamente
        a.set_xticks([])
        a.set_yticks([])
        a.set_facecolor('black')

    plt.suptitle(f"Análise de Pista: {piloto} - {pista} ({ano})", fontsize=16)
    plt.show()

# Exemplo:
plot_track_map('Silverstone', 2025, 'LEC')
plot_track_map('Barcelona', 2025, 'LEC')
plot_track_map('Monaco', 2025, 'LEC')
