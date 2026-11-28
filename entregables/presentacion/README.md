# Presentación final · HU-40

Entrega de la presentación de **Smart Inventory** para Diseño de Sistemas (USFQ).
Recorre el flujo vertical —recepción → stock → alerta → reposición → cierre— y reparte la exposición entre los 7 integrantes.

| Archivo | Qué es |
|---|---|
| `Presentacion-Smart-Inventory.pptx` | Diapositivas listas para exponer (12), con notas del orador |
| `Presentacion-Smart-Inventory.pdf` | Respaldo en PDF para el aula |
| `Presentacion-Smart-Inventory.md` | Fuente editable en Markdown (Marp) |
| `guion.md` | Guion, reparto, cronometraje, banco de preguntas y checklist |
| `generar_pptx.py` | Regenera el `.pptx` desde el guion (`python generar_pptx.py`) |
| `preview/` | Exportación PNG de cada diapositiva (control visual) |

## Reparto

| Bloque | Expone | Tiempo |
|---|---|---|
| Portada y equipo | P3 | 0:40 |
| Problema, visión y MVP | P2 | 1:00 |
| Arquitectura C4 N2 | P1 | 1:10 |
| Recorrido vertical (mapa) | P4 | 0:40 |
| Paso 1 · Recepción y stock | P4 | 0:55 |
| Paso 2 · La alerta | P5 | 0:55 |
| Paso 3 · La reposición | P5 | 1:00 |
| Paso 4 · El cierre | P6 | 0:55 |
| Dashboard | P2 | 1:00 |
| Patrones y SOLID | P7 | 1:00 |
| Gestión: 4 sprints | P3 | 0:40 |
| Contribuciones y cierre | P3 + los 7 + P1 | 1:05 |
| **Total** | | **11:00** |

## Estado

- **CA1** (recorrido vertical): cubierto por las diapositivas 4 a 8, basadas en `docs/arquitectura/flujos/recorrido-integral.md` (HU-38).
- **CA2** (los 7 exponen): cubierto por el reparto de `guion.md` §1 y la diapositiva 12.
- **CA3** (ensayo cronometrado con acta): el acta está abierta en `docs/gestion/actas/2026-11-28-ensayo-presentacion.md` y **debe completarse después del ensayo real** con fecha, duración medida y asistencia.

> Regenerar el `.pptx`: `python generar_pptx.py` (requiere `python-pptx`). El PDF y los PNG se exportan desde PowerPoint; si cambia el contenido, vuelva a exportarlos.
