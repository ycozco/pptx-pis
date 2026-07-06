# Informe de Avance

## Datos generales

- **Anio:** 2026
- **Fecha:** 22/06/2026
- **Equipo:** InnovaCoding
- **Creado por:** Yoset Cozco Mauri ~PM

## Resumen de actividades

### Subteam QA (Miguel - Elvis - Mario)

#### Elvis Nifla Zanca

- **Trabajo:** Definicion de casos de uso de pruebas de sistemas para RFS-WEB-02
  **Horas invertidas:** 1:30h
- **Trabajo:** Definicion de casos de uso de pruebas de sistemas para RFS-WEB-05
  **Horas invertidas:** 1:30h
- **Trabajo:** Definicion de casos de uso de pruebas de aceptacion para RFS-WEB-08
  **Horas invertidas:** 1:30h
- **Trabajo:** Creacion de rama test en GitLab e implementacion de pruebas
  **Horas invertidas:** 3:00h

#### Manuel Mario Champi Sanchez

- **Trabajo:** Definicion de casos de uso de pruebas de sistemas para RFS-WEB-03
  **Horas invertidas:** 1:30h
- **Trabajo:** Definicion de casos de uso de pruebas de sistemas para RFS-WEB-06
  **Horas invertidas:** 1:30h
- **Trabajo:** Creacion de caso de pruebas de sistemas para RF-AST-01
  **Horas invertidas:** 1:00h
- **Trabajo:** Creacion de caso de pruebas de sistemas para RF-AST-04
  **Horas invertidas:** 1:30h
- **Trabajo:** Vinculacion a la rama test en GitLab e implementacion de pruebas
  **Horas invertidas:** 3:00h

#### Miguel Angel Tinta Aguilar

- **Trabajo:** Creacion de caso de pruebas de sistemas para RF-WEB-01
  **Horas invertidas:** 1:30h
- **Trabajo:** Creacion de caso de pruebas de sistemas para RF-WEB-04
  **Horas invertidas:** 1:30h
- **Trabajo:** Creacion de caso de pruebas de sistemas para RF-WEB-07
  **Horas invertidas:** 1:30h
- **Trabajo:** Creacion de caso de pruebas de sistemas para RF-AST-02
  **Horas invertidas:** 1:00h
- **Trabajo:** Creacion de caso de pruebas de sistemas para RF-INV-01
  **Horas invertidas:** 1:00h
- **Trabajo:** Actualizacion del Plan de Pruebas
  **Horas invertidas:** 1:00h

### Subteam Desarrollo (Emerson - Maria - Marco - Luis - Melvin)

#### Emerson Danny Mendoza Hilasaca

- **Trabajo:** Crear el endpoint `/attendance/sync` en NestJS (PostgreSQL 18.4) que reciba un lote JSON e inserte en una transaccion.
  **Horas invertidas:** 3h
- **Trabajo:** Implementar logica de rollback en base local SQLite 3.53.2/SQLCipher: revertir marcas a estado pendiente si el envio del lote al servidor falla.
  **Horas invertidas:** 3h 24m
- **Trabajo:** Programar listener de entrada de teclado (emulacion de lector de DNI) en React 19.2.7 (Electron) consultando la base SQLite 3.53.2/SQLCipher en menor a 500ms.
  **Horas invertidas:** 2h 12m
- **Trabajo:** Migrar conexiones de PostgreSQL a Prisma 7 y anadir fallbacks a localhost para evitar caidas fuera de Docker.
  **Horas invertidas:** 40m

#### Luis Fernando Quispe Sanomamani

- **Trabajo:** Creacion del documento de Arquitectura del portal web.
  **Horas invertidas:** 7h30m
- **Trabajo:** Configurar la generacion de PDF del reporte en NestJS integrando la libreria `pdfkit@0.19.1` en el servidor.
  **Rama:** `feature/asistencia-generador-pdf`
  **Commits:**
  - `feat(asistencia): implementando el pdfkit en el attendace.service`
  - `feat(asistencia): instalacion de pdfkit para generacion de reportes`
  - `feat(asistencia): ajustando gitignore para ignorar wordpress y archivos innecesarios`
  **Horas invertidas:** 3h30m
