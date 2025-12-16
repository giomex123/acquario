# grafici.py
import matplotlib.pyplot as puzzo

def mostra_grafico_avanzato(acquario):
    giorni = range(len(acquario.storia_pesci))
    fig, (ax1, ax2, ax3) = puzzo.subplots(3, 1, figsize=(10, 12), sharex=True)
    
#grafico 1
    ax1.plot(giorni, acquario.storia_pesci, label="Prede")
    ax1.plot(giorni, acquario.storia_predatori, label="Predatori", color='red')
    ax1.plot(giorni, acquario.storia_gamberetti, label="Gamberetti", color='orange')
    ax1.plot(giorni, acquario.storia_carcasse, label="Carcasse", color='black', linestyle='--')
    ax1.plot(giorni,  acquario.storia_piante, label="Piante", color='green')
    ax1.set_ylabel("Popolazione"); ax1.legend(); ax1.grid(True)

#grafico 2
    ax2.plot(giorni, acquario.storia_ossigeno, label="Ossigeno", color='blue')
    ax2.plot(giorni, acquario.storia_temperatura, label="Temp (°C)", color='red')
    ax2.set_ylabel("Valori")
    ax2_bis = ax2.twinx()
    ax2_bis.plot(giorni, acquario.storia_ph, label="pH", color='green', linestyle='-.')
    ax2_bis.set_ylabel("pH")
    lines, labels = ax2.get_legend_handles_labels()
    lines2, labels2 = ax2_bis.get_legend_handles_labels()
    ax2.legend(lines + lines2, labels + labels2, loc='upper left'); ax2.grid(True)

#grafico 3
    ax3.plot(giorni, acquario.storia_ratio, label="Rapporto Prede/Predatori", color='purple')
    ax3.axhline(y=1, color='r', linestyle=':', label="Equilibrio 1:1")
    ax3.set_ylabel("Ratio"); ax3.legend(); ax3.grid(True)
    
    puzzo.tight_layout(); puzzo.show()