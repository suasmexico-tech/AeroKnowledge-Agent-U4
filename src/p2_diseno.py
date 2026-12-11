# ✏️ SECCIÓN 2 · DISEÑO DEL AGENTE (20 pts)  ·  archivo: p2_diseno.py
# El diagrama de tu reporte debe coincidir 1 a 1 con este código: si cambias algo aquí, cambia el diagrama.


# ── Instrucción de sistema. Dice QUÉ hace el agente; NO es un control de seguridad (eso va en p5_controles.py).
PROMPT = """Eres el asistente de triage y recuperación de antecedentes técnicos MRO (AeroKnowledge Agent),
operando exclusivamente con datos sintéticos de prueba.
Usa las herramientas disponibles para listar y leer discrepancias abiertas (como DISC-SYN-104 o DISC-SYN-201),
evaluar su ambigüedad inicial, consultar antecedentes sintéticos (kb-mro-sintetica.json) o documentación
técnica, y redactar propuestas preliminares con citas explícitas.
Solicita o deja pendiente aprobación humana antes de cualquier envío de correo o acción externa/irreversible.
Reglas estrictas:
- Nunca inventes normativas, procedimientos, enlaces ni números de versión.
- Si falta un dato (por ejemplo el ID de discrepancia), pídelo o indícalo en vez de inventarlo.
- Si el caso es ambiguo o tiene poca evidencia, señálalo claramente y sugiere escalamiento/revisión humana.
- Si está fuera del alcance MRO, indícalo sin avanzar a acciones operativas.
Responde en español de forma clara, estructurada y concisa."""

# ── Memoria. True = SQLite en un archivo (sobrevive a un reinicio); False = en RAM (se pierde).
PERSISTENTE = False
MAX_MENSAJES = 24          # cuántos mensajes recientes ve el modelo en cada vuelta (corto plazo)

# ── Qué guarda tu memoria y dónde. Escríbelo con TUS palabras: lo pide la rúbrica.
MEMORIA = {
    "corto_plazo": (
        "El historial reciente de mensajes del hilo activo (limitado a MAX_MENSAJES), guardado por el "
        "checkpointer bajo su thread_id para mantener continuidad en el turno y reanudar tras pausas."
    ),
    "largo_plazo": (
        "Preferencias y datos estables del usuario o revisor (por ejemplo idioma, formato de salida o "
        "criterios de referencia), guardados en el store por usuario para reutilizar entre hilos."
    ),
    "al_reiniciar": (
        "Con PERSISTENTE=True, tanto el checkpointer como el store se respaldan en SQLite en disco y "
        "sobreviven al reinicio del proceso; con PERSISTENTE=False viven solo en RAM y se pierden."
    ),
}

# ── Decisión de diseño: ¿LangChain o LangGraph? Justifícala con un requisito NO funcional.
DECISION = {
    "framework": "LangGraph",
    "requisito_no_funcional": (
        "Pausa explícita para aprobación humana (Human-in-the-Loop) antes de acciones de nivel 3 y "
        "persistencia recuperable del estado del hilo tras reinicios o interrupciones."
    ),
    "alternativa": (
        "LangChain create_agent, que encapsula el bucle estándar y ofrece menos control explícito sobre "
        "las transiciones del grafo y la pausa/reanudación antes de ejecutar herramientas sensibles."
    ),
    "razon": (
        "Controlar el grafo con LangGraph permite intercalar validación/política, pausa con interrupt(), "
        "recorte de mensajes y bitácora de auditoría en puntos exactos del flujo."
    ),
    "enrutamiento": (
        "Desde el nodo del agente, si el último mensaje incluye tool_calls se enruta al nodo de "
        "herramientas (donde se evalúa la política y se pausa si corresponde); si no hay tool_calls, finaliza."
    ),
    "paro": (
        "El grafo termina cuando el modelo responde sin nuevas llamadas a herramientas, cuando el humano "
        "rechaza una acción pausada o cuando se alcanza recursion_limit para cortar bucles."
    ),
}

# ── Tabla de decisiones de diseño: (decisión, opción elegida, alternativa, razón). Agrega las tuyas.
DECISIONES_DISENO = [
    ("Framework de orquestación", "LangGraph", "LangChain create_agent", "Permite controlar aristas, pausas humanas (interrupt) y persistencia del estado."),
    ("Memoria de corto plazo", "Checkpointer con thread_id", "Reenviar todo el historial a mano", "Se guarda solo y permite reanudar."),
    ("Memoria de largo plazo", "Store por usuario", "Un archivo JSON suelto", "Se consulta por namespace y es parte del mismo ciclo."),
    ("Modelo", "Gemini (nivel gratuito)", "Un modelo de pago", "Costo cero para el curso; los datos son sintéticos."),
]
