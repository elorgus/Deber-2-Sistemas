---
marp: true
theme: default
paginate: true
size: 16:9
header: 'Smart Inventory · HU-40'
footer: 'Diseño de Sistemas · USFQ · diseno-v1.0.0'
---

<!--
Fuente editable de la presentación final (HU-40).
La versión .pptx se genera desde `generar_pptx.py` con el mismo contenido.
Guion y reparto: `guion.md`. Ensayo: `docs/gestion/actas/2026-11-28-ensayo-presentacion.md`.
-->

# Smart Inventory

## Arquitectura integral y gestión del proyecto

**Diseño de Sistemas · Colegio Politécnico · USFQ**
28 de noviembre de 2026 · `diseno-v1.0.0`

| ID | Integrante | GitHub | Rol |
|---|---|---|---|
| P1 | Elias Benjamin Viera Cifuentes | `elorgus` | Líder de arquitectura |
| P2 | Esteban Danilo Espinoza Cevallos | `EstebanEsp07` | Product Owner |
| P3 | Richard David Jaramillo Martínez | `RichJ-100` | Scrum Master |
| P4 | Joshua David Ribadeneira Gómez | `joshdavr` | Catálogo e Inventario |
| P5 | Jessica Pijal | `JessPCL` | Reposición y calidad |
| P6 | Camila Granda | `CamGranda` | Pedidos y Flota |
| P7 | Luis David Borja Pinargote | `luisdavidborjap-web` | Patrones y SOLID |

<!-- P3 · 0:40 — Abre, presenta al equipo y anuncia la historia que van a contar. -->

---

# El problema y la visión

**Hoy:** no se sabe qué hay ni dónde · lo que vence se pierde · los pedidos se pierden en el camino.

**Visión:** saber qué hay, dónde, de qué lote y cuándo vence; y actuar **antes** de que falte.

**MVP = las 19 historias Must**

- Catálogo y ubicaciones · Inventario y lotes · Reposición y compras
- Pedidos con reserva FEFO · Flota, muelles y AMR · Dashboard en vivo · Roles
- Flujos A (recepción), B (reposición) y C (reserva y despacho)
- Analítica del MVP: solo ingesta al Lakehouse

*Fuera del MVP: pronóstico de demanda, optimización y analítica avanzada (HN Should/Could).*

<!-- P2 · 1:00 — Problema en lenguaje de negocio, no de tecnología. Cierra con el alcance. -->

---

# Arquitectura general · C4 Nivel 2

| Unidad | Contiene | Por qué así |
|---|---|---|
| **UD-1** Núcleo transaccional | SVC-01, SVC-02, SVC-03, SVC-04 | Transacciones locales simples (TX-01 a TX-04); un solo despliegue |
| **UD-2** Flota y Operación | SVC-05 | Telemetría continua y hardware; su caída no afecta el inventario |
| **UD-3** Analítica | SVC-06 + TRX-05 | Cargas pesadas con otro ritmo de cambio |
| **UD-4** Acceso | TRX-01, TRX-02 | Punto de entrada; se replica sin tocar el núcleo |
| **UD-5** Proyección de lectura | TRX-04 | Consumidor reconstruible que escala aparte |

**Monolito modular evolutivo (ADR-001).** Cada módulo tiene su esquema y su credencial (ADR-002); nadie lee ni escribe datos de otro (PRI-02); los módulos se hablan como si ya estuvieran separados (PRI-09). Extraer un módulo cambia el **despliegue**, no las interacciones.

<!-- P1 · 1:10 — Explicar solo la idea: agrupar por transacción, separar lo que tiene otro ritmo. -->

---

# El recorrido vertical: una sola historia

**Recepción → Stock → Alerta → Reposición → Cierre**

| Paso | Qué pasa | Dueño | Hecho que lo prueba |
|---|---|---|---|
| 1 | Se recibe el SKU X con lote y vencimiento | SVC-02 | TX-01 · EVT-04 · EVT-05 |
| 2 | El disponible baja del mínimo | SVC-03 | EVT-14 · EVT-16 |
| 3 | El comprador aprueba y nace la OC | SVC-03 | TX-04 · EVT-17 · EVT-19 |
| 4 | Llega el camión y se recibe la OC | SVC-05 + SVC-02 | EVT-33 · EVT-20 · EVT-15 |

