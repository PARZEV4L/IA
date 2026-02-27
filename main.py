import tkinter as tk
from tkinter import messagebox
from SistemaExperto import evaluar_credito
from SistemaDifuso import evaluar_incendio


# ===============================
# VALIDACIÓN NUMÉRICA SEGURA
# ===============================
def obtener_numero(entry, minimo, maximo, nombre):
    valor = entry.get().strip()

    if valor == "":
        messagebox.showerror("Error", f"{nombre} no puede estar vacío.")
        return None

    try:
        numero = float(valor)
    except ValueError:
        messagebox.showerror("Error", f"{nombre} debe ser numérico.")
        return None

    if numero < minimo or numero > maximo:
        messagebox.showerror(
            "Error",
            f"{nombre} debe estar entre {minimo} y {maximo}."
        )
        return None

    return numero


# ===============================
# SISTEMA EXPERTO
# ===============================
def ejecutar_experto():
    ingresos = combo_ingresos.get()
    historial = combo_historial.get()
    deudas = combo_deudas.get()

    if ingresos == "" or historial == "" or deudas == "":
        messagebox.showerror("Error", "Complete todos los campos del crédito.")
        return

    resultado = evaluar_credito(ingresos, historial, deudas)
    label_resultado_experto.config(text=f"Resultado: {resultado}")


# ===============================
# SISTEMA DIFUSO
# ===============================
def ejecutar_difuso():
    temperatura = obtener_numero(entry_temp, 0, 50, "Temperatura")
    sequedad = obtener_numero(entry_sequedad, 0, 10, "Nivel de Sequedad")

    if temperatura is None or sequedad is None:
        return

    resultado = evaluar_incendio(temperatura, sequedad)
    label_resultado_difuso.config(text=f"Riesgo de incendio: {resultado}")
   



# ===============================
# INTERFAZ
# ===============================
ventana = tk.Tk()
ventana.title("Sistema Inteligente - Crédito y Riesgo de Incendio")
ventana.geometry("500x550")
ventana.config(bg="#f0f0f0")

# -------------------------------
# SISTEMA EXPERTO
# -------------------------------
tk.Label(ventana, text="SISTEMA EXPERTO - APROBACIÓN DE CRÉDITO",
         font=("Arial", 12, "bold"), bg="#f0f0f0").pack(pady=10)

tk.Label(ventana, text="Nivel de Ingresos:", bg="#f0f0f0").pack()
combo_ingresos = tk.StringVar()
tk.OptionMenu(ventana, combo_ingresos, "alto", "medio", "bajo").pack()

tk.Label(ventana, text="Historial Crediticio:", bg="#f0f0f0").pack()
combo_historial = tk.StringVar()
tk.OptionMenu(ventana, combo_historial, "bueno", "malo").pack()

tk.Label(ventana, text="¿Tiene deudas?:", bg="#f0f0f0").pack()
combo_deudas = tk.StringVar()
tk.OptionMenu(ventana, combo_deudas, "si", "no").pack()

tk.Button(ventana, text="Evaluar Crédito",
          command=ejecutar_experto,
          bg="#4CAF50", fg="white").pack(pady=10)

label_resultado_experto = tk.Label(ventana, text="", bg="#f0f0f0",
                                   font=("Arial", 10, "bold"))
label_resultado_experto.pack()

# -------------------------------
# SEPARADOR
# -------------------------------
tk.Label(ventana, text="----------------------------------------",
         bg="#f0f0f0").pack(pady=10)

# -------------------------------
# SISTEMA DIFUSO
# -------------------------------
tk.Label(ventana, text="SISTEMA DIFUSO - RIESGO DE INCENDIO",
         font=("Arial", 12, "bold"), bg="#f0f0f0").pack(pady=10)

tk.Label(ventana, text="Temperatura (0 - 50 °C):", bg="#f0f0f0").pack()
entry_temp = tk.Entry(ventana)
entry_temp.pack()

tk.Label(ventana, text="Nivel de Sequedad (0 - 10):", bg="#f0f0f0").pack()
entry_sequedad = tk.Entry(ventana)
entry_sequedad.pack()

tk.Button(ventana, text="Evaluar Riesgo",
          command=ejecutar_difuso,
          bg="#FF5722", fg="white").pack(pady=10)

label_resultado_difuso = tk.Label(ventana, text="", bg="#f0f0f0",
                                  font=("Arial", 10, "bold"))
label_resultado_difuso.pack()

ventana.mainloop()