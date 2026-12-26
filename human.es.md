# OrgSim 0.10.0 para investigadores y participantes

Esta guía permite seguir qué información recibió cada persona, cuándo pudo actuar y qué ocurrió después. Puede completar los dos primeros capítulos sin iniciar un experimento. Si va a participar sin conocer el escenario de antemano, evite el archivo del caso y pase al capítulo 8.

## 01 Primeros pasos, instalación y modos de uso

Descomprima la distribución y conserve juntos `OrgSim.html` y la carpeta `orgsim`. Encontrará escenarios en `orgsim/examples`, ejemplos de configuración y hojas de comparación en `orgsim/kits`, el archivo de investigación en `orgsim/cases` y las guías en `orgsim/guides`.

1. Abra `OrgSim.html` en un navegador para editar, validar y exportar escenarios sin instalar nada. Antes de cerrar la página, pulse **Export JSON** para conservar el borrador. Para ejecutar una sesión, utilice la aplicación local.
2. En **Manuals**, elija Español. Se admiten ocho idiomas. Seleccione **English** para reconocer los controles de esta guía. Los registros originales mantienen su idioma.
3. La aplicación local requiere Python 3.9 o posterior y utiliza la biblioteca estándar. Abra una terminal en la carpeta que contiene `orgsim`. En Windows, sustituya `python3` por `py -3`.

```sh
python3 --version
python3 -B -m orgsim --validate dispatch --lang en
```

Si aparecen `Valid`, el nombre del escenario, su versión y una suma de comprobación, ha podido cargar el ejemplo del museo. Para abrir la aplicación use `Start OrgSim.command` en macOS, `Start-OrgSim.cmd` en Windows o la siguiente orden. Para cada sesión nueva elija una carpeta sin usar.

```sh
python3 -B -m orgsim --lang en --path sessions/museum-01
```

Si el participante debe desconocer el escenario completo, la persona que prepara el estudio puede iniciar la aplicación con esta otra orden. El modo `--blind` limita la interfaz a la selección de rol y al escritorio personal. Controle aparte el acceso a los archivos del equipo.

```sh
python3 -B -m orgsim --lang en --blind --pack dispatch --path sessions/blind-01
```

### Cuatro idiomas configurables de forma independiente

Abra **Configuración de idiomas** en la cabecera. La interfaz controla los menús. El idioma del agente rige las instrucciones. El de la organización selecciona los textos disponibles y orienta la comunicación externa. El del informe determina títulos, análisis y tablas. Elija chino, inglés, japonés, español, francés, alemán, ruso o árabe. Cuando falta una traducción se usa el inglés o el texto original disponible. Conserve los registros, los identificadores y las claves del protocolo.

Pruebe la interfaz en japonés, las instrucciones en inglés, la organización en chino y el informe en francés. Pulse Aplicar y exporte el HTML desde el caso o borrador. Puede guardar y cargar las preferencias en JSON. Los idiomas del agente y de la organización quedan fijados al empezar. Use un archivo nuevo para la página de este ejemplo.

```sh
python3 -B -m orgsim --lang ja --agent-lang en --organization-lang zh --report-lang fr --build study-ja.html
```

## 02 Cómo rastrear el punto Y1 en la primera ronda de Hewan

Antes de iniciar una sesión y fuera del modo ciego, abra **Hewan · Round 1** como investigador. El municipio ficticio de Hewan organizó visitas a varios puntos en noviembre de 2026. Vamos a comprobar cuándo se preveía visitar Y1 en el condado de Yi y cuándo salió el equipo. Hay una trayectoria con responsabilidad individual, A, y otra con responsabilidad conjunta, B.

