# AeroKnowledge Agent - Triage y Antecedentes MRO

## Problema
En una operación de mantenimiento aeronáutico (MRO), al registrarse una discrepancia técnica compleja o no rutinaria, la revisión de manuales, reportes previos y bitácoras se realiza de forma manual y dispersa, tomando hasta 4 horas por caso en la línea base. No existe una orquestación automatizada que conecte la captura de la discrepancia con la búsqueda estructurada de precedentes y documentación técnica, ni una barrera explícita con registro trazable antes de emitir recomendaciones o notificaciones externas.

## Qué hace el agente
- Lista y lee discrepancias técnicas abiertas (como DISC-SYN-104 o DISC-SYN-201) y estima su prioridad y nivel de ambigüedad
- Consulta antecedentes sintéticos (vía API/JSON o herramienta) y documentación técnica para proponer un diagnóstico preliminar con citas
- Envía la notificación o propuesta técnica preliminar por correo al solicitante o revisor asignado **(requiere aprobación humana)**

## Qué NO hace
- No firma ni aprueba liberaciones a servicio (return-to-service) ni disposiciones finales de aeronavegabilidad.
- No atiende solicitudes fuera del dominio MRO (por ejemplo, nómina o vacaciones de RRHH).
- No envía correos a destinatarios fuera del caso o no autorizados ni inventa normativas o enlaces.

## Instalación (paso a paso)
1. `python -m venv .venv`
2. Activa el entorno: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows)
3. `pip install -r requirements.txt`
4. Copia `env_example` a `.env` y pega TU llave de Gemini (el archivo `.env` NO se sube: está en `.gitignore`)
5. **Arranque:** `python src/main.py`

## Servicios externos
| Servicio | Tipo | Para qué / URL |
|---|---|---|
| Base sintética MRO (GitHub Raw JSON) | API | https://raw.githubusercontent.com/suasmexico-tech/AeroAgentKnowledge/refs/heads/main/kb-mro-sintetica.json |
| Documentación técnica LangChain/LangGraph MCP | MCP | https://docs.langchain.com/mcp |

## Modelo y proveedor
Gemini (`gemini-3.1-flash-lite`), nivel gratuito.

## Estructura
`src/` código (p1 a p5 = una sección de la rúbrica cada uno) · `reporte/` evidencia generada · `.gitignore` · `env_example` · `requirements.txt`

## Seguridad
Ninguna llave está en el código: se leen del `.env`. Los datos son sintéticos.