- **Trabajo:** Desarrollar descarga de reportes PDF mediante flujo de datos (Stream Response) en el controlador de NestJS.
  **Rama:** `feature/asistencia-generador-pdf`
  **Commits:**
  - `feat(asistencia): refactorizando codigo en attendance.controller para implementar stream response PDF`
  - `feat(asistencia): refactorizando codigo en attendance.service para implementar stream response PDF`
  **Horas invertidas:** 2h35m
- **Trabajo:** Escribir consultas SQL agregadas en NestJS (PostgreSQL 18.4) para calcular asistencias, tardanzas e inasistencias por rango de fecha.
  **Rama:** `feature/asistencia-generador-pdf`
  **Commits:**
  - `feat(asistencia): agregar endpoint de reporte de estadisticas en attendance.controller`
  - `feat(asistencia): agregar consulta SQL agregada para estadisticas de asistencia en attendance.service`
  **Horas invertidas:** 2h15m

#### Marco Antonio Ponce de Leon Aguilar

- **Trabajo:** Actualizar los plugins viables en el despliegue de InfoUNSA.
  **Horas invertidas:** 1h 30m
- **Trabajo:** Crear el layout base en React 19.2.7 (Electron 42.4.1 LTS) para el kiosco de escritorio con bloqueo de pantalla completa.
  **Horas invertidas:** 3h
- **Trabajo:** Programar validacion con expresion regular `/^\d{8}$/` en el campo input de busqueda de DNI en React 19.2.7 (Electron).
  **Horas invertidas:** 1h 30m
- **Trabajo:** Modificar modo kiosco para que se muestre el panel de registro y sin barra lateral.
  **Horas invertidas:** 2h

#### Maria Concepcion Quijia Alvarez

- **Trabajo:** Tareas delegadas de desarrollo/analisis. Se delego tareas de analisis y desarrollo al equipo de trabajo, tales como la implementacion de las historias de usuario 1 y 2 del sistema de asistencia.
  **Horas invertidas:** 9h

#### Melvin Elian Castro Calle

- **Trabajo:** Tareas delegadas de desarrollo/analisis. Se delego tareas de analisis y desarrollo al equipo de trabajo, tales como la implementacion de las historias de usuario 1 y 2 del sistema de asistencia.
  **Horas invertidas:** 8h

## Productos de trabajos generados

### Subteam QA (Miguel - Elvis - Mario)

#### Elvis Nifla Zanca

- Casos de pruebas.
- Definicion de casos de uso de pruebas de sistemas para RF-WEB-02, RF-WEB-05, RF-INV-08.
- Implementacion de pruebas en GitLab en la rama `test`.
- Enlace: <https://gitlab.com/Yodetcozco/plataforma-infounsa.git>

#### Manuel Mario Champi Sanchez

- Casos de pruebas.
- Definicion de casos de uso de pruebas de sistemas para RF-WEB-03, RF-WEB-06, RF-AST-01, RF-AST-04.
- Implementacion de pruebas en GitLab en la rama `test`.
- Enlace: <https://gitlab.com/Yodetcozco/plataforma-infounsa.git>

#### Miguel Angel Tinta Aguilar

- Actualizacion del Plan de Pruebas.
- Actualizacion de acuerdo a requerimientos actualizados. Se establecen requisitos para el entorno de pruebas.
- Archivos: `CASOS DE PRUEBAS-WEB.docx`, `CASOS DE PRUEBAS-INVENTARIO.docx`, `CASOS DE PRUEBA-ASISTENCIA.docx`
- Definicion de casos de pruebas de sistemas para RF-WEB-01, RF-WEB-04, RF-AST-02, RF-INV-01.
- Documento: `PLAN DE PRUEBAS`