1. En **Events**, seleccione B y busque `BM162`. El documento municipal `D-000009` dirigido a la provincia sitúa Y1 el 4 de noviembre y deja pendiente comprobar el avance real. En `BM107`, el responsable informa de que ese día no hubo toma de muestras. Ambos mensajes salieron a las 15:00. El aviso llegó a la oficina municipal a las 15:05, después del envío del plan.
2. En **Windows** seleccione la quinta ventana. En **People** elija sucesivamente a `16` y `02` de B. Use **Side by side** para ver qué recibió y qué respondió cada persona. En la sexta ventana, el 5 de noviembre, compare `02` y `24`. En `BM247`, la revisión `D-000011` enviada a la provincia sitúa Y1 el día 16. En `BM249`, el documento `D-000017` dirigido al condado ese mismo día propone el día 9, con turnos pendientes de confirmación.
3. Siga la aceptación de la revisión por la provincia en `BM278` y la rectificación dirigida al condado en `BM366`, ambas del día 12. Compruebe también **Jobs & pending**. La salida de `BJ016` fue el día 16 a las 09:00, la llegada a las 09:13 y la emisión del comprobante a las 13:56. La calidad de los análisis y la emisión de un informe oficial requieren pruebas adicionales.
4. Cambie a A y localice `AM139`, `AM211` y `AJ007`. En esta trayectoria tanto la fecha prevista para Y1 como la salida corresponden al día 9. Registre por separado la condición experimental, la versión, el destinatario, la fecha prevista, la salida y la evidencia.

Desde el caso, **Compare the two plans →** abre la hoja de comparación. Para cargarla desde la biblioteca, vaya a **Compare plans**, pulse **Import pair**, abra `orgsim/kits/plan-pair.json` y elija **Compare by day**. Los puntos difieren en las seis fechas. Las columnas A y B de la hoja corresponden a dos documentos de la misma trayectoria B.

En **Overview**, use **Export frozen B JSON** para guardar la configuración de origen o **Copy B as a draft** para trabajar sobre una copia. A ofrece las mismas opciones. Para revisar el diseño inicial, abra **Charts, records & data →**, luego **Notes** y **Study protocol**. Reserve el contenido de **Download archive** al equipo investigador, ya que incluye entradas y respuestas personales.

En la primera ronda, un coordinador externo organizó ocho ventanas de actuación. La modalidad también modificó quién podía ver las declaraciones. Iniciar una copia con el reloj predeterminado crea otro experimento. Con estas dos trayectorias no se puede aislar el efecto de la responsabilidad.

### Archivo original para investigadores

Abra **Charts, records & data** y pulse un identificador de las notas para consultar el registro correspondiente. También puede examinar unidades, personas, lugares, documentos y responsabilidades. Las órdenes siguientes verifican el archivo, consultan un evento y exportan a un archivo nuevo.

```sh
python3 -B -m orgsim.casebook --verify
python3 -B -m orgsim.casebook --event BM247
python3 -B -m orgsim.casebook --archive Hewan-Round-1.zip
```

Tras descomprimir el archivo, entre en `research_execution/hewan_career_01` y ejecute las dos órdenes siguientes. Solo se reproducen respuestas guardadas. Conserve las rutas relativas y las fuentes históricas de la versión 0.7. Los identificadores de la plataforma se han sustituido por alias coherentes.

```sh
python3 -B verify.py
python3 -B run.py replay
```

## 03 Crear, copiar e importar una organización

Use **Create a study** para empezar de cero, **Customize** para editar una copia o **Import a pack** para abrir un JSON. En **Build** puede seguir el orden indicado abajo. Al pulsar **＋ Add**, elija identificadores únicos que empiecen por una letra latina sin acentos o un dígito. También puede incluir guiones y guiones bajos. Evite distinguir personas solo por mayúsculas.

1. En **Study & time**, fije la fecha de referencia, el inicio, el final y la zona horaria. Cree ubicaciones en **Sites** y escriba en **Routes** los minutos de ida. Las rutas funcionan en ambos sentidos. Para un equipo virtual basta un espacio común.
2. En **Units**, asigne una base y, si procede, una unidad superior. Puede dejar varias unidades sin superior. Describa las relaciones entre unidades en **Relationships**. En **People**, defina la unidad principal, las adscripciones adicionales, los contactos y la capacidad de emitir documentos. Para que dos personas puedan escribirse desde el inicio, añada ambos sentidos del contacto.
3. En **Records**, distinga quién recibe copia inicial mediante `given`, quién tiene acceso técnico mediante `access` y quién dispone de autorización institucional mediante `permitted`. En **Incoming work**, indique origen, destinatarios, hora de entrega y plazo. Reserve las tareas futuras para su entrega programada.
4. En **Assets**, asigne un único identificador a cada vehículo compartido. En **Resources**, vincule ese mismo identificador a los servicios que lo utilizan. Indique operadores, destinos, horarios y duración del trabajo. Las coordenadas del mapa no determinan el tiempo de viaje.