**Regla de oro:** cada paso tiene **un dueño**, una **interacción** (INT) y un **evento** (EVT). El dashboard solo mira.

<!-- P4 · 0:40 — Mapa general; no entrar en detalle, cada uno profundiza su paso. -->

---

# Paso 1 · Recepción y stock

| | |
|---|---|
| **Quién** | ROL-01 Operador de bodega |
| **Interacciones** | INT-01 (TRX-01 → TRX-02) · INT-06 (TRX-02 → SVC-02) · INT-07 (SVC-02 → TRX-03) · INT-08 (TRX-03 → TRX-04) |
| **Transacción** | **TX-01**: lote + movimiento + saldo + outbox, todo o nada |
| **Eventos** | EVT-04 `RecepcionRegistrada` · EVT-05 `SaldoActualizado` |
| **Dashboard** | VL-01 unidades · VL-04 planta interna · VL-06 actividad |

**El dueño del saldo es SVC-02.** Si el broker se cae, el evento espera en el outbox (FAL-01): no se pierde la recepción.

<!-- P4 · 0:55 — Contar la transacción como la clave: el hecho y su aviso se guardan juntos. -->

---

# Paso 2 · La alerta

| | |
|---|---|
| **Quién detecta** | **SVC-03**, no el dashboard |
| **Cómo lo sabe** | Consume EVT-05 por **INT-10** y lo compara con la política del SKU |
| **Con qué dato** | Su réplica local del disponible (ADR-009); no consulta a SVC-02 |
| **Eventos** | EVT-14 `RiesgoAgotamientoDetectado` · EVT-16 `SugerenciaReposicionGenerada` (INT-11) |
| **Dónde se ve** | VL-02 alerta y acción · VL-01 «productos bajo mínimo» |

**Objetivo:** alerta en ≤ 5 s desde EVT-05 (CE-03). Reponer es una decisión de horas: unos segundos de retraso no dañan el negocio.

<!-- P5 · 0:55 — Enfatizar que la detección vive en el dueño de la política. -->

---

# Paso 3 · La reposición

| | |
|---|---|
| **Quién decide** | ROL-03 Comprador (OPS-03: aprobar sugerencia y emitir OC) |
| **Interacción** | **INT-12 (S)**: el comando va a SVC-03, nunca a la proyección |
| **Transacción** | **TX-04**: sugerencia *Aprobada* + OC *Emitida* + outbox |
| **Eventos** | EVT-17 `SugerenciaReposicionAprobada` · EVT-19 `OrdenCompraEmitida` |
| **Salida externa** | INT-14 (A con reintentos) por `PuertoErp` → `AdaptadorErp` → EXT-01 |

**State:** si la sugerencia ya fue *Reemplazada*, la aprobación se rechaza. **Strategy:** la cantidad la calcula `ReposicionMinMax`, `ReposicionPuntoReorden` o `ReposicionPorPronostico` sin cambiar el flujo.

<!-- P5 · 1:00 — La decisión humana es el punto de control; el estado vigente manda. -->

---

# Paso 4 · El cierre

| | |
|---|---|
| **Llega el camión** | EXT-05 → **INT-28** → SVC-05 registra la visita: EVT-33 `VehiculoArribado` |
| **Se asigna muelle** | INT-33 / EVT-34 · se ve en VL-05 |
| **Se recibe contra la OC** | INT-06 + **TX-01** otra vez · EVT-04 con la OC |
| **Se cierra la compra** | INT-09 → EVT-20 `OrdenCompraCerrada` |
| **Se resuelve el riesgo** | INT-10 → EVT-15 `RiesgoAgotamientoResuelto` |

**La alerta desaparece de VL-02.** Nadie escribió datos ajenos: SVC-05 informó la llegada, SVC-02 movió el stock y SVC-03 cerró su OC.

<!-- P6 · 0:55 — Cerrar la historia: el riesgo desaparece porque el stock volvió. -->

---

# Dashboard: dos plantas, un solo dato

**Modo Planta interna** = VL-04 al centro · **Modo Planta externa** = VL-05 al centro.
Comparten VL-01 KPIs, VL-02 alertas, VL-03 pedidos y VL-06 actividad.

