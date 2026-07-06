# Informe Grupal 06-07-2026

## Datos generales

- **Fecha de consolidacion:** 06/07/2026
- **Base documental:** 5 informes individuales con fecha 05/07/2026
- **Repositorio de trabajo:** `pptx-pis`
- **Responsable de consolidacion:** Yoset Cozco Mauri

## Resumen de actividades

### Subteam QA

#### Elvis Nifla Zanca

- Diseno de casos de prueba de integracion `CPI-WEB-01` a `CPI-WEB-11`.
- Implementacion y ejecucion de la historia de usuario `HU-WEB-02`.

#### Manuel Mario Champi Sanchez

- Configuracion de framework para pruebas unitarias.
- Implementacion de pruebas unitarias en el modulo de asistencia:
  - `attendance.controller.ts`: 6 pruebas, 100% de cobertura.
  - `attendance.service.ts`: 15 pruebas, 100% de cobertura.
  - `sedes.controller.ts`: 6 pruebas, 100% de cobertura.
  - `sedes.service.ts`: 7 pruebas, 100% de cobertura.
  - `stats.gateway.ts`: 7 pruebas, 100% de cobertura.
- Implementacion y ejecucion de `HU-WEB-02`.

### Subteam Desarrollo

#### Luis Fernando Quispe Sanomamani

- Implementacion de bloqueos pesimistas con `SELECT ... FOR UPDATE` en servicios de asistencia e inventario.
- Creacion del trigger `tg_prevent_negative_stock` para evitar registros con stock negativo.
- Configuracion de Winston como sistema centralizado de logging en ambas APIs.
- Documentacion y validacion de evidencias de las pruebas realizadas.

#### Marco Ponce de Leon

- Modificacion de estilos de la seccion "Catalogo de Servicios" en InfoUNSA.

#### Melvin Castro Calle

- Desarrollo de archivo para reconocer codigos de barras con camara:
  - `apps/asistencia/api/src/barcode/barcode-scanner.html`
- Generacion de codigo de barras con `bwip-js@3.4.3`:
  - `apps/asistencia/api/src/barcode/barcode.controller.ts`
  - `apps/asistencia/api/src/barcode/barcode.module.ts`
  - `apps/asistencia/api/src/barcode/barcode.service.ts`

## Productos de trabajos generados

### QA

- Casos de prueba de integracion para web (`CPI-WEB-01` a `CPI-WEB-11`).
- Framework para ejecucion de pruebas unitarias.
- Suite de pruebas unitarias para el modulo de asistencia.
- Evidencias de ejecucion de `HU-WEB-02`.
- Enlaces de referencia:
  - <https://gitlab.com/Yodetcozco/plataforma-infounsa.git>
  - <https://gitlab.com/Yodetcozco/plataforma-infounsa/-/tree/docs/qa/unitarias-casos-prueba-sprint04/apps/asistencia/api?ref_type=heads>
  - <https://gitlab.com/Yodetcozco/plataforma-infounsa/-/commits/docs/qa/unitarias-casos-prueba-sprint04>
  - <https://drive.google.com/drive/u/3/folders/1KuPMsgZufeJVvDQsIHBe_BnUYNB0c66J>

### Desarrollo

- Implementacion de bloqueos pesimistas en servicios de asistencia e inventario.
- Trigger de base de datos para prevenir stock negativo.
- Sistema de logs estructurados con Winston para ambas APIs.
- Ajustes visuales en la seccion "Catalogo de Servicios" de InfoUNSA.
- Modulo inicial para lectura y generacion de codigos de barras en asistencia.

## Logros y valor agregado

### QA

- Se anadieron 11 casos de pruebas de integracion para web.
- Se implementaron 41 casos de pruebas unitarias para asistencia.
- Se logro cobertura completa en componentes clave del modulo de asistencia evaluados en esta iteracion.
- Se avanzo en la implementacion de historias de usuario web, especialmente `HU-WEB-02` y `HU-WEB-03`.

### Desarrollo

- Se fortalecio la integridad de los datos mediante bloqueos pesimistas para operaciones concurrentes.
- Se agrego una capa adicional de seguridad en inventario con validacion fisica a nivel de base de datos.
- Se centralizo el logging de ambas APIs con Winston, facilitando monitoreo, auditoria y diagnostico.
- Se modernizo visualmente la seccion "Catalogo de Servicios" acorde con la identidad de InfoUNSA.
- Se incorporo funcionalidad base para reconocimiento y generacion de codigos de barras en el modulo de asistencia.

## Impedimentos / Riesgos

### QA

- **Gestion:** Se encontraron errores durante la ejecucion de la historia de usuario `HU-WEB-02`; se depende de su correccion para continuar la ejecucion completa.

### Desarrollo

- **Tecnico:** Los bloqueos pesimistas requieren validacion continua para evitar impactos de rendimiento bajo alta concurrencia.
- **Tecnico:** El trigger `tg_prevent_negative_stock` debe mantenerse alineado con la logica de negocio de la aplicacion para evitar inconsistencias.
- **Tecnico:** La integracion de Winston presento inconvenientes iniciales con Docker y dependencias, obligando a reconstruir contenedores.
- **Gestion:** La coordinacion de cambios en distintos modulos del monorepo exige control para evitar conflictos de configuracion.

## Proximos pasos

### QA

- Implementar pruebas unitarias para pagina web.
- Continuar con la ejecucion de los casos disenados para web una vez corregidos los errores detectados.

### Desarrollo

- Realizar pruebas adicionales de concurrencia sobre los bloqueos pesimistas.
- Verificar el comportamiento del trigger `tg_prevent_negative_stock` con mas casos de entrada y salida.
- Monitorear la rotacion y persistencia de logs generados por Winston.
- Extender las modificaciones visuales a otras secciones de InfoUNSA y a la gestion de convenios.
- Implementar sincronizacion manual y automatica robusta en inventario con estados `Pendiente`, `Enviando`, `Sincronizado`, `Error` y `Conflicto`.

## Anexos

- Carpeta fuente de informes individuales: `informes individuales 05 07 2026`
- Informes consolidados a partir de 5 documentos `.docx`
