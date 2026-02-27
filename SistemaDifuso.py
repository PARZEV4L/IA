import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
#import matplotlib.pyplot as plt

def evaluar_incendio(temp, seq):

    temperatura = ctrl.Antecedent(np.arange(0, 45, 1), 'temperatura')
    sequedad = ctrl.Antecedent(np.arange(0, 10, 1), 'sequedad')
    riesgo = ctrl.Consequent(np.arange(0, 60, 1), 'riesgo')

    temperatura['baja'] = fuzz.trimf(temperatura.universe, [0, 0, 20])
    temperatura['media'] = fuzz.trimf(temperatura.universe, [15, 25, 35])
    temperatura['alta'] = fuzz.trimf(temperatura.universe, [30, 45, 45])

    sequedad['baja'] = fuzz.trimf(sequedad.universe, [0, 0, 4])
    sequedad['media'] = fuzz.trimf(sequedad.universe, [3, 5, 7])
    sequedad['alta'] = fuzz.trimf(sequedad.universe, [6, 10, 10])

    riesgo['bajo'] = fuzz.trimf(riesgo.universe, [0, 0, 5])
    riesgo['moderado'] = fuzz.trimf(riesgo.universe, [5, 8, 12])
    riesgo['alto'] = fuzz.trimf(riesgo.universe, [12, 16, 21])
    riesgo['muy_alto'] = fuzz.trimf(riesgo.universe, [21, 30, 38])
    riesgo['extremo'] = fuzz.trimf(riesgo.universe, [38, 50, 60])

    reglas = [
        ctrl.Rule(temperatura['baja'] & sequedad['baja'], riesgo['bajo']),
        ctrl.Rule(temperatura['media'] & sequedad['media'], riesgo['moderado']),
        ctrl.Rule(temperatura['alta'] & sequedad['media'], riesgo['alto']),
        ctrl.Rule(temperatura['media'] & sequedad['alta'], riesgo['muy_alto']),
        ctrl.Rule(temperatura['alta'] & sequedad['alta'], riesgo['extremo']),
        ctrl.Rule(temperatura['baja'] & sequedad['media'], riesgo['bajo']),
        ctrl.Rule(temperatura['baja'] & sequedad['alta'], riesgo['moderado']),
        ctrl.Rule(temperatura['media'] & sequedad['baja'], riesgo['bajo']),
        ctrl.Rule(temperatura['alta'] & sequedad['baja'], riesgo['moderado']),
    ]

    sistema = ctrl.ControlSystem(reglas)
    simulador = ctrl.ControlSystemSimulation(sistema)

    simulador.input['temperatura'] = temp
    simulador.input['sequedad'] = seq

    simulador.compute()
    valor = simulador.output['riesgo']
   # temperatura.view()          # Muestra los conjuntos de Temperatura
    #sequedad.view()             # Muestra los conjuntos de Sequedad
    #riesgo.view(simulacion=simulador) # Muestra el resultado sombreado
    
    #plt.show()
    if valor <= 5:
        nivel = "Bajo"
    elif valor <= 12:
        nivel = "Moderado"
    elif valor <= 21:
        nivel = "Alto"
    elif valor <= 38:
        nivel = "Muy Alto"
    else:
        nivel = "Extremo"

    return float(round(valor, 2)), nivel