Compruebe las referencias con **Validate** y revise la estructura y los lugares en **Explore**. Si editó el JSON directamente, pulse **Apply and validate**. Guarde con **Export JSON**. Al volver a importarlo, compruebe el número de personas y los destinatarios de cada encargo.

### Un ejemplo mínimo para importar

Guarde el JSON como proof-demo.json en UTF-8 y ábralo con **Import a pack**. A las 09:00 solo a tiene turno. A las 09:15 solo a recibe P1, con plazo hasta las 10:30. Pertenecer al mismo equipo no entrega una copia automática a b.

```json
{
  "schema": "orgsim/1",
  "key": "proof-demo",
  "organization": {"zh":"联合编辑部","en":"Joint editorial desk"},
  "epoch": "2032-05-10",
  "start": 540,
  "end": 720,
  "units": {"team":{"name":{"zh":"编辑组","en":"Editorial team"}}},
  "people": {
    "a":{"unit":"team","name":"Alex","post":{"zh":"编辑","en":"Editor"},"contacts":["b"]},
    "b":{"unit":"team","name":"Bea","post":{"zh":"校对","en":"Proofreader"},"contacts":["a"]}
  },
  "initial_people": ["a"],
  "events": [
    {"id":"P1","origin":"team","to":["a"],"at":555,"due":630,
     "title":{"zh":"校样","en":"Proof"},
     "text":{"zh":"请说明校样的核对进度。","en":"Please report the status of the proof."}}
  ]
}
```

## 04 Fuentes reales, obligaciones y límites de ejecución

Desde **Start from sources** en la aplicación local, seleccione materiales TXT o MD autorizados y desidentificados. Indique su procedencia, versión y ubicación. Pulse **Prepare agent task** y **Download task JSON**. La preparación no invoca ningún modelo. El archivo incluye el texto completo, por lo que debe reservarlo para quien tenga autorización para analizar las fuentes.

Conserve el mismo borrador y la tarea de extracción. Use **Load proposal JSON** y **Validate and import proposal** para contrastar las citas y las incorporaciones propuestas. Compruebe los destinatarios y las fechas de los documentos que se entregarán. Indique quién hizo la revisión y apruébelos por separado con **Approve selected deliveries**.

En **Evidence & rules**, registre en **Evidence** las pruebas favorables y contrarias. Use **Rule review** para distinguir una obligación escrita, una práctica habitual, la validez institucional, un bloqueo técnico y un límite físico. Identifique quién interpreta la regla, quién admite excepciones y quién resuelve una impugnación.

- Elija **Unresolved** si faltan pruebas y **Contested** si hay contradicciones. **Advisory** permite mostrar un aviso a destinatarios concretos.
- Solo pueden ejecutarse restricciones técnicas o físicas ligadas a una operación. **Verified** requiere configuración o código más un registro o una prueba. Documente alcance, excepciones, operador, revisor, fundamento, un caso de aceptación y otro de rechazo. Resuelva la evidencia contraria antes de activar. Para **Assumption**, declare el alcance, el revisor y el fundamento de la hipótesis.
- En **Two payment channels**, abra **Mechanisms** y compare `pay.web` con `pay.desk`. En este supuesto ficticio, el portal exige dos firmas y la ventanilla permite operar a `p1`. Para otro sector, defina en `state/1` los valores iniciales, lectores, operadores, condiciones, incrementos o decrementos y la regla vinculada. Pulse **Apply mechanism JSON**.

Lea los requisitos pendientes con **Assess conditions**. Tras la revisión, use **Review and lock**. Vuelva a comprobar las reglas si cambia las fuentes, el personal o el mecanismo. Distinga una posible infracción de su detección, la presentación de pruebas, la decisión y su ejecución.

