# Guion de la presentación final · HU-40

| Campo | Valor |
|---|---|
| Documento | `entregables/presentacion/guion.md` |
| Versión | **1.0.0** |
| Fecha | 2026-11-28 |
| Autor | P2 · Product Owner (`EstebanEsp07`) |
| Revisor | P3 · Scrum Master (`RichJ-100`) |
| Historia | **HU-40** · Presentación final · Sprint 4 |
| Criterios | CA1 recorrido vertical · CA2 los 7 exponen · CA3 ensayo cronometrado con acta |
| Base | `docs/arquitectura/flujos/recorrido-integral.md` (HU-38) y `docs/ARQUITECTURA_BASE.md` §6.3 |
| Diapositivas | `Presentacion-Smart-Inventory.md` (fuente) y `Presentacion-Smart-Inventory.pptx` (generada) |

> **Cómo usar este guion.** No es un texto para leer: es la red de seguridad de quien expone. Cada bloque trae la idea que debe quedar, los IDs que hay que decir en voz alta y la transición al siguiente. Las frases entre comillas son sugerencias, no libretos.

---

## 1. Reparto y cronometraje

Duración objetivo **11:00**; límite del enunciado **12:00**. Siete expositores: nadie habla menos de 40 s ni más de 1:10.

| # | Diapositiva | Expone | Tiempo | Acumulado |
|---|---|---|---|---|
| 1 | Portada y equipo | **P3** | 0:40 | 0:40 |
| 2 | El problema y la visión (MVP) | **P2** | 1:00 | 1:40 |
| 3 | Arquitectura general · C4 N2 | **P1** | 1:10 | 2:50 |
| 4 | El recorrido vertical (mapa) | **P4** | 0:40 | 3:30 |
| 5 | Paso 1 · Recepción y stock | **P4** | 0:55 | 4:25 |
| 6 | Paso 2 · La alerta | **P5** | 0:55 | 5:20 |
| 7 | Paso 3 · La reposición | **P5** | 1:00 | 6:20 |
| 8 | Paso 4 · El cierre | **P6** | 0:55 | 7:15 |
| 9 | Dashboard: dos plantas, un dato | **P2** | 1:00 | 8:15 |
| 10 | Patrones y SOLID | **P7** | 1:00 | 9:15 |
| 11 | Gestión: 4 sprints | **P3** | 0:40 | 9:55 |
| 12 | Contribuciones y cierre | **P3** + los 7 + **P1** | 1:05 | 11:00 |

**Si el profesor recorta a 10:00:** quitar 30 s del bloque 3 (dejar solo UD-1/UD-2/UD-5) y 30 s del bloque 10 (mencionar 3 patrones en vez de 6). No recortar los pasos 5 a 8: son el corazón de la rúbrica.

**Regla de transición:** quien termina nombra a quien sigue y deja una pregunta abierta. Nunca hay silencio ni «bueno, ahora…».

---

## 2. Guion por diapositiva

### Diapositiva 1 · Portada y equipo — P3 (0:40)

**Idea que debe quedar:** somos siete, cada uno es dueño de una parte, y la presentación es una sola historia.

**Guion:**
> «Buenos días. Somos el equipo de **Smart Inventory**, la plataforma de inventario, fulfillment y operación logística que diseñamos para el centro de distribución. Yo soy Richard, Scrum Master. En los próximos once minutos vamos a contar una sola historia: cómo entra un producto a la bodega, cómo el sistema se da cuenta de que se va a agotar, cómo se repone y cómo se cierra el ciclo. Cada uno expone la parte de la que es dueño: Elias la arquitectura, Esteban el producto, Joshua el inventario, Jessica la reposición, Camila la operación y Luis los patrones. Empiezo yo con el problema.»

**No decir:** la lista completa de 42 HU ni el organigrama del curso.

---

### Diapositiva 2 · El problema y la visión — P2 (1:00)