| Estado | Condición | Qué ve el usuario |
|---|---|---|
| ● **En vivo** | Retraso ≤ objetivo de la vista (2 s AMR · 5 s resto) | Indicador verde y «Actualizado hace X s» |
| ● **Con retraso** | Retraso > objetivo y ≤ 60 s | Indicador ámbar y hora del último dato |
| ● **Desactualizada** | > 60 s o conexión perdida | Banner rojo; las acciones siguen disponibles |

**Solo lectura (CQRS).** TRX-04 proyecta desde eventos (INT-03) y no decide. Toda acción se valida en el dueño (PRI-07): «Aprobar» viaja a SVC-03 por INT-12.

<!-- P2 · 1:00 — La frescura es honestidad del dato; el dashboard nunca es fuente de verdad. -->

---

# Patrones y SOLID aplicados

| Patrón | Problema que resuelve | Dónde |
|---|---|---|
| **Strategy** | Cambiar la política de reposición sin tocar el flujo | SVC-03 · `EstrategiaReposicion` |
| **Outbox + idempotencia** | No perder el evento si el broker cae (FAL-01) | SVC-02 · TX-01 · INT-07 |
| **CQRS** | Separar consulta de escritura y mostrar frescura | TRX-04 · ADR-005 |
| **State** | Rechazar la aprobación de una sugerencia reemplazada | SVC-03 · `EstadoSugerencia` |
| **Puertos y adaptadores** | Cambiar ERP o transportista sin tocar el dominio | `PuertoErp` · `PuertoTransportista` |
| **Circuit Breaker** | No acumular esperas si Inventario no responde | SVC-04 · INT-19 · FAL-02 |

**SOLID en una frase:** un `PuertoTransportista` con dos adaptadores intercambiables (**LSP**); tres puertos de entrada separados en Inventario (**ISP**); y `PuertoReservasInventario` (**DIP**) para que extraer Inventario no obligue a rediseñar Pedidos.

<!-- P7 · 1:00 — Un patrón = un problema real; no recitar la lista. -->

---

# Gestión: 4 sprints, 141 puntos

| Sprint | Objetivo | Tag |
|---|---|---|
| **S1** | Acordar qué se diseña, para quién y cómo se reparte | `diseno-v0.1.0` |
| **S2** | Hacer visible la arquitectura (C4, datos, flujos, ADR) | `diseno-v0.2.0` |
| **S3** | Cerrar interacciones, calidad, patrones y SOLID | `diseno-v0.3.0` |
| **S4** | Entregar un paquete coherente, trazable y presentable | `diseno-v1.0.0` |

- Tablero GitHub: Backlog · Listo · En curso · En revisión · Terminado.
- Una rama por HU (`hu-NN-…`), PR con revisor asignado y checklist de §6.3.
- ADR inmutables (se reemplazan, no se editan) y `CHANGELOG.md` por release.
- 141 puntos planificados; 19 de 19 historias Must trazadas (HU-35).

<!-- P3 · 0:40 — Mostrar que el proceso dejó evidencia, no solo diapositivas. -->

---

# Contribuciones y cierre

| | Aporte principal |
|---|---|
| **P1** Elias Viera | Contrato maestro, C4 N2, ADR-001/002/004/009, revisión integral y documento consolidado |
| **P2** Esteban Espinoza | Visión y MVP, épicas e historias, dashboard v1/v2, seguridad y presentación |
| **P3** Richard Jaramillo | Repositorio y tablero, 4 actas de sprint, versionamiento, release y verificación final |
| **P4** Joshua Ribadeneira | Glosario y dominio, propiedad de datos, C4 de Inventario, estados y trazabilidad |
| **P5** Jessica Pijal | Flujos A y B, riesgos, 33 RNF, informe final |
| **P6** Camila Granda | Flujo C, C4 de Flota, matriz de interacciones, estados de operación y recorrido integral |
| **P7** Luis David Borja | C4 N1 y N3 de Reposición, patrones, SOLID y CQRS |

**Tres ideas para llevarse:** un dueño por dato · el dashboard informa, no decide · cada paso del flujo tiene dueño, interacción y evento.

*Gracias. Preguntas.*

<!-- P3 presenta la tabla (0:40); cada integrante dice su línea en una frase (7 × 8 s); P1 cierra (0:25). -->
