# Changelog

Todos los cambios notables del complemento se documentan en este archivo.

El formato esta basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/),
y este proyecto se adhiere a [Versionado Semantico](https://semver.org/lang/es/).

El complemento nacio dentro del repositorio del visor, en `mapalab/plugin/`, y se separo el
2026-08-17 conservando su historial. Las versiones hasta la 0.14.0 estan documentadas en el
CHANGELOG de aquel repositorio, entre sus versiones 1.117.0 y 1.128.1.

---

## [No publicado]

## [0.19.4] - 2026-12-02

### Cambiado

- Correo de contacto del complemento en `metadata.txt`: renato.arroyo@iieg.gob.mx.
- `author` nombra al desarrollador, Edgar Villarreal, junto al instituto; el `about` y el README traen los dos correos.

## [0.19.3] - 2026-12-01

### Corregido

- La lista de municipios se carga también cuando el catálogo sale de la caché, con caché propia por fuente.
- Si la lista o los contornos fallan, el complemento lo avisa en lugar de ocultar la fila o encuadrar todo Jalisco.
- El modo IIEG/INEGI se envía como `source`: el zoom usa los contornos de la fuente activa.
- Las capas sin campo de municipio se filtran por BBOX de los municipios elegidos, también en los mapas compartidos.
- La ZMG incluye Acatlán de Juárez (14002): diez municipios.

## [0.19.2] - 2026-11-27

### Cambiado

- El título de la tarjeta de capas seleccionadas va en negro; el del modal sigue en morado.

## [0.19.1] - 2026-11-26

### Agregado

- **Modo icono**: las tarjetas de municipio y de capas y el panel del catálogo se minimizan a un
  botón redondo sobre el mapa, con su icono, y vuelven con un clic. El botón de minimizar está junto
  al bote, al selector o en el título del panel. Los botones se apilan a la derecha con el mismo
  espacio que las tarjetas y el zoom a municipios descuenta solo lo que ocupan.
- **Carga del catálogo**: mientras baja la lista, el panel muestra el logo de MapaLab con un
  indicador giratorio en la identidad del instituto y «Cargando catálogo…».
- El bote de la tarjeta de municipio lleva el número de selecciones: cada municipio suma 1, y una
  región, la ZMG o todo Jalisco marcado suman 1 en conjunto.

### Cambiado

- El botón *ZMG* pasa al menú de municipio, que ahora trae tres secciones: **General** (Jalisco
  completo, sin filtro, y la Zona Metropolitana con los municipios que incluye), **Regiones** (cada
  una suma o quita sus municipios) y **Municipios**.
- *Limpiar* deja de ser un botón con borde y pasa a ser el bote rojo de las tarjetas.
- Las acciones del título del panel, las de la tarjeta de municipio y las de la tarjeta de capas
  comparten tamaño, fondo y separación.
- Los iconos de acción se homologan: mismo trazo morado, sin fondo, del mismo tamaño y centrados
  (minimizar, recargar, compartir, leyendas, encuadrar, descargar y mover); el bote sigue en rojo.
  El de recargar ya no baja del servidor con su naranja.
- El minimizar de la tarjeta de capas (que la dejaba solo en su título) se retira: lo sustituye el
  modo icono.

## [0.19.0] - 2026-11-25

### Agregado

- **La capa elegida se despliega en la tarjeta del mapa**, como en el visor: un recuadro blanco con
  el nombre, una fila de acciones (periodo en el borde izquierdo, leyendas, encuadrar y descargar;
  el bote rojo para quitarla, a la derecha) y la leyenda en blanco. Encuadrar lleva el mapa a los
  municipios filtrados de la capa, o a toda la capa si no tiene filtro, fuera de la franja que
  ocupan las tarjetas; marcar municipios también respeta esa franja. Un grupo muestra la leyenda de cada capa con su nombre. Elegir una capa en el
  catálogo también la despliega.
- **Píldora de periodo**: cada capa con fechas muestra su año o mes junto al nombre; en la capa
  elegida abre un menú con los años y sus meses, con la identidad del instituto y desplazable.
- **Reordenar las capas** arrastrando desde el icono de mover. El orden se aplica al árbol de capas
  de QGIS y la tarjeta sigue también los cambios hechos desde el panel de capas.
- La tarjeta se **minimiza** a su título y vuelve con +. Junto a ese botón, el bote con el número de
  capas las quita todas (con las selecciones de la consulta) tras confirmarlo.
- **Tarjeta de municipio sobre el mapa**, encima de la de capas, cuando la capa elegida lo admite.
  Minimizada, la tarjeta de capas toma su mismo ancho y alto.
- El selector IIEG | INEGI pasa al título de la tarjeta de capas, junto al bote, con la identidad
  del visor.
- **Avisos dentro del mapa**: los mensajes del complemento (como «Sin elementos de MapaLab en ese
  punto») salen abajo al centro del lienzo y se ocultan solos.
- **Doble clic sobre un grupo** lo agrega completo; un clic lo abre o lo pliega.
- El catálogo esconde su barra de desplazamiento y muestra un desvanecido con flecha en el borde que
  tiene más contenido; la flecha lleva al inicio o al final.

### Cambiado

- Las tarjetas del mapa quedan pegadas a la derecha, blancas, con sombra suave y la misma separación
  entre ellas que con el borde; la capa elegida y los campos van en el azul del buscador.
- El panel queda solo con el buscador, a todo lo ancho, y el catálogo: recargar y abrir un mapa
  compartido pasan a iconos en el título, y el diálogo lleva la identidad de las tarjetas.
- El icono del complemento es el logo corto de MapaLab desde la instalación, sin esperar a que
  baje el del servidor.

### Eliminado

- Del panel: la lista de capas seleccionadas, los filtros de municipio y fecha, la fila de botones
  (*Agregar*, *Descargar*, *Limpiar*, *Abrir*) y la línea de estado. Todo vive ahora en el mapa o en
  el doble clic.

## [0.18.0] - 2026-11-24

### Agregado

- **Eventos vigentes** al inicio del catálogo, como un tema más con su icono, sus etiquetas,
  categorías y capas (con el alias del evento). Solo aparecen mientras el visor los publica; los
  eventos *lite*, que no traen capas, y los que no resuelven ninguna capa del catálogo no se
  muestran. Sin conexión, el catálogo guardado se abre sin eventos.
- **Capas seleccionadas**: las capas y grupos cargados quedan fijos arriba del árbol y en una
  tarjeta sobre el mapa, con su contador, clic para ubicarlas en el catálogo y ✕ para quitarlas.
  En el panel la tarjeta tiene el ancho del buscador y las ✕ quedan afuera, alineadas con recargar.
- Marcar municipios (o ZMG) acerca el mapa a ellos; desmarcarlos vuelve a todo Jalisco.

### Cambiado

- Las cuatro acciones en una sola fila: **Agregar**, **Descargar**, **Limpiar** y **Abrir**, cada una
  con su explicación en el tooltip; las dos primeras se llevan más ancho.
- Municipio y fecha sin etiqueta, con la ayuda en el tooltip de cada control; sin municipio marcado
  el filtro dice «Jalisco». Los desplegables llevan la identidad del instituto y sus listas se ven
  como el menú: sin casillas, lo elegido en naranja y el resto con realce gris al pasar.
- El escaneo de seguridad (`scripts/scan.sh`) corre sobre `python:3.15-slim`.

### Corregido

- El catálogo respeta los temas y capas ocultos del menú del visor (`hiddenInMenu`): ya no
  aparecen Ortofotos ni el tema de eventos autocreado. Siguen disponibles para abrir mapas
  compartidos.
- La lista de años se cerraba al hacer clic: se abría encima del control y el clic elegía el año
  actual. Ahora despliega hacia abajo, con doce opciones visibles.
- Sin el aviso «No hay capas de selección en el proyecto» al limpiar.
- El filtro por municipio no hacía nada en las capas cuyo campo declarado no existe en el servicio
  (`clave_municipio` donde la capa publica `cvegeo_municipio`): ahora se usa el campo que la capa
  sí tiene, en el orden `clave_municipio`, `clave_geo`, `cvegeo_municipio`, `municipio`, `nombre`.
- La ✕ de la primera capa agregada no aparecía en el árbol hasta agregar otra.
- Los temas con icono propio en el visor (como «Recursos y calidad de vida») salían sin icono.
- Quitar un grupo, o cambiarle el filtro, borraba también todas las demás capas sueltas del
  proyecto y dejaba el mapa en blanco.
- Los grupos ya no llevan casilla: se agregan con **Agregar** y se quitan con la ✕, como las capas.

## [0.17.0] - 2026-10-16

Listo para el repositorio oficial de complementos de QGIS. Probado en QGIS 3.40 y 4.0.

### Agregado

- **Soporte de QGIS 4** (Qt 6): enums con su nombre completo, `QMetaType` en lugar de `QVariant`,
  `exec()`, posicion del mouse compatible y `QSvgWidget` desde `QtSvgWidgets` cuando hace falta. El
  mismo codigo corre en 3.40 y en 4.x; `qgisMaximumVersion=4.99`.
- `make scan`: corre sobre el zip Bandit y detect-secrets, los escaneres que bloquean una version en
  el repositorio oficial, y flake8 como informe.
- README en ingles con instalacion, uso y requisitos, y GIFs de la busqueda con filtros, la consulta
  por clic y los mapas compartidos.

### Cambiado

- `metadata.txt` con descripcion en ingles, el changelog de las ultimas versiones y
  `experimental=True` para la primera publicacion.
- `make tokens` toma la direccion del `tokens.qss` de `TOKENS_URL` y su token de `TOKENS_AUTH`; ya no
  hay rutas de servicios internos en el repositorio.
- El boton de ayuda de los filtros se ve como un circulo con «?».
- El servidor viene configurado como `https://iieg.jalisco.gob.mx`: el panel carga el catalogo al
  abrirse sin preguntar. Otro servidor se pone desde «Cambiar servidor…».

### Corregido

- Bandit marcaba dos hallazgos altos por SHA-1 en los nombres de la cache; se declara
  `usedforsecurity=False`, porque no protege nada.

---

## [0.16.0] - 2026-10-16

Probado en QGIS 3.40.

### Agregado

- **Filtro por municipio y por fecha** debajo del arbol. Municipio aparece si la capa declara su
  campo (`searchMeta.municipioField`), con boton ZMG; fecha, si `/periodicity` trae periodos o si es
  un raster con `timeEnabled`. Arranca en el periodo del visor (`defaultDate`: el ultimo mes con
  `latest`, el ano completo con `{year}`). Cambiar el filtro actualiza la capa ya cargada y su
  nombre («Feminicidios (tasa) · ago 2026 · ZMG»). Aplica tambien a la consulta por clic y a la
  descarga, que guarda el periodo y los municipios en el nombre del archivo. En grupos solo aplica
  el municipio, y cambiarlo rearma el grupo.
- Los rasters con dimension `TIME` mandan `TIME=AAAA-MM-01` y su estilo del mes (`timeStylePattern`).
- **Abrir mapa compartido** (menu Web → MapaLab y boton del panel): acepta el enlace del visor
  (`?s=` o `?share=`) o el codigo de 10 letras, muestra las capas antes de agregarlas y las monta en
  un grupo «Mapa compartido · <codigo>» con su orden, visibilidad, opacidad, filtros, municipios y
  limites IIEG/INEGI; encuadra la vista y trae opcionalmente un mapa base y las anotaciones (texto
  plano). El mapa base es OpenStreetMap: los raster de CARTO piden llave y sin ella llegan con
  marca de agua. De un compartido de dos paneles toma el activo. Si una capa con fecha por defecto
  llega sin fecha, se aplica la del visor en vez de dibujarla vacia.

### Cambiado

- Las capas temporales ya no entran con todos los periodos encimados: entran con el del visor.

---

## [0.15.0] - 2026-10-16

Revision completa del complemento. Probado en QGIS 3.40.

### Agregado

- **Cambiar servidor** en el menu Web → MapaLab: vuelve a mostrar la direccion sin tocar las
  opciones avanzadas. Al guardarla se descartan el arbol y los iconos del servidor anterior.
- Aviso de **catalogo sin conexion** cuando el servidor no responde y se muestra el ultimo guardado.

### Cambiado

- La red sale del hilo de la interfaz: logos, iconos y el icono de la barra se precargan en la tarea
  del catalogo y la interfaz solo lee la cache; la metadata y la consulta por clic corren en tarea.
- La cache de assets expira a los 7 dias, recuerda los fallos un dia y no sale a otro servidor que el
  configurado (antes caia a los de produccion).
- La cache del catalogo es una por servidor y se escribe de forma atomica.
- La consulta por clic toma el panel solo si la herramienta activa es la mano o identificar; al
  ocultarse devuelve la mano. Elegir una capa del arbol la vuelve a activar.
- El buscador espera 200 ms antes de rehacer el arbol, y el arbol ya no lee `theme.qss` ni recorre
  el proyecto en cada repintado.
- El switch IIEG | INEGI agrega los limites nuevos antes de quitar los otros y deshace lo agregado
  si algo falla.
- En un grupo, la capa que junta varias hojas de una tabla ya no lleva el `nodeId` de la primera.
- `X-Mapalab-Client` lleva la version de `metadata.txt`.

### Corregido

- **La metadata casi no se llenaba**: se leian claves que el backend no publica. Ahora entran
  frecuencia, ultima actualizacion, metodologia, leyenda juridica, fuentes y sus enlaces; los
  derechos mostraban el repr de un diccionario de Python.
- **Descargar otra vez sobrescribia el GeoPackage**, aunque estuviera editado o abierto, y una
  respuesta de error lo truncaba y borraba. Ahora se valida antes de escribir y la segunda descarga
  se guarda como `<nombre>_2.gpkg`. Si GeoServer responde una excepcion, se muestra su texto.
- **Cerrar el panel cancelaba la descarga** sin avisar. Ahora solo se cancela al descargar el
  complemento, y la cancelacion se reporta.
- **La consulta sobre capas cargadas no servia**: QGIS pedia GML 3.1.1, no leia los atributos y
  numeraba todo con id 0, asi que el segundo clic se tomaba por el primero. Ahora todas las
  consultas piden JSON con el filtro y el `ENV` de la capa.
- Las capas deshabilitadas ya no se agregan desde el clic derecho.
- Un grupo cuyo filtro combinado es demasiado largo avisa que trae la tabla completa; ya no deja
  grupos vacios en el proyecto si ninguna capa entra.
- Agregar dos veces la misma capa con el mismo filtro la activa en vez de duplicarla.
- La consulta sin capa elegida ignora los limites si hay capas tematicas visibles.
- Los errores 4xx muestran el inicio de la respuesta del servidor.
- La capa de seleccion acepta `Polygon` y `MultiPolygon` de la misma capa.

---

## [0.14.2] - 2026-09-02

### Cambiado: `make tokens` sigue la nueva ruta del manual de identidad

`scripts/sync-tokens.sh` sigue la ruta nueva de donde se publica el `theme.qss`; el contenido no
cambia.

---

## [0.14.1] - 2026-08-28

### Corregido: el estado «deshabilitada» se lee del arbol, no de la primera letra del nombre

`is_disabled()` daba por deshabilitada a toda capa cuyo `label` empezara con `*`. Desde la 1.146.0
del visor ese asterisco ya no existe: el arbol publica `disabled: true`. El complemento acepta las
dos formas, porque esta instalado en maquinas que no se actualizan a la vez que el servidor y
tiene que funcionar contra cualquiera de las dos versiones.

`clean_label()` se queda como esta: con el arbol nuevo no tiene nada que quitar, y con el viejo
sigue haciendo falta.

---

## [0.14.0] - 2026-08-17

### Cambiado: la simbologia sigue al visor y al catalogo de identidad

Los cuatro glifos de geometria del arbol comparten el naranja `accent-deep`, que se lee del
`theme.qss` que se genera desde el manual de identidad en vez de estar escrito en el codigo, y el
de poligono paso de pentagono a triangulo: el hexagono queda reservado al modo hexbin del visor.

`make tokens` trae ese `theme.qss` cuando la identidad cambia, en lugar de copiarlo a mano.

### Cambiado: una sola limpieza en el panel

Queda «Limpiar seleccionados», que retira las capas de seleccion que deja la consulta por clic.
El «Limpiar» que se llevaba todo se retiro: cada capa ya se quita con su aspa y cada grupo con su
casilla.