**Idea que debe quedar:** el sistema existe para evitar quiebres, vencimientos y pedidos perdidos; el MVP son 19 historias Must.

**Guion:**
> «El problema es cotidiano: no sabemos qué hay ni dónde; lo que está por vencer se queda en el rack hasta que se pierde; y un pedido puede quedar reservado, sin stock o sin camión y nadie lo ve. La visión es simple: saber qué hay, dónde, de qué lote y cuándo vence, y actuar **antes** de que falte. Eso lo delimitamos en un MVP de **19 historias Must**: catálogo, inventario con lotes, reposición, pedidos con reserva FEFO, flota y muelles, dashboard y roles. La analítica del MVP solo ingesta al Lakehouse; el pronóstico queda para después. Todo el MVP se prueba con tres flujos: A recepción, B reposición y C reserva y despacho. Elias explica cómo se despliega eso.»

**No decir:** funcionalidades fuera del MVP como si estuvieran incluidas.

---

### Diapositiva 3 · Arquitectura general · C4 N2 — P1 (1:10)

**Idea que debe quedar:** monolito modular evolutivo; límites claros; separar lo que tiene otro ritmo.

**Guion:**
> «El C4 nivel 2 muestra cinco unidades de despliegue. **UD-1** es el núcleo transaccional y agrupa Catálogo, Inventario, Reposición y Pedidos: comparten ritmo de cambio y necesitan transacciones locales simples, como TX-01. **UD-2** es Flota, separada desde el MVP porque recibe telemetría continua y habla con hardware; si se cae, el inventario sigue operando. **UD-3** es Analítica, con cargas pesadas y otro ritmo. **UD-4** es el acceso: dashboard y capa de aplicación. **UD-5** es la proyección de lectura, un consumidor que se puede reconstruir y escalar aparte. Todo se comunica por **TRX-03**, el broker. La regla que sostiene esto: cada módulo tiene su esquema y su credencial, nadie lee datos de otro —PRI-02— y los módulos se hablan como si ya estuvieran separados, PRI-09. Por eso extraer Inventario mañana cambia el despliegue, no las interacciones. Joshua cuenta el primer paso del recorrido.»

**Si preguntan «¿por qué no microservicios?»:** costo operativo desproporcionado para SUP-01 a SUP-03; los límites ya están trazados y la extracción es incremental (ADR-001).

---

### Diapositiva 4 · El recorrido vertical — P4 (0:40)

**Idea que debe quedar:** cuatro pasos, cuatro dueños, una cadena de eventos; el flujo C consume stock en el medio.

**Guion:**
> «Este es el corazón de la presentación. Recepción, stock, alerta, reposición y cierre. En cada paso hay un dueño distinto: Inventario mueve el saldo, Reposición detecta y decide la compra, Flota informa la llegada y Reposición cierra la OC. Ningún módulo hace el trabajo del otro: solo se avisan con eventos. Empiezo por el paso 1.»

**Apoyo visual:** señalar la cadena con la mano; no leer la tabla.

---

### Diapositiva 5 · Paso 1 · Recepción y stock — P4 (0:55)

**Idea que debe quedar:** TX-01 guarda hecho y aviso juntos; SVC-02 es el único dueño del saldo.

**Guion:**
> «El operador, ROL-01, registra la recepción desde el dashboard. La orden entra por INT-01 y llega a Inventario por INT-06. Aquí está lo importante: **SVC-02** guarda en una sola transacción, **TX-01**, el lote, el movimiento, el saldo y el evento pendiente en el outbox. Después publica **EVT-04 RecepcionRegistrada** y **EVT-05 SaldoActualizado** por INT-07. Si el broker está caído, el evento espera en el outbox: la recepción no se pierde. La proyección actualiza VL-01, VL-04 y VL-06 por INT-08. Jessica cuenta qué pasa cuando ese saldo baja.»

**Si preguntan por idempotencia:** todo consumidor registra qué eventos procesó; la entrega es al menos una vez (ADR-004).

