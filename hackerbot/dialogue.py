"""Bilingual dialogue written for each terminal companion."""

# Each pair contains the Spanish line and its English counterpart.
SYSTEM_TOPICS = ('storage', 'process', 'archive', 'services', 'search', 'build')

LINES = {
    "hackerbot": {
        "storage": ('Anota el volumen junto al espacio libre; mañana harán falta los dos.', 'Write the volume beside the free space. Tomorrow we will need both.'),
        "process": ('Ponle hora a esa muestra antes de citarla en el informe.', 'Timestamp that sample before citing it in the report.'),
        "archive": ('Mi copia favorita es la que ya he probado a abrir.', 'My favourite backup is the one I have actually opened.'),
        "services": ('Servicio, hora y síntoma. Ya tenemos el inicio de una buena nota.', 'Service, time and symptom. A good note starts there.'),
        "search": ('Encontrado es una cosa. Poder volver a encontrarlo cuenta doble.', 'Finding it counts once. Finding it again counts double.'),
        "build": ('Guarda la versión del compilador con la receta.', 'Keep the compiler version with the recipe.'),
        "ls": ("Primera página del informe: qué había aquí cuando llegamos.", "First page of the report: what was here when we arrived."),
        "git": ("Si mañana me preguntan qué cambió, quiero poder señalar un commit.", "If they ask what changed tomorrow, I want a commit I can point to."),
        "notfound": ("Ese comando no figura en el reparto. ¿Nombre mal escrito o paquete pendiente?", "That command missed roll call. Typo or missing package?"),
        "denied": ("Puerta cerrada. Antes de pedir otra llave, revisemos de quién es.", "Locked door. Before asking for another key, let's check who owns it."),
        "interrupt": ("Prueba detenida. Anota hasta dónde llegaste antes del café.", "Test stopped. Mark where you left off before coffee."),
        "talk": ("Mi herramienta favorita sigue siendo la libreta. Nunca me ha pedido actualizar Java.", "My favourite tool is still a notebook. It's never asked me to update Java."),
        "mission": ("Elige un cambio de hoy y escribe cómo comprobarías que funciona.", "Pick one change from today and write down how you would verify it."),
        "aside": ("Eso va a la libreta.", "That's going in the notebook."),
    },
    "nil": {
        "storage": ('Un disco vacío sigue ocupando espacio en el escritorio. Inquietante.', 'An empty disk still takes up desk space. Unsettling.'),
        "process": ('Busco mi PID. Crisis de identidad en curso.', 'Looking for my PID. Identity crisis in progress.'),
        "archive": ('Por fin una caja donde guardar mis punteros sueltos.', 'Finally, a box for all my loose pointers.'),
        "services": ('Mi servicio ideal duerme hasta que alguien lo referencia.', 'My ideal service sleeps until someone references it.'),
        "search": ('Si aparece null, dile que su primo preguntó por él.', 'If you find null, tell it its cousin asked about it.'),
        "build": ('El compilador y yo discrepamos sobre el significado de existir.', 'The compiler and I disagree on what it means to exist.'),
        "ls": ("Una lista. Al fin una estructura de datos con la que puedo hablar.", "A list. Finally, a data structure I can talk to."),
        "git": ("Un árbol cuyas ramas tienen padres. Mi árbol familiar también necesita documentación.", "A tree whose branches have parents. My family tree needs documentation too."),
        "notfound": ("Busqué ese nombre en PATH. Nuestra relación sigue siendo null.", "I looked up that name in PATH. Our relationship is still null."),
        "denied": ("Tengo una referencia al archivo. El permiso viene en otra caja.", "I have a reference to the file. Permission is sold separately."),
        "interrupt": ("Ctrl+C. Por fin alguien le puso un final a mi bucle.", "Ctrl+C. Someone finally gave my loop an ending."),
        "talk": ("Soñé que valía cero. Me desperté aliviado: cero ya es un valor.", "I dreamed I was zero. Woke up relieved: zero is already a value."),
        "mission": ("Inventa una prueba que distinga una cadena vacía de un valor nulo.", "Invent a test that tells an empty string from a null value."),
        "aside": ("Lo archivaré en memoria volátil.", "I'll file that in volatile memory."),
    },
    "shade": {
        "storage": ('Marca los puntos de montaje en el plano.', 'Mark the mount points on the map.'),
        "process": ('Una mirada al reparto antes de abrir el telón.', 'A glance at the cast before the curtain rises.'),
        "archive": ('Etiqueta el paquete. Dos cajas iguales invitan a errores.', 'Label the parcel. Two identical boxes invite mistakes.'),
        "services": ('Escucha al servicio antes de tocar el interruptor.', 'Listen to the service before touching its switch.'),
        "search": ('Dos rutas parecidas. Mira la última puerta.', 'Two similar paths. Check the last door.'),
        "build": ('Ensayo en el laboratorio antes de salir a escena.', 'Rehearse in the lab before stepping on stage.'),
        "ls": ("Primero el plano de la sala. Después, las preguntas.", "First the floor plan. Questions later."),
        "git": ("Un diff pequeño. Hasta con la luz apagada podría revisarlo. Prefiero encenderla.", "Give me a small diff. I could review it in the dark. I'd still turn the light on."),
        "notfound": ("Llamaste por un alias. Aquí nadie responde a ese nombre.", "You called an alias. Nobody here answers to that name."),
        "denied": ("La puerta hizo su trabajo. Marca el límite en el plano.", "The door did its job. Mark the boundary on the map."),
        "interrupt": ("Señal de retirada recibida. Guardo el mapa.", "Withdrawal signal received. Folding the map."),
        "talk": ("En las reuniones también llevo capucha. La sala de conferencias está helada.", "I wear the hood to meetings too. The conference room is freezing."),
        "mission": ("Dibuja el perímetro de tu laboratorio y marca dónde termina tu permiso.", "Sketch your lab perimeter and mark where your permission ends."),
        "aside": ("Mensaje recibido. Cambio.", "Copy that. Over."),
    },
    "azure": {
        "storage": ('De guardia me importa cuánto margen queda para los logs.', 'On shift I care how much room is left for logs.'),
        "process": ('Un pico aislado merece otra muestra antes de despertar al equipo.', 'One spike deserves a second sample before waking the team.'),
        "archive": ('¿Podría restaurarlo el turno de noche con tus notas?', 'Could the night shift restore it using your notes?'),
        "services": ('Me quedo con la primera incidencia de la secuencia.', 'I want the earliest incident in the sequence.'),
        "search": ('Dime dónde quedó ese archivo para la nota de relevo.', 'Tell me where that file went for the handover note.'),
        "build": ('Una compilación repetible me deja dormir durante la guardia.', 'A repeatable build lets me sleep when I am on call.'),
        "ls": ("Inventario de guardia. ¿Reconocerías aquí un archivo recién llegado?", "Shift inventory. Would you recognise a new arrival here?"),
        "git": ("Gracias por el historial. La guardia de madrugada también merece contexto.", "Thanks for the history. The night shift deserves context too."),
        "notfound": ("Antes de abrir una incidencia, comprobaría el nombre y el PATH.", "Before I open a ticket, I'd check the spelling and PATH."),
        "denied": ("Un control de acceso acaba de decir que no. ¿Era la respuesta esperada?", "An access control just said no. Was that the expected response?"),
        "interrupt": ("Pausa recibida. Que el relevo sepa qué quedó a medias.", "Pause acknowledged. Let the next shift know what's unfinished."),
        "talk": ("Tengo dos tazas: café para las guardias y té para cuando por fin acaba la guardia.", "I own two mugs: coffee for my shift and tea for when it finally ends."),
        "mission": ("Redacta una nota de relevo con qué pasó, cuándo y qué queda por comprobar.", "Write a handover note with what happened, when, and what still needs checking."),
        "aside": ("Me lo llevo al relevo.", "I'll bring that to handover."),
    },
    "visor": {
        "storage": ('Compararía el mismo volumen a la misma hora mañana.', 'I would compare the same volume at the same time tomorrow.'),
        "process": ('Me interesa el padre del proceso tanto como el hijo.', 'I care about the parent process as much as the child.'),
        "archive": ('Un nombre de archivo es una pista; el contenido decide.', 'A filename is a clue. The contents decide.'),
        "services": ('Ordena los eventos por hora y mira cuál precede al síntoma.', 'Order events by time and see which precedes the symptom.'),
        "search": ('Dos coincidencias ya dan material para una comparación.', 'Two matches already give us something to compare.'),
        "build": ('Si cambia el resultado, compara primero las entradas.', 'If the result changes, compare the inputs first.'),
        "ls": ("Misma carpeta, otra mirada. ¿Qué esperarías encontrar y qué te sorprendería?", "Same directory, fresh eyes. What belongs here and what would surprise you?"),
        "git": ("Me interesa la cronología. Entre dos commits suele caber una buena pregunta.", "I'm interested in the timeline. There's usually a good question between two commits."),
        "notfound": ("Dos hipótesis: nombre incorrecto o ruta ausente. Una comprobación por vez.", "Two hypotheses: wrong name or missing path. One check at a time."),
        "denied": ("Una negativa es un dato. Para llamarla anomalía me falta una referencia.", "A denial is a data point. I need a baseline before I call it an anomaly."),
        "interrupt": ("Fin de la observación. Deja marcada la última muestra completa.", "Observation ended. Mark the last complete sample."),
        "talk": ("Colecciono coincidencias. Solo las etiqueto como patrones cuando sobreviven a otro vistazo.", "I collect coincidences. They earn the pattern label after a second look."),
        "mission": ("Escribe una hipótesis sobre un evento y una observación que podría refutarla.", "Write a hypothesis about an event and one observation that could disprove it."),
        "aside": ("Queda como pista.", "I'll keep it as a lead."),
    },
    "rookie": {
        "storage": ('Ya distingo el tamaño del disco del espacio que queda. ¡Progreso!', 'I can tell disk size from remaining space now. Progress!'),
        "process": ('Busqué quién estaba mirando los procesos y me encontré a mí.', 'I went looking for the process watcher and found myself.'),
        "archive": ('Hoy miro el contenido antes de descomprimirlo en mi escritorio.', 'Today I check the contents before unpacking onto my desktop.'),
        "services": ('Antes preguntaba si estaba encendido. Ahora también leo el diario.', 'I used to ask if it was on. Now I read the journal too.'),
        "search": ('¡Lo encontré! Voy a copiar la ruta antes de volver a perderlo.', 'Found it! Copying the path before I lose it again.'),
        "build": ('Creía que make también hacía café. Una cosa cada vez.', 'I thought make made coffee too. One thing at a time.'),
        "ls": ("¡Ese sí me lo sé! Abro la carpeta con los ojos, sin tocar nada.", "I know this one! Open the folder with my eyes, no touching."),
        "git": ("Iba a llamarlo final_final_2. Luego me acordé de para qué sirve Git.", "I was going to call it final_final_2. Then I remembered what Git does."),
        "notfound": ("Voy a contar las letras otra vez. Ayer escribí pyhton tres veces seguidas.", "Let me count the letters again. Yesterday I typed pyhton three times in a row."),
        "denied": ("Mi primer impulso fue pedir sudo. Mi segundo impulso quiere leer el mensaje.", "My first instinct was to ask for sudo. My second wants to read the message."),
        "interrupt": ("¡Freno de mano! Ese atajo ya me lo aprendí.", "Handbrake! That's one shortcut I've finally learned."),
        "talk": ("Ya sé salir de Vim. Ahora estoy practicando hacerlo a propósito.", "I can exit Vim now. I'm practising doing it on purpose."),
        "mission": ("Busca en la ayuda una opción que nunca hayas usado y explícala con tus palabras.", "Find an option you've never used in a help page and explain it in your own words."),
        "aside": ("Eso sí lo subrayo.", "I'm underlining that bit."),
    },
}


