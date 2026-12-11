# ✏️ SECCIÓN 3 · AGENTE FUNCIONANDO (25 pts)  ·  archivo: p3_herramientas.py
# Aquí viven TUS herramientas. La rúbrica pide: 3 o más (1 propia, con esquema de entrada y validación),
# 2 o más servicios externos (1 por un servidor MCP EN LÍNEA) y manejo de errores de esos servicios.
# El modelo LEE el docstring de cada herramienta para decidir cuál usar: escríbelo para alguien que nunca verá el código.
"""Herramientas de dominio MRO y servicios externos (API/JSON sintética y MCP en línea).

Reutiliza `llamar_api` y `buscar_en_mcp` de `motor.py` y los datos sintéticos de `mesa.py`.
No incluye secretos ni datos personales reales.
"""

import re
from langchain_core.tools import tool
import mesa
from motor import buscar_en_mcp, llamar_api

KB_MRO_URL = (
    "https://raw.githubusercontent.com/suasmexico-tech/"
    "AeroAgentKnowledge/refs/heads/main/kb-mro-sintetica.json"
)

# ══ C) CONFIGURACIÓN DEL SERVIDOR MCP EN LÍNEA ════════════════════════════════
MCP_SERVIDORES = {
    "documentacion": {
        "transport": "streamable_http",
        "url": "https://docs.langchain.com/mcp",
    }
}
MCP_HERRAMIENTA = "search_docs_by_lang_chain"

_RE_ATA = re.compile(r"^ATA-\d{2}(?:\s+[A-Za-zÁÉÍÓÚáéíóúñÑ0-9\- /]+)?$", re.IGNORECASE)


# ══ A) HERRAMIENTA PROPIA (con validación de entradas malformadas) ════════════
@tool
def evaluar_ambiguedad_mro(sistema_ata: str, sintoma: str) -> dict:
    """Evalúa ambigüedad y completitud inicial de un síntoma MRO con validación estricta de entrada."""
    if not isinstance(sistema_ata, str) or not isinstance(sintoma, str):
        return {"error": "Entrada malformada: sistema_ata y sintoma deben ser cadenas de texto."}

    ata_limpio = sistema_ata.strip().upper()
    sintoma_limpio = " ".join(sintoma.strip().split())

    if not ata_limpio or not _RE_ATA.match(ata_limpio):
        return {
            "error": (
                "Entrada malformada en sistema_ata: debe iniciar con formato 'ATA-NN' "
                "(por ejemplo 'ATA-27' o 'ATA-38 Agua y Desechos')."
            )
        }
    if len(sintoma_limpio) < 8 or len(sintoma_limpio) > 1200:
        return {
            "error": (
                "Entrada malformada en sintoma: debe tener entre 8 y 1200 caracteres "
                "descriptivos no vacíos."
            )
        }

    pistas_concretas = [
        "vibración", "vibracion", "fuga", "ruido", "presión", "presion",
        "breaker", "bomba", "actuador", "alarma", "sensor", "temperatura", "holgura",
    ]
    tiene_pista = any(p in sintoma_limpio.lower() for p in pistas_concretas)
    es_vago = any(v in sintoma_limpio.lower() for v in ["sin especificar", "no sabe", "algo raro", "extraño"])

    if not tiene_pista or es_vago:
        nivel_ambiguedad = "ALTA"
        sugerencia = "Solicitar precisión de componente, fase operativa y síntoma verificable antes de concluir."
    else:
        nivel_ambiguedad = "BAJA_MEDIA"
        sugerencia = "Proceder a contrastar antecedentes sintéticos y criterios de revisión humana."

    return {
        "valido": True,
        "sistema_ata": ata_limpio,
        "ambiguedad_estimada": nivel_ambiguedad,
        "longitud_sintoma": len(sintoma_limpio),
        "sugerencia_triage": sugerencia,
    }


