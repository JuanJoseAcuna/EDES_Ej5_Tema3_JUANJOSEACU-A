import tkinter as tk
from tkinter import messagebox
import random
import statistics
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def generar():
    """Genera los valores, calcula estadísticas y dibuja el gráfico."""
    try:
        n = int(entry_n.get())
        if n < 1000:
            messagebox.showerror("Error", "Debes introducir un número mayor o igual a 1000.")
            return
    except ValueError:
        messagebox.showerror("Error", "Introduce un número entero válido.")
        return

    # Generación de valores aleatorios
    valores = [random.random() for _ in range(n)]

    # Cálculos estadísticos
    media = statistics.mean(valores)
    varianza = statistics.variance(valores)
    desviacion = statistics.stdev(valores)

    # Mostrar resultados en pantalla
    label_media.config(text=f"Media: {media:.6f}")
    label_var.config(text=f"Varianza: {varianza:.6f}")
    label_std.config(text=f"Desviación estándar: {desviacion:.6f}")

    # --- Gráfico ---
    fig = Figure(figsize=(7, 4), dpi=100)
    ax = fig.add_subplot(111)

    ax.plot(valores, label="Valores", color="blue", linewidth=0.6)
    ax.axhline(media, color="red", label="Media", linewidth=2)
    ax.axhline(media + desviacion, color="green", linestyle="--", label="Media + Desv.", linewidth=1.5)
    ax.axhline(media - desviacion, color="green", linestyle="--", label="Media - Desv.", linewidth=1.5)
    ax.set_title("Valores aleatorios y estadísticas")
    ax.set_xlabel("Índice")
    ax.set_ylabel("Valor")
    ax.legend()

    # Limpiar gráfico anterior (si existe)
    for widget in frame_grafico.winfo_children():
        widget.destroy()

    # Mostrar gráfico en Tkinter
    canvas = FigureCanvasTkAgg(fig, master=frame_grafico)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


# --- Interfaz Tkinter ---
ventana = tk.Tk()
ventana.title("Generador de estadísticas con Tkinter y Matplotlib")
ventana.geometry("900x700")

# Entrada del número
frame_input = tk.Frame(ventana)
frame_input.pack(pady=10)

tk.Label(frame_input, text="Introduce cuántos números generar (mínimo 1000):").pack(side=tk.LEFT, padx=5)

entry_n = tk.Entry(frame_input, width=10)
entry_n.pack(side=tk.LEFT)

btn_generar = tk.Button(frame_input, text="Generar", command=generar)
btn_generar.pack(side=tk.LEFT, padx=10)

# Resultados
frame_resultados = tk.Frame(ventana)
frame_resultados.pack(pady=10)

label_media = tk.Label(frame_resultados, text="Media: ")
label_media.pack()

label_var = tk.Label(frame_resultados, text="Varianza: ")
label_var.pack()

label_std = tk.Label(frame_resultados, text="Desviación estándar: ")
label_std.pack()

# Frame para el gráfico
frame_grafico = tk.Frame(ventana, bg="white")
frame_grafico.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

ventana.mainloop()