### Subteam Desarrollo (Emerson - Maria - Marco - Luis - Melvin)

#### Emerson Danny Mendoza Hilasaca

- Enlace de rama GitLab con logica de rollback y listener de entrada por teclado: rama `feature/asistencia/desktop-offline-sqlite`
  <https://gitlab.com/Yodetcozco/plataforma-infounsa.git>
- Enlace a rama de la creacion de endpoint attendance y migraciones a Prisma: rama `chore/deps/setup-prisma7-postgres`
  <https://gitlab.com/Yodetcozco/plataforma-infounsa.git>

#### Luis Fernando Quispe Sanomamani

- Consultas SQL agregadas en NestJS (PostgreSQL 18.4) para el calculo de asistencias, tardanzas e inasistencias por rango de fechas.
- Desarrollo de la descarga de reportes PDF mediante Stream Response en el controlador de NestJS.
- Documento de Arquitectura del Portal Web.
- Implementacion de la generacion de reportes PDF en NestJS utilizando la libreria `pdfkit@0.19.1`.

#### Marco Antonio Ponce de Leon Aguilar

- Creacion del layout base del kiosco del sistema de asistencia (`feat/asistencia/kiosco-layout-base`).
- Se actualizaron los plugins de WordPress que no generan incompatibilidades.
- Validacion de DNI mediante expresiones regulares (`feat/asistencia/dni-regex-validation`).

#### Maria Concepcion Quijia Alvarez

- Avances en tareas delegadas. Se delego tareas de analisis y desarrollo al equipo de trabajo, tales como la implementacion de las historias de usuario 1 y 2 del sistema de asistencia.

#### Melvin Elian Castro Calle

- Avances en tareas delegadas. Se delego tareas de analisis y desarrollo al equipo de trabajo, tales como la implementacion de las historias de usuario 1 y 2 del sistema de asistencia.

## Logros y valor agregado

### Subteam QA (Miguel - Elvis - Mario)

#### Elvis Nifla Zanca

- Se anadieron 6 casos de pruebas de sistemas para el RF-WEB-05.
- Se anadieron 8 casos de pruebas de sistemas para el RF-WEB-08.
- Se anadieron 9 casos de pruebas de sistemas para el RF-WEB-02.

#### Manuel Mario Champi Sanchez

- Se anadieron 15 casos de pruebas de sistemas para el RF-AST-01.
- Se anadieron 5 casos de pruebas de sistemas para el RF-AST-04.
- Se anadieron 5 casos de pruebas de sistemas para el RF-WEB-06.
- Se anadieron 5 casos de pruebas de sistemas para el RF-WEB-03.

#### Miguel Angel Tinta Aguilar

- Se anadieron 3 casos de pruebas de sistemas para el RF-AST-02.
- Se anadieron 3 casos de pruebas de sistemas para el RF-WEB-04.
- Se anadieron 3 casos de pruebas de sistemas para el RF-INV-01.
- Se anadieron 3 casos de pruebas de sistemas para el RF-WEB-01.
- Se anadieron 3 casos de pruebas de sistemas para el RF-WEB-07.

### Subteam Desarrollo (Emerson - Maria - Marco - Luis - Melvin)

#### Emerson Danny Mendoza Hilasaca

- Se real

#### Luis Fernando Quispe Sanomamani

- Se configuro la generacion de reportes en formato PDF integrando la libreria `pdfkit@0.19.1` en el servidor NestJS, permitiendo la creacion dinamica de documentos.
- Se desarrollaron consultas SQL agregadas en NestJS con PostgreSQL 18.4 para obtener estadisticas de asistencias, tardanzas e inasistencias por rango de fechas, mejorando la eficiencia en la generacion de reportes.
- Se elaboro el documento de Arquitectura del Portal Web, definiendo la estructura, componentes y organizacion de la solucion para facilitar su desarrollo y mantenimiento.
- Se implemento la descarga de reportes PDF mediante Stream Response, optimizando la transferencia de archivos al cliente sin necesidad de almacenarlos previamente en el servidor.

