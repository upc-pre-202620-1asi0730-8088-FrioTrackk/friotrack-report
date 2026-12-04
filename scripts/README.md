# Validación y exportación del informe

El informe editable se mantiene en `README.md`. La carátula final está en `templates/report-cover.docx` y su exportación de una página en `templates/report-cover.pdf`, con las medidas del formato original: 595 × 841 puntos. Incluye a los tres integrantes activos en líneas de texto.

## Comprobación estructural

```shell
python scripts/check-report.py
```

El verificador comprueba referencias y anclas locales, escenarios completos, estimaciones y estados de tareas, orden de contextos genéricos, campos de planificación y las 22 vistas históricas con sus fuentes nativas y hashes. Para AV2 verifica además claves e índices del catálogo relacional, seis vistas del esquema, fuentes editables, enlaces de los documentos de preparación y estimaciones de la propuesta de Sprint 3. La comprobación no acredita aceptación de tareas, trabajo del equipo ni un despliegue nuevo.

## Catálogo relacional AV2

Con `friotrack-api` y este repositorio en directorios hermanos:

```shell
python scripts/build-av2-schema.py
```

El script lee la migración inicial EF Core y genera el catálogo JSON/Markdown, seis vistas SVG y formas nativas diagrams.net en `assets/architecture/av2/`. `--migration` admite una ruta distinta. No requiere base de datos ni credenciales. `schema-manifest.json` conserva los hashes de las vistas; los C4 mantienen un manifiesto separado. Si cambia el esquema, revisar el mapa de contextos, regenerar y comprobar las imágenes antes de exportar el informe.

## Exportación a PDF

Requiere Pandoc, Node.js con Playwright y Chromium, y Python con `pypdf` y `reportlab`. `CHROME_PATH` permite elegir una instalación de Chrome para el proceso de exportación sin interfaz; no utiliza un perfil personal ni controla ventanas abiertas.

Desde la raíz del repositorio:

```shell
pandoc README.md -f gfm -t html5 --standalone --metadata title="FríoTrack - Informe de Trabajo Final" --css scripts/report.css -o report.html
node scripts/render-report.cjs --omit-cover
python scripts/assemble-report.py --stage tb2 --cover templates/report-cover.pdf
python scripts/verify-final-pdf.py --pdf deliverables/upc-pre-202620-1asi0730-8088-blackstartup-report-tb2.pdf
```

La opción `--output` permite elegir una ruta de salida. Las opciones `--stage tb1` y `--stage av2` conservan la exportación histórica con su sufijo. Cuando se utiliza una carátula externa, `--omit-cover` evita duplicar la portada del Markdown.

El renderizador verifica que todas las imágenes carguen. Para las vistas de arquitectura utiliza sus originales SVG y orienta la hoja según la figura. Las tablas de tareas utilizan anchos por nombre de columna. Los enlaces a archivos locales se convierten en enlaces públicos al repositorio para que funcionen al descargar el PDF. La composición conserva la carátula sin reescalarla y añade numeración desde la segunda página.

Antes de publicar, renderizar el PDF a imágenes con Poppler y revisar figuras, tablas, pies, saltos de página y la carátula. Las releases corresponden a los cuatro hitos del proyecto descritos en `CHANGELOG.md`; los recibos históricos conservan sus identificadores de compilación originales.
