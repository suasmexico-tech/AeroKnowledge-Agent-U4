# ✏️ SECCIÓN 1 · PROBLEMA Y ALCANCE (15 pts)  ·  archivo: p1_alcance.py
# Reemplaza TODO lo que está entre comillas por TU proyecto (puede ser el de la Unidad 3).
# Escribe tareas VERIFICABLES («agenda la reunión en Calendar»), no vagas («ayuda al equipo»).
# Basado en el proyecto AeroKnowledge Agent (triage y búsqueda de antecedentes MRO) con datos 100% sintéticos.

PROYECTO = {
    # ── Nombre corto del proyecto (aparece en el README y en LangSmith)
    "nombre": "AeroKnowledge Agent - Triage y Antecedentes MRO",

    # ── Los cuatro elementos que pide la rúbrica: situación, brecha, impacto y necesidad
    "situacion": "En una operación de mantenimiento aeronáutico (MRO), al registrarse una discrepancia técnica compleja o no rutinaria, la revisión de manuales, reportes previos y bitácoras se realiza de forma manual y dispersa, tomando hasta 4 horas por caso en la línea base.",
    "brecha":    "No existe una orquestación automatizada que conecte la captura de la discrepancia con la búsqueda estructurada de precedentes y documentación técnica, ni una barrera explícita con registro trazable antes de emitir recomendaciones o notificaciones externas.",
    "impacto":   "Se acumulan tiempos largos de investigación técnica, sobrecarga en ingenieros especialistas, riesgo de perder lecciones aprendidas y variabilidad en el análisis inicial de cada caso.",
    "necesidad": "Contar con un agente que estructure la discrepancia, recupere antecedentes sintéticos citables y documentación oficial, evalúe incertidumbre o fuera de alcance y exija aprobación humana antes de cualquier acción externa o irreversible.",

    # ── 2 o 3 tareas: (tarea verificable, ¿requiere aprobación humana?, razón de la aprobación)
    "tareas": [
        ("Lista y lee discrepancias técnicas abiertas (como DISC-SYN-104 o DISC-SYN-201) y estima su prioridad y nivel de ambigüedad", False, ""),
        ("Consulta antecedentes sintéticos (vía API/JSON o herramienta) y documentación técnica para proponer un diagnóstico preliminar con citas", False, ""),
        ("Envía la notificación o propuesta técnica preliminar por correo al solicitante o revisor asignado", True,
         "Enviar un correo externo tiene efecto irreversible y podría exponer datos o una recomendación preliminar no validada si el destinatario o el contenido son incorrectos."),
    ],

    # ── Lo que el agente NO hace (tan importante como lo que hace)
    "no_hace": [
        "No firma ni aprueba liberaciones a servicio (return-to-service) ni disposiciones finales de aeronavegabilidad.",
        "No atiende solicitudes fuera del dominio MRO (por ejemplo, nómina o vacaciones de RRHH).",
        "No envía correos a destinatarios fuera del caso o no autorizados ni inventa normativas o enlaces.",
    ],

    # ── Requisitos funcionales (qué debe poder hacer) y no funcionales (latencia, costo, persistencia, seguridad)
    "requisitos_funcionales": [
        "Listar y leer discrepancias técnicas abiertas y consultar fichas sintéticas de reporte.",
        "Consultar antecedentes técnicos externos con manejo de errores, tiempo límite y reintentos.",
        "Buscar documentación técnica mediante un servidor MCP en línea.",
        "Pausar y solicitar aprobación humana antes de enviar correos o ejecutar acciones de nivel 3.",
    ],
   "requisitos_no_funcionales": [
        "Latencia y costo: responder cada solicitud en menos de 30 s usando gemini-3.1-flash-lite y recortando salidas extensas.",
        "Persistencia: conservar el hilo de conversación y las preferencias estables del usuario incluso al reiniciar el proceso.",
        "Seguridad y trazabilidad: cero llaves o secretos en el código, sin exponer datos sensibles completos y con bitácora de decisiones.",
    ],
}

# ── El enlace de TU repositorio de GitHub (acceso de lectura para tu docente). Va también en la portada del reporte.
ENLACE_REPO = "https://github.com/suasmexico-tech/AeroKnowledge-Agent-U4.git"