#### Marco Antonio Ponce de Leon Aguilar

- Se implemento el kiosco de escritorio en Windows con bloqueo de pantalla completa.
- Se implemento una funcion que valida los DNI mediante expresiones regulares, considerando tambien casos de contingencia para su uso posterior en cualquier modulo del sistema.

## Impedimentos / Riesgos

### Subteam QA (Miguel - Elvis - Mario)

#### Elvis Nifla Zanca

- **Gestion:** No se pudo hacer la implementacion de todos los casos de uso planteados debido a que el sistema de inventario no cuenta con todas las funcionalidades al momento en que se realizaron las pruebas.

#### Manuel Mario Champi Sanchez

- **Gestion:** No se pudo hacer la implementacion de todos los casos de uso planteados debido a que el sistema de inventario no cuenta con todas las funcionalidades al momento en que se realizaron las pruebas.

#### Miguel Angel Tinta Aguilar

- **Gestion:** No se pudo hacer la implementacion de todos los casos de uso planteados debido a que el sistema de inventario no cuenta con todas las funcionalidades al momento en que se realizaron las pruebas.

### Subteam Desarrollo (Emerson - Maria - Marco - Luis - Melvin)

#### Emerson Danny Mendoza Hilasaca

- Ninguno.

#### Luis Fernando Quispe Sanomamani

- **Gestion:** Cambios futuros en los requerimientos de los reportes podrian generar modificaciones en la logica implementada y en la arquitectura del modulo.
- **Gestion:** Se presentaron dificultades iniciales en el manejo de ramas del repositorio Git debido al proceso de adaptacion al flujo de trabajo del equipo.
- **Tecnico:** Al inicio del desarrollo se presento una curva de aprendizaje con NestJS, lo que requirio tiempo adicional para comprender la arquitectura del proyecto antes de implementar nuevas funcionalidades.
- **Tecnico:** La generacion dinamica de archivos PDF requiere un adecuado manejo de memoria y flujo de datos para evitar problemas de rendimiento.
- **Tecnico:** Las consultas SQL agregadas podrian requerir optimizaciones conforme aumente el volumen de informacion almacenada.

#### Marco Antonio Ponce de Leon Aguilar

- Sin impedimentos de momento.

## Proximos pasos

### Subteam QA (Miguel - Elvis - Mario)

#### Elvis Nifla Zanca

- Implementar los siguientes casos de pruebas en los 3 modulos: asistencia, inventario y pagina web.

#### Manuel Mario Champi Sanchez

- Implementar los siguientes casos de pruebas en los 3 modulos: asistencia, inventario y pagina web.

#### Miguel Angel Tinta Aguilar

- Programar suites de casos de pruebas de sistema, integracion y unitarias en el primer prototipo.

### Subteam Desarrollo (Emerson - Maria - Marco - Luis - Melvin)

#### Emerson Danny Mendoza Hilasaca

- Delegar tarea de redaccion de la arquitectura del sistema web.
- Preparar el entorno de los sistemas de inventario y asistencia.

#### Luis Fernando Quispe Sanomamani

- Continuar con el desarrollo y las pruebas del modulo de generacion de reportes PDF.
- Continuar fortaleciendo el manejo de NestJS y el flujo de trabajo con ramas en Git para agilizar el desarrollo.
- Corregir las observaciones identificadas durante las pruebas del sistema.
- Finalizar los ajustes pendientes del documento de Arquitectura del Portal Web.
- Optimizar las consultas SQL utilizadas para la generacion de reportes.

#### Marco Antonio Ponce de Leon Aguilar

- Terminar de implementar las tareas restantes sobre el sistema de asistencia.

## Anexos

- Carpeta de informes personales:
  <https://drive.google.com/drive/folders/1km-ytAEFmfuIgtbziWzL0psMciIUxpJx?usp=drive_link>
