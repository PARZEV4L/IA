import clips


def evaluar_credito(ingresos, historial, deudas):

    env = clips.Environment()

    # ==========================
    # PLANTILLAS
    # ==========================
    env.build("""
    (deftemplate solicitante
        (slot ingresos)
        (slot historial)
        (slot deudas)
    )
    """)

    env.build("""
    (deftemplate resultado
        (slot estado)
    )
    """)

    # ==========================
    # REGLAS SIN CONFLICTO
    # ==========================

    # Historial malo → rechazado
    env.build("""
    (defrule regla_historial_malo
        (solicitante (historial malo))
        =>
        (assert (resultado (estado rechazado)))
    )
    """)

    # Ingresos bajos → rechazado
    env.build("""
    (defrule regla_ingresos_bajos
        (solicitante (ingresos bajo))
        =>
        (assert (resultado (estado rechazado)))
    )
    """)

    # Buen historial + deudas → condicionado
    env.build("""
    (defrule regla_condicionado
        (solicitante (historial bueno) (deudas si)(ingresos ~bajo))
        =>
        (assert (resultado (estado condicionado)))
    )
    """)


    # Buen historial + sin deudas + ingresos no bajos → aprobado
    env.build("""
    (defrule regla_aprobado
        (solicitante (historial bueno)
                     (deudas no)
                     (ingresos ~bajo))
        =>
        (assert (resultado (estado aprobado)))
    )
    """)

    # ==========================
    # INSERTAR HECHO
    # ==========================
    env.assert_string(f"""
    (solicitante
        (ingresos {ingresos})
        (historial {historial})
        (deudas {deudas})
    )
    """)

    env.run()

    # ==========================
    # OBTENER RESULTADO
    # ==========================
    for fact in env.facts():
        if fact.template.name == "resultado":
            valor = fact["estado"]

            if valor == "aprobado":
                return "CRÉDITO APROBADO"
            elif valor == "condicionado":
                return "APROBADO CON CONDICIONES"
            elif valor == "rechazado":
                return "CRÉDITO RECHAZADO"

    return "ERROR EN REGLAS"