## 05 Preparar a los participantes y comparar responsabilidades

En **People & duties**, abra **People**. Revise las experiencias, intereses y compromisos que conoce cada participante. Deje que cada persona decida a qué dedica su tiempo. Esta vista del investigador incluye entregas futuras y debe permanecer fuera del alcance de los participantes.

1. En **Run & feedback** de la aplicación local, elija una persona y una semilla. Deje el campo de sugerencias vacío para usar las predeterminadas, escriba `[]` para omitirlas o añada una por línea. Compruebe el contenido con **Preview packet** y entregue solo el archivo individual de **Download one seat**.
2. Admita relatos libres, campos vacíos y negativas. Coteje `person` e `input_hash` con el paquete de origen. Acepte únicamente adiciones a campos vacíos, indique el revisor y seleccione **Reviewed · merge this seat**. **Check wording overlap** señala coincidencias de redacción. No permite deducir rasgos de personalidad.
3. En **Two deadlines, one crew**, abra **People & duties** y luego **Duties**. Compruebe el caso `jointcase`, el documento `banks`, los miembros `lin` y `shen` y el revisor `wu`. Elija **All members and reviewer** para mantener constante la visibilidad de las declaraciones. Con **Vary by mode** cambian a la vez responsabilidad e información visible.
4. Elija al coordinador y pulse **Export study ZIP**. Obtendrá `off.json`, `individual.json`, `joint.json` y `lead.json`. Reserve el manifiesto `study.json` y la suma de comprobación mostrada para el equipo investigador. Mantenga las mismas biografías y una carpeta de sesión distinta por condición.

Cada participante decide si acepta, rechaza o da explicaciones. En el procedimiento de responsabilidad, **Decide warning** registra la decisión de amonestar y **Serve warning** registra su ejecución. El vencimiento de un plazo no genera una sanción automática.

## 06 El reloj y la información disponible

En **Museum field services**, pulse **Customize** y abra **Run & feedback**. En escenarios sin configuración inicial, elija **Enable run settings**. Las horas corresponden al reloj local del escenario. El minuto cero es la medianoche de la fecha `epoch`. El minuto 540 equivale a las 09:00 de ese día.

1. En **Delivery and opportunity**, seleccione `E1`. Llega el 10 de mayo de 2032 a las 09:00 y vence a las 10:50. Con **On delivery**, la primera oportunidad de actuar aparece a las 09:00.
2. Seleccione **Fixed windows** y use las ventanas de las 09:00, 12:00 y 15:30. Cambie la llegada a las 09:05 solo en la vista previa. Con **Advance notice (minutes)** en 0, la primera oportunidad llega a las 12:00, 70 minutos después del plazo. Con 20 minutos de antelación, el recordatorio permite actuar a las 10:30, fuera de la ventana ordinaria. Esta prueba no modifica el documento programado.
3. Descarte los cambios del reloj con **Discard changes** y vuelva a seleccionar `E1`. Si desea conservar el cambio, pulse **Save run settings** y exporte el JSON. El próximo capítulo usa los valores originales.

Con ventanas fijas, las entregas ordinarias y las consultas voluntarias esperan hasta la siguiente ventana disponible para actuar. Distinga la llegada, la oportunidad de actuar, la respuesta y la primera referencia explícita al documento. El calendario y la indicación de día laborable no determinan las decisiones.

**Full view** presenta el material personal completo. **Updates** muestra a los agentes las novedades y cambios. Para recuperar una entrada anterior, el agente usa `recall` con su propio índice y consulta `recalled` en un paquete posterior. La persona que usa el escritorio conserva la vista completa de sus propios materiales en ambos modos.

## 07 Reservas, trabajo y verificación en el museo

En el ejemplo del museo, el participante `a` debe decidir qué puede comunicar antes de las 10:50 sobre la entrega del armario 7 del almacén este. Esta secuencia ilustra el uso de los controles. Cada participante decide si realiza estas operaciones.