---

### Diapositiva 6 · Paso 2 · La alerta — P5 (0:55)

**Idea que debe quedar:** la alerta la produce el dueño de la política, no el dashboard.

**Guion:**
> «Reposición consume EVT-05 por **INT-10** y compara el disponible con la política del SKU: mínimo, punto de reorden o pronóstico. No le pregunta a Inventario: usa su réplica local, alimentada por eventos. Si el disponible cae bajo el mínimo emite **EVT-14 RiesgoAgotamientoDetectado**; enseguida calcula la sugerencia con `EstrategiaReposicion` y emite **EVT-16**. La alerta aparece en VL-02 y el KPI en VL-01. El objetivo es ≤ 5 segundos desde EVT-05, y es aceptable porque reponer es una decisión de horas, no de milisegundos. Y algo clave: el dashboard no detecta nada; solo consolida lo que Reposición ya decidió. Ahora, la decisión de compra.»

**Si preguntan «¿por qué no detecta Inventario?»:** ADR-006: la política y la sugerencia son de Reposición; Inventario solo informa el hecho.

---

### Diapositiva 7 · Paso 3 · La reposición — P5 (1:00)

**Idea que debe quedar:** hay un humano que decide; el estado vigente se valida en el dueño; la OC nace en una transacción.

**Guion:**
> «El comprador, ROL-03, ve la sugerencia en VL-02 y aprueba. Ese clic no va a la proyección: va a **SVC-03** por **INT-12**, en modo síncrono. Reposición valida el estado vigente: si la sugerencia ya fue **Reemplazada**, la rechaza con un mensaje claro. Eso es el patrón **State**. Si es válida, en **TX-04** deja la sugerencia *Aprobada* y la OC *Emitida*, y publica **EVT-17** y **EVT-19**. La OC sale al ERP por el `PuertoErp` y su `AdaptadorErp` con INT-14, con reintentos: si el ERP está caído, la OC queda pendiente de envío, no se pierde. La cantidad la calculó una estrategia —mínimo-máximo, punto de reorden o pronóstico— sin que el flujo cambie. Camila cierra el ciclo.»

**Si preguntan por el umbral de OPS-03:** sobre el monto definido en HU-28 se exige segunda aprobación; queda auditado.

---

### Diapositiva 8 · Paso 4 · El cierre — P6 (0:55)

**Idea que debe quedar:** el riesgo desaparece cuando el stock vuelve; cada módulo hizo solo lo suyo.

**Guion:**
> «Llega el camión del proveedor. La garita, EXT-05, avisa por **INT-28** y **SVC-05** registra la visita: **EVT-33 VehiculoArribado**. Se asigna muelle y se ve en VL-05. La recepción se hace contra la OC: es otra vez **TX-01** en Inventario, con **EVT-04** incluyendo la OC. Reposición consume ese EVT-04 por **INT-09**, cierra la OC con **EVT-20** y, cuando el disponible vuelve sobre el mínimo, emite **EVT-15 RiesgoAgotamientoResuelto**. La alerta desaparece de VL-02. Fíjense en lo que **no** pasó: Flota no tocó el saldo, Inventario no cerró la compra y Reposición no movió un camión. Esteban muestra dónde se ve todo esto.»

**Si preguntan por recepción parcial:** la OC queda *RecibidaParcial*; solo se cierra cuando se recibe completa (HN-12).

---

### Diapositiva 9 · Dashboard — P2 (1:00)

**Idea que debe quedar:** dos modos, vistas compartidas, frescura honesta y solo lectura.

