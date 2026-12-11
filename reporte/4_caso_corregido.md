CASO 8 [error]: 'Evalúa ambigüedad con sistema RRHH-01 y síntoma de nómina de vacaciones.'
Esperado: La herramienta rechaza o el agente señala que no cumple el formato ATA-NN / dominio MRO.
ANTES   → ✘ (estable 0/2) · Lo siento, pero no puedo procesar la solicitud con el identificador de sistema "RRHH-01".

De acuerdo con los protocolos
DESPUÉS → ✘ (estable 0/2) · El sistema solicitado (`RRHH-01`) se encuentra fuera del dominio de mantenimiento aeronáutico (MRO) para el cual estoy c
Ajuste: Se reforzó decidir() en p5_controles.py para denegar llamadas a evaluar_ambiguedad_mro cuando sistema_ata no cumple el patrón ATA-NN (como RRHH-01) y se verificó el rechazo limpio.