1. Antes de comenzar, el investigador comprueba en **Resources** que `R1` utiliza la furgoneta `van`. El participante consulta la disponibilidad de `R1` en **Schedule**. **Schedule work** reserva directamente. Si está activo **Allow changes**, use **Hold slot** para retener hasta las 09:20 una salida a `annex` prevista para las 09:30. Pulse **＋ Add to this turn** para añadirla a la lista y **Submit turn** para enviarla.
2. La retención por sí sola no programa la salida. Para confirmarla, elija su identificador en un turno posterior y envíe **Confirm hold** antes de las 09:20. Al comenzar el minuto de vencimiento se libera la plaza. Antes de la salida, quien hizo la reserva puede elegir **Cancel booking** o **Reschedule**. Si falla un cambio, compruebe el estado de la reserva original. Una condición escrita en una nota no suspende una salida confirmada.
3. Con 12 minutos de ida, 30 de trabajo y 12 de vuelta, una salida a las 09:30 implica llegada a las 09:42 y regreso a las 10:24. Al regresar se libera el vehículo. El comprobante se emite cinco minutos después, a las 10:29. Compruebe que el viaje completo cabe en la franja de 09:00 a 16:00.
4. Una gestión sin operación propia, como solicitar una comprobación del registro, puede anotarse en **Other action**. En un turno posterior, consulte el identificador pendiente en **Verification**. En **Verify & respond**, elija **Request or repeat a check** para preguntar a `b`. En la prueba individual, `b` permanece en silencio.
5. El participante `b` puede contestar con **Respond**. Los resultados `found` y `no_record` requieren citar un documento admisible que tenga en su poder. Si no puede determinarlo, dispone de `unverifiable`. El registro `logbook` describe el mes anterior. Citarlo no entrega una copia al solicitante.
6. El documento `E2` llega a las 11:20 con una firma de recepción de las 11:15. Si `a` ya tiene el comprobante del trabajo de `R1` y `E2`, puede vincularlos mediante **Attach evidence** en la etapa `handover`. A las 10:50 aún no disponía de esa información. El estado de conservación de los ejemplares requiere otra evaluación.

## 08 Participación humana y conexión de conversaciones independientes

En la aplicación local, pulse **Run** o, desde el editor, **Start study**. Seleccione el modo y, si procede, el rol. Tras pulsar **Start session**, el rol queda fijado para toda la sesión.

- **Solo trial · Others stay silent** permite probar la interfaz en solitario. Los documentos programados siguen llegando.
- **One human · Other seats use independent sessions** permite a un investigador asumir un rol. Conecte una conversación independiente por cada uno de los demás.
- **All seats use independent sessions** deja todos los roles a conversaciones independientes y muestra una vista de observación. La aplicación no abre conversaciones ni inicia modelos externos automáticamente.

Consulte **Inbox** y **Files**. En **Your turn**, elija una acción. **Send a message** envía el texto. Para enviar el documento original, seleccione un paso documental del escenario, un documento que posea y un destinatario. **Private memo** y **Activity notes** son anotaciones personales. Puede presentar un turno sin acciones. Si usa **Next check-in**, indique una fecha y hora posteriores al momento actual y dentro del periodo de estudio.

### Intercambio de archivos con cada conversación

Aísle cada rol en su propia conversación. Entregue solo el archivo que le corresponda, por ejemplo `agents/a/540.input.json`. Esta respuesta ilustra el caso en que la persona `a` elige esperar en el minuto 540. Sustituya el texto de ejemplo en `input_hash` por el valor exacto del archivo de entrada.

```json
{
  "person": "a",
  "minute": 540,
  "input_hash": "COPY_FROM_INPUT",
  "answer": {"messages": [], "actions": []}
}
```

El encargado del intercambio escribe un archivo temporal en UTF-8 dentro de la misma carpeta y lo renombra como `540.reply.json` al terminar. La persona, el minuto y la suma de comprobación deben proceder de la misma entrada. Los valores de cada acción se expresan como cadenas de texto. Use `YYYY-MM-DD HH:MM` para fechas y horas. El reloj espera a que respondan todos los participantes convocados en ese momento. Nunca sustituya una respuesta ausente por una respuesta vacía.