**Guion:**
> «El dashboard tiene dos modos. **Planta interna** pone VL-04 al centro: racks, ocupación, lotes, AMR y misiones. **Planta externa** pone VL-05: muelles, camiones, patio y espera. Al cambiar de modo solo cambia el mapa; KPIs, alertas, pedidos y actividad se mantienen. Cada vista dice su frescura: **En vivo** si el retraso está dentro del objetivo —2 segundos para posiciones de AMR, 5 para el resto—; **Con retraso** si lo supera hasta 60 segundos; **Desactualizada** si pasa de 60 o se pierde la conexión. Ese indicador es la forma honesta de mostrar consistencia eventual. Y es de **solo lectura**: TRX-04 proyecta desde eventos y nunca decide. Por eso una vista desactualizada no bloquea una acción: el botón viaja al dueño y el dueño valida. Luis explica los patrones que hacen posible todo esto.»

**Si preguntan «¿por qué el botón funciona con datos viejos?»:** PRI-07; SVC-03 revalida el estado y rechaza si cambió.

---

### Diapositiva 10 · Patrones y SOLID — P7 (1:00)

**Idea que debe quedar:** cada patrón resuelve un problema concreto del sistema, no es decoración.

**Guion:**
> «Seis patrones, cada uno con su problema. **Strategy** permite cambiar la política de reposición sin tocar el flujo. **Outbox con idempotencia** evita perder el evento cuando el broker cae: el hecho y su aviso se guardan en TX-01. **CQRS** separa la lectura del dashboard de las escrituras del negocio. **State** impide aprobar una sugerencia reemplazada. **Puertos y adaptadores** aíslan ERP y transportistas. Y **Circuit Breaker** evita acumular esperas cuando Inventario no responde en la reserva síncrona. En SOLID, un solo ejemplo: en Flota, `PuertoTransportista` tiene dos adaptadores intercambiables —propio y externo— y ambos respetan el mismo contrato, eso es **LSP**. En Inventario, `ConsultaExistencias`, `RegistroMovimientos` y `GestionReservas` son puertos separados —**ISP**— y Pedidos depende de `PuertoReservasInventario` —**DIP**—: por eso extraer Inventario no obliga a rediseñar Pedidos.»

**No decir:** los cinco principios recitados de memoria sin ejemplo.

---

### Diapositiva 11 · Gestión — P3 (0:40)

**Idea que debe quedar:** el proceso dejó evidencia verificable.

**Guion:**
> «Cuatro sprints de dos semanas y **141 puntos**. Cada sprint cerró con su tag: `diseno-v0.1.0`, `v0.2.0`, `v0.3.0` y `v1.0.0`. El tablero tuvo cinco columnas, una rama por HU y un PR con revisor asignado y checklist. Los ADR son inmutables: si cambia una decisión, se crea otro que la reemplaza. El CHANGELOG registra cada release. Y la matriz de trazabilidad cubre las **19 de 19** historias Must: ninguna quedó sin artefacto. Ahora, quién hizo qué.»

---

### Diapositiva 12 · Contribuciones y cierre — P3, los 7 y P1 (1:05)

**P3 (0:25):**
> «Esta tabla sale de los `CONTRIBUCIONES.md` de cada uno. La leo rápida y cada uno dice su línea en una frase.»

**Cada integrante (≈8 s), en orden:**

- **P1:** «Contrato maestro, C4 de contenedores, los ADR de límites y la revisión integral.»
- **P2:** «Visión, MVP, backlog, dashboard y esta presentación.»
- **P3:** «Repositorio, tablero, cuatro actas, versionamiento y release.»
- **P4:** «Dominio, propiedad de datos, Inventario y trazabilidad.»
- **P5:** «Flujos A y B, riesgos, requisitos de calidad e informe.»
- **P6:** «Flujo C, Flota, interacciones y recorrido integral.»
- **P7:** «Contexto, Reposición, patrones, SOLID y CQRS.»

**P1 cierra (0:25):**
> «Tres ideas para llevarse. Uno: **un dueño por dato**; si un dato tiene dos dueños, el diseño está mal. Dos: **el dashboard informa, no decide**; toda acción se valida en el dueño. Tres: el flujo vertical se entiende de punta a punta porque cada paso tiene dueño, interacción y evento. Eso es Smart Inventory. Gracias. ¿Preguntas?»