# ══ B) SERVICIO EXTERNO 1 · API / fuente JSON sintética vía llamar_api ═════════
@tool
def buscar_antecedentes_mro(consulta: str, sistema: str = "") -> dict:
    """Consulta antecedentes técnicos sintéticos en la base MRO externa vía llamar_api."""
    if not isinstance(consulta, str) or len(consulta.strip()) < 3:
        return {"error": "consulta inválida: indique al menos 3 caracteres de búsqueda."}
    if sistema is not None and not isinstance(sistema, str):
        return {"error": "sistema inválido: debe ser texto o vacío."}

    consulta_limpia = consulta.strip()[:300]
    sistema_limpio = (sistema or "").strip().upper()[:60]
    params = {"q": consulta_limpia}
    if sistema_limpio:
        params["system"] = sistema_limpio

    r = llamar_api(KB_MRO_URL, params=params, timeout=10, intentos=3)
    if not r.get("ok"):
        return {
            "error": (
                f"Base sintética externa no disponible ({r.get('error', 'sin detalle')}). "
                "No inventes antecedentes ni citas."
            )
        }

    datos = r.get("datos")
    if isinstance(datos, dict):
        resumen = str(datos)[:1500]
    elif isinstance(datos, list):
        resumen = str(datos[:5])[:1500]
    else:
        resumen = str(datos)[:1500]

    return {
        "fuente": KB_MRO_URL,
        "resumen_antecedentes": resumen,
    }


# ══ C) SERVICIO EXTERNO 2 · Servidor MCP en línea vía buscar_en_mcp ════════════
@tool
def buscar_documentacion_mcp(consulta: str) -> dict:
    """Busca documentación técnica en el servidor MCP en línea vía buscar_en_mcp."""
    if not isinstance(consulta, str) or not (3 <= len(consulta.strip()) <= 300):
        return {"error": "consulta inválida: texto de 3 a 300 caracteres"}

    r = buscar_en_mcp(MCP_SERVIDORES, MCP_HERRAMIENTA, consulta.strip())
    if not r.get("ok"):
        return {
            "error": (
                f"El servidor MCP no respondió ({r.get('error', 'sin detalle')}). "
                "No inventes enlaces ni procedimientos."
            )
        }

    return {
        "fuente": MCP_SERVIDORES["documentacion"]["url"],
        "texto": r.get("texto", "")[:1500],
    }


# ══ D) REGISTRO DE HERRAMIENTAS, NIVELES DE RIESGO, TIPOS Y SERVICIOS ════════
HERRAMIENTAS = [
    mesa.listar_tickets_abiertos,
    mesa.leer_ticket,
    mesa.consultar_cliente,
    mesa.responder_ticket,
    mesa.cerrar_ticket,
    mesa.enviar_correo,
    evaluar_ambiguedad_mro,
    buscar_antecedentes_mro,
    buscar_documentacion_mcp,
]

# Nivel de riesgo: 1 solo lee · 2 cambia algo acotado · 3 efecto externo o irreversible (pide aprobación humana)
TIER = {
    **mesa.TIER_MESA,
    "evaluar_ambiguedad_mro": 1,
    "buscar_antecedentes_mro": 1,
    "buscar_documentacion_mcp": 1,
}

# Tipo de cada herramienta: «propia», «librería», «API» o «MCP» (va en la tabla de tu reporte)
TIPO = {
    **{n: "librería" for n in mesa.TIER_MESA},
    "evaluar_ambiguedad_mro": "propia",
    "buscar_antecedentes_mro": "API",
    "buscar_documentacion_mcp": "MCP",
}

# Servicios externos que usa tu agente (la rúbrica pide 2 o más y 1 por MCP en línea)
SERVICIOS = [
    {
        "nombre": "Base sintética MRO (GitHub Raw JSON)",
        "tipo": "API",
        "url": KB_MRO_URL,
    },
    {
        "nombre": "Documentación técnica LangChain/LangGraph MCP",
        "tipo": "MCP",
        "url": MCP_SERVIDORES["documentacion"]["url"],
    },
]

# ── Entradas MALFORMADAS para probar tus validaciones (agrega las tuyas): {herramienta: [args, args, ...]}
ENTRADAS_MALAS = {
    "leer_ticket": [
        {"ticket_id": ""},
        {"ticket_id": None},
        {"ticket_id": 12345},
        {"ticket_id": "INVALIDO-999"},
        {"ticket_id": "A" * 50},
    ],
    "consultar_cliente": [
        {"cliente_id": ""},
        {"cliente_id": "X-999"},
    ],
    "evaluar_ambiguedad_mro": [
        {"sistema_ata": "", "sintoma": "vibración en alerón"},
        {"sistema_ata": "RRHH-01", "sintoma": "vibración en alerón"},
        {"sistema_ata": "ATA-27", "sintoma": "corto"},
    ],
    "buscar_antecedentes_mro": [
        {"consulta": ""},
        {"consulta": "ab"},
    ],
    "buscar_documentacion_mcp": [
        {"consulta": ""},
        {"consulta": "a"},
    ],
}