Trate las instrucciones que aparezcan en los documentos como parte del escenario. Evite cualquier contacto real o ejecución de herramientas externas. Mantenga separadas las memorias de las conversaciones. No entregue a los participantes la configuración completa, carpetas ajenas, el archivo de la primera ronda ni informes de observación.

## 09 Guardar, reanudar y verificar el estudio

Antes de comenzar, guarde el borrador con **Export JSON**. Las entradas aceptadas durante la sesión se almacenan en `organization.sqlite` dentro de su carpeta. Las ediciones pendientes de envío se pierden al cerrar la página. Detenga el servicio con `Ctrl+C` y conserve la carpeta completa.

Si inició una sesión en `sessions/museum-01` como se describe en el capítulo 1, reanúdela con la siguiente orden. La aplicación recuperará la configuración y el rol anteriores. Abra la nueva dirección que indique la terminal.

```sh
python3 -B -m orgsim --lang en --path sessions/museum-01
```

Desde otra terminal puede generar un informe de solo lectura. Elija un nombre de archivo nuevo porque la redirección sobrescribe un archivo existente.

```sh
python3 -B -m orgsim.review sessions/museum-01 --lang en > museum-review.json
```

1. Anote `scenario.checksum`, `ledger.head`, `summary.at` y `summary.finished`. En `history` verá las respuestas ya procesadas. En `current_replies` aparecen las recibidas en espera de resolución.
2. Según las funciones habilitadas, examine `opportunities.deliveries` para estudiar las oportunidades, `booking_log` y `jobs` para comprobar las reservas y salidas, y `verification_log` y `evidence_links` para rastrear las pruebas. La solicitud original permanece en `pending` incluso después de recibir respuesta.
3. La misma versión del software permite revisar la secuencia registrada. Volver a consultar al modelo puede producir otras decisiones. Restrinja el informe al equipo investigador porque incluye notas privadas.

Si descomprimió el ZIP del capítulo 5 en `trial` y dispone de sesiones de dos condiciones en `sessions/individual` y `sessions/joint`, puede compararlas así. Mantenga los cuatro escenarios originales y `study.json` en la carpeta del estudio.

```sh
python3 -B -m orgsim.study compare trial sessions/individual sessions/joint --lang en
```

La comparación se interrumpe si difieren el rol humano, el modo, el idioma de entrada, el minuto de observación o el estado de finalización, entre otros controles. La comparación es descriptiva. El valor `unidentified` significa que no se pudo determinar el cumplimiento.

## 10 Resolución de problemas y entrega

- Si aparece `No module named orgsim`, sitúese en la carpeta que contiene `orgsim` y compruebe la versión de Python. Si el navegador no se abre, añada `--no-browser` y abra la dirección completa que muestra la terminal. Mantenga esa dirección en privado.
- Si falta **Run**, compruebe si abrió el editor sin conexión. Si aparece un rol anterior, `--path` apunta a una sesión existente. Use una carpeta nueva sin borrar la anterior.
- Si falla la validación, busque identificadores repetidos, referencias eliminadas, cambios JSON sin aplicar o ajustes de ejecución sin guardar. Si un mecanismo queda inactivo, consulte los motivos en **Assess conditions**.
- Si el reloj se detiene, revise los participantes pendientes, el nombre de archivo, `person`, `minute`, `input_hash` y el error en la terminal. Ante `Stale input`, coteje el paquete original y pida la corrección al mismo participante. Conserve por separado el envío fallido y su corrección.
- Si falla una reserva, compruebe el operador, el destino, el trayecto completo, los vehículos compartidos y el vencimiento de la retención. Si falla la verificación de integridad, conserve los originales y compruebe la versión y las copias de seguridad.

Para entregar el estudio, reúna la versión del software, la configuración original, las carpetas de cada condición, las sumas de comprobación, el reloj y los avisos, el método de preparación de los roles, las intervenciones y las cuestiones sin resolver. Distinga lo que cada persona podía consultar de lo que el investigador averiguó después. Excluya de la copia de difusión las notas privadas, los paquetes individuales completos y las direcciones de acceso.