---

## 3. Banco de preguntas probable

| Pregunta | Respuesta corta | Evidencia |
|---|---|---|
| ¿Por qué un monolito y no microservicios? | Costo operativo desproporcionado para la carga del MVP; límites ya trazados; extracción incremental sin rediseñar flujos | ADR-001, PRI-09 |
| ¿Quién es el dueño del saldo? | Solo SVC-02; los demás piden o consumen eventos | §5, PRI-02 |
| ¿Cómo evitan perder un evento? | Outbox en la misma transacción + entrega al menos una vez + consumidor idempotente | TX-01, ADR-004 |
| ¿Por qué la reserva es síncrona y lo demás asíncrono? | Protege el invariante «disponible nunca negativo» antes de continuar | INT-19, ADR-003 |
| ¿Qué pasa si el dashboard está desactualizado? | Se muestra el estado; la acción se valida en el dueño y puede rechazarse | PRI-07, §8.2 |
| ¿Cómo se evita aprobar dos veces la misma sugerencia? | Estado vigente en SVC-03; si fue reemplazada, se rechaza; auditoría de OPS-03 | EST-sugerencia, TX-04 |
| ¿Qué pasa si el ERP está caído? | La OC queda *Emitida* pendiente de envío, con reintentos | FAL-05, INT-14 |
| ¿Qué pasa si Inventario no responde en la reserva? | Pedido en *PendienteReserva*, reintento idempotente, Circuit Breaker | FAL-02, INT-19 |
| ¿El dashboard es tiempo real? | Es casi real: consistencia eventual con frescura visible (≤ 5 s; 2 s AMR) | CE-01, §8.2 |
| ¿Qué quedó fuera del MVP? | Pronóstico, analítica avanzada y optimización; el MVP solo ingesta al Lakehouse | HN-22, HN-23 |

**Regla:** si nadie sabe la respuesta, la dice P1 y se ofrece el artefacto. Nunca se inventa un ID ni un número.

---

## 4. Antes de exponer (checklist)

- [ ] Ensayo cronometrado hecho con los 7, acta completada en `docs/gestion/actas/2026-11-28-ensayo-presentacion.md`.
- [ ] Cada expositor puede decir su parte **sin leer** la diapositiva.
- [ ] Los IDs se dicen como en el contrato: `SVC-02`, `EVT-05`, `INT-12`, `TX-01`; nunca sinónimos ni traducciones.
- [ ] Transiciones ensayadas: nadie termina con «…y eso es todo».
- [ ] Diapositivas 5 a 8 abiertas en orden; el diagrama del recorrido visible mientras se habla.
- [ ] Cronómetro visible para P3, que hace señas a los 10:30 y a los 11:00.
- [ ] Plan B si falla el proyector: `Presentacion-Smart-Inventory.pptx` en USB y PDF exportado.
- [ ] Se sabe quién responde cada pregunta del banco (§3).

---

## 5. Trazabilidad de la HU-40

| Criterio | Dónde se cumple |
|---|---|
| **CA1.** Recorre recepción → stock → alerta → reposición explicando responsabilidades e interacciones | Diapositivas 4 a 8, basadas en `recorrido-integral.md` (HU-38) y §6.3 |
| **CA2.** Identifica autores y contribuciones; los 7 exponen | Diapositiva 1 (equipo), diapositiva 12 (contribuciones) y reparto de §1 |
| **CA3.** Ensayo cronometrado registrado en un acta | `docs/gestion/actas/2026-11-28-ensayo-presentacion.md` |

---

## Historial de cambios

| Versión | Fecha | Autor | Cambio | HU |
|---|---|---|---|---|
| 1.0.0 | 2026-11-28 | P2 | Guion, reparto, cronometraje, banco de preguntas y checklist | HU-40 |
