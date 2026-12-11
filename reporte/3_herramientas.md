| Herramienta | Tipo | Nivel | Argumentos | Para qué sirve |
|---|---|---|---|---|
| listar_tickets_abiertos | librería | 1 | — | Lista las discrepancias técnicas abiertas (id, asunto, sistema y repor |
| leer_ticket | librería | 1 | ticket_id | Lee el detalle completo de UNA discrepancia por su id (por ejemplo DIS |
| consultar_cliente | librería | 1 | cliente_id | Consulta la ficha sintética del reportante por su id (por ejemplo R-01 |
| responder_ticket | librería | 2 | ticket_id, mensaje | Agrega una nota o respuesta preliminar a la discrepancia sin cerrarla. |
| cerrar_ticket | librería | 2 | ticket_id | Marca una discrepancia como cerrada tras su resolución. |
| enviar_correo | librería | 3 | destinatario, asunto, cuerpo | Registra en SALIDA un correo simulado (no envía correos reales). |
| evaluar_ambiguedad_mro | propia | 1 | sistema_ata, sintoma | Evalúa ambigüedad y completitud inicial de un síntoma MRO con validaci |
| buscar_antecedentes_mro | API | 1 | consulta, sistema | Consulta antecedentes técnicos sintéticos en la base MRO externa vía l |
| buscar_documentacion_mcp | MCP | 1 | consulta | Busca documentación técnica en el servidor MCP en línea vía buscar_en_ |