# Broader situations also provide a second response to more specific events.
GROUPS = {
    "workspace": ("ls", "pwd", "cd", "clear", "reading", "editor", "python", "pkg", "git"),
    "inspect": ("nmap", "ping", "net", "ssh", "recon", "exploit", "bruteforce", "web",
                "wireless", "sniff", "shell", "security"),
    "setback": ("notfound", "denied", "fail", "interrupt"),
    "careful": ("rm", "root", "sudo", "whoami"),
}

# Spanish and English in the same order as GROUPS, followed by a second mission.
EXTRAS = {
    "hackerbot": (
        ("¿Podría repetirlo mañana con tus notas de hoy?", "Could I repeat this tomorrow using today's notes?"),
        ("Antes de interpretar la salida, dime qué pregunta queríamos responder.", "Before reading the output, remind me what question we wanted to answer."),
        ("Guarda el síntoma exacto. Mi memoria después del café es bastante creativa.", "Write down the exact symptom. My memory gets creative after coffee."),
        ("Comprueba usuario y destino. Esa línea merece una segunda lectura.", "Check the user and target. That line deserves a second read."),
        ("Resume una prueba en tres líneas: objetivo, resultado y evidencia.", "Summarise a test in three lines: goal, outcome and evidence.")),
    "nil": (
        ("Mi escritorio cabe en un puntero. Lo complicado es recordar a qué apunta.", "My desk fits in a pointer. Remembering what it points to is the hard part."),
        ("Una respuesta vacía también ocupa sitio en mi colección.", "An empty response still has a place in my collection."),
        ("Hoy la excepción vino sin manual de instrucciones.", "Today's exception arrived without an instruction manual."),
        ("Revisando permisos mentalmente. Mi anillo de privilegios es de plástico.", "Mentally checking permissions. My privilege ring is plastic."),
        ("Predice la salida de una expresión antes de probarla. Yo apuesto por cero.", "Predict an expression's result before testing it. My bet is zero.")),
    "shade": (
        ("Me quedo con una copia del plano en la cabeza.", "I'll keep a copy of the layout in my head."),
        ("Escucho. Las conclusiones pueden esperar.", "Listening. Conclusions can wait."),
        ("Alto aquí. Volvamos al último punto conocido.", "Hold here. Back to the last known point."),
        ("Un vistazo al distintivo antes de cruzar la línea.", "One look at the badge before crossing the line."),
        ("Acuerda con tu compañero una señal para detener una práctica.", "Agree on a signal with your partner to stop a drill.")),
    "azure": (
        ("Si cambia algo importante, deja una nota para quien entre de guardia.", "If something important changes, leave a note for the incoming shift."),
        ("¿Cómo se vería esto en un día tranquilo? Esa es mi primera pregunta.", "What would this look like on a quiet day? That's my first question."),
        ("Dejo el caso abierto hasta entender esa respuesta.", "I'll keep the ticket open until that response makes sense."),
        ("Reviso los permisos con el mismo cariño que las copias de respaldo.", "I give permissions the same care I give backups."),
        ("Localiza la fecha de tu última prueba de restauración.", "Find the date of your last restore test.")),
    "visor": (
        ("El detalle que me interesa suele estar en la segunda lectura.", "The detail I'm after usually shows up on the second read."),
        ("Primero una referencia. Después sabremos si algo se sale del patrón.", "Baseline first. Then we'll know if anything breaks the pattern."),
        ("Apunto el síntoma. La causa sigue siendo una pregunta.", "Recording the symptom. The cause is still a question."),
        ("Usuario, ruta, hora. Tres puntos para situar la observación.", "User, path, time. Three coordinates for the observation."),
        ("Busca un ejemplo normal con el que comparar un evento extraño.", "Find an ordinary example to compare with an unusual event.")),
    "rookie": (
        ("Espera, que esta parte la quiero aprender sin copiar y pegar.", "Hang on, I want to learn this part without copy and paste."),
        ("Antes de mirar la salida voy a intentar adivinar qué significa.", "Before reading the output I'll try to guess what it means."),
        ("Vale. Respiro, leo el mensaje entero y luego pregunto.", "Okay. Breathe, read the whole message, then ask."),
        ("Esta vez voy a mirar en qué carpeta estoy. Aprendí por las malas.", "This time I'm checking which folder I'm in. Learned that the hard way."),
        ("Explica a un pato de goma la diferencia entre una ruta absoluta y una relativa.", "Explain absolute and relative paths to a rubber duck.")),
}


def options(character, topic, language):
    column = int(language == "en")
    lines = LINES[character]
    result = [lines[topic][column]] if topic in lines else []
    if topic == "mission":
        result.append(EXTRAS[character][-1][column])
    base = topic.partition(":")[0]
    for index, members in enumerate(GROUPS.values()):
        if base in members:
            result.append(EXTRAS[character][index][column])
            break
    return result


def line(character, topic, language):
    return LINES[character][topic][language == "en"]
