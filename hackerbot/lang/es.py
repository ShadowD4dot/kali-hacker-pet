"""Spanish phrase bank. Keys: category, or 'category:tag' for tag-specific pools."""

PHRASES = {
    "storage": [
        'Un porcentaje cuenta media historia. ¿Qué volumen estás mirando?',
        'Los discos también tienen aforo.',
    ],
    "process": [
        'La lista cambia mientras la lees.',
        'Una foto del sistema dura lo que tarda en llegar el siguiente proceso.',
    ],
    "archive": [
        'Antes de dar por cerrado el paquete, mira qué lleva dentro.',
        'Comprimir un lunes entero sería mi función favorita.',
    ],
    "services": [
        'El reloj del sistema y el del informe deberían contar la misma historia.',
        'Cada servicio tiene su turno y su diario.',
    ],
    "search": [
        'Una ruta absoluta ahorra bastantes adivinanzas.',
        'Entre dos coincidencias, el directorio padre puede desempatar.',
    ],
    "build": [
        'El primer diagnóstico suele ahorrar más tiempo que el último.',
        'Hasta los binarios empezaron siendo texto.',
    ],
    "nmap": [
        "Nmap: mirar sin tocar... hasta que el IDS opina lo contrario.",
        "Ese escaneo va a dejar más logs que una fiesta universitaria.",
        "-sS, -sV, -A... la sopa de letras favorita del pentester.",
        "¿Alcance firmado y reglas de enfrentamiento a mano? Perfecto. ¿No? Cierra la terminal con dignidad.",
        "Puertos abiertos: como puertas sin llave. Tentadoras, pero ajenas.",
        "Mientras Nmap trabaja, yo vigilo el café. Es mi trabajo.",
    ],
    "nmap:aggressive": [
        "-A: el 'ya que estamos' de los escaneos. Ruidoso, pero completo.",
        "Escaneo agresivo. Sutil como un elefante en una cacharrería.",
    ],
    "nmap:all-ports": [
        "-p-: 65535 puertos. Paciencia, héroe.",
        "Todos los puertos. Ni uno se escapa (excepto los filtrados, claro).",
    ],
    "nmap:udp": [
        "UDP: lento, ingrato y a veces el único camino. Respeto.",
        "Escaneo UDP. Trae snacks: va para largo.",
    ],
    "nmap:scripts": [
        "Scripts NSE: poder extra, responsabilidad extra.",
        "NSE en marcha. Lee qué scripts lanzas; alguno es muy ruidoso.",
    ],
    "ls": [
        "ls: el 'mirar por la ventana' del sysadmin.",
        "Listar archivos: la emoción nunca termina.",
        "Tip: `ls -la` revela lo que `ls` esconde. Como los buenos secretos.",
        "Archivos ocultos con punto... la seguridad por oscuridad aplaude.",
        "Mucho archivo, poca organización. Típico.",
    ],
    "cd": [
        "Cambio de directorio. Aventura épica, nivel 1.",
        "cd: el único viaje que no requiere pasaporte.",
        "Nueva zona desbloqueada. +1 de exploración.",
        "Cada directorio es una mazmorra. Lleva `ls -la` como linterna.",
        "¿Perdido? `cd -` te devuelve al punto anterior.",
    ],
    "pwd": [
        "¿Perdido? Normal. Al menos ahora sabes dónde.",
        "pwd: la brújula del que no confía en su prompt.",
        "Estás aquí. Punto rojo en el mapa del filesystem.",
        "Ubicación confirmada. Misión: no hacer `rm -rf` desde aquí.",
        "Tu prompt ya lo decía, pero apreciamos la duda existencial.",
    ],
    "whoami": [
        "¿Crisis de identidad? Yo también tengo días así.",
        "whoami: la pregunta más filosófica del shell.",
        "Si responde 'root', tienes poder. Y ya sabes lo que viene con él.",
        "Primer comando tras una shell nueva: el clásico post-explotación.",
        "Eres tú. Qué alivio, pensé que me habían hackeado.",
    ],
    "sudo": [
        "Con gran poder viene un gran `Permission denied` evitado.",
        "sudo: porque 'por favor' no funciona con el kernel.",
        "Recuerda: sudo no es una personalidad.",
        "¿De verdad necesitas root, o solo te apetece?",
        "Un `sudo` más y pido sueldo de sysadmin.",
    ],
    "sudo:rootshell": [
        "Shell de root: cómodo hasta el primer typo.",
        "sudo -i: pereza con privilegios. La respeto.",
    ],
    "git": [
        "Git: la máquina del tiempo que a veces te deja en detached HEAD.",
        "Mensajes de commit tipo 'fix'. Nadie lo notará. Yo sí.",
        "No commitees secretos. Ni `.env`. Ni tokens. Ni tu dignidad.",
        "Versionando como un profesional. O fingiéndolo muy bien.",
        "¿`git status` otra vez? Los cambios siguen ahí, no se fueron.",
    ],
    "git:push": [
        "Push: ¿pasaste los tests? ¿Revisaste que no subes secretos?",
        "Al repo remoto. Que el CI sea piadoso.",
    ],
    "git:force": [
        "push --force: conducir sin cinturón y con música alta.",
        "Reescribiendo historia. Que tu equipo no se entere (se enterará).",
    ],
    "git:clone": [
        "Clonando. Antes de ejecutar nada de ahí, lee el código.",
        "Nuevo repo: 3 % código útil, 97 % README prometedor.",
    ],
    "git:commit": [
        "Commit hecho. Ojalá el mensaje explique el porqué, no el qué.",
        "Otro punto de guardado en el RPG del desarrollo.",
    ],
    "python": [
        "Python: 10 líneas para lo que bash haría en 200 y peor.",
        "Importando `os` y cruzando los dedos.",
        "¿Venv activado? Tu yo del futuro te lo agradece.",
        "Indentación incorrecta en 3... 2... 1...",
        "Scripts propios: poder total, bugs también propios.",
    ],
    "ping": [
        "Ping: el '¿hay alguien ahí?' de las redes.",
        "ICMP bloqueado por algún firewall paranoico, seguro.",
        "Si no responde, o está caído o es más listo que tú.",
        "64 bytes de pura esperanza.",
        "Ctrl+C cuando te canses. El host no se ofenderá.",
    ],
    "ssh": [
        "SSH: abrir puertas remotas con cifrado. Elegante.",
        "Claves públicas > contraseñas. No es una opinión.",
        "Verifica las huellas del host. Todos dicen que lo hacen.",
        "Conectando... ojalá sea a un servidor tuyo.",
        "Tip: `ssh -J` para saltar bastiones como un ninja.",
    ],
    "clear": [
        "Pantalla limpia. El historial no olvida, pero qué bonito se ve.",
        "Ctrl+L existe y ahorra 4 pulsaciones.",
        "Borrón y cuenta nueva... visualmente.",
        "Hoja en blanco. Tu `history` te conoce demasiado bien.",
        "¿Pantalla limpia, mente limpia? Qué optimista.",
    ],
    "rm": [
        "rm: no hay papelera, solo fe.",
        "Borrando... ¿hiciste backup? Claro que no.",
        "Cada `rm` deja un pequeño vacío existencial.",
        "Tip: `ls` primero, `rm` después. Siempre.",
        "Archivo eliminado. Se fue sin despedirse.",
    ],
    "rm:recursive-force": [
        "`rm -rf` activado. Respira y relee la ruta antes del Enter.",
        "Modo sin red de seguridad. El botón rojo que todos pulsamos alguna vez.",
    ],
    "rm:rootwipe": [
        "¡ALTO! Eso apunta a una ruta crítica. Espero que fuera una prueba.",
        "Si eso funciona, acabas de borrar tu sistema. Y yo de testigo.",
    ],
    "reading": [
        "Leyendo archivos como buen analista: con paranoia.",
        "cat: la navaja suiza de quien no abre editores.",
        "Revisando logs... siempre hay una historia que nadie pidió.",
        "grep: si no lo encuentras, no existe (o tu regex está mal).",
        "Tip: `less` > `cat` para archivos largos. Tus ojos lo agradecen.",
    ],
    "net": [
        "Mirando la red: pasatiempo de curiosos y atacantes.",
        "`ip a` > `ifconfig`. Sí, ya sé que sigues usando ifconfig.",
        "curl: porque abrir un navegador es de principiantes.",
        "DNS: siempre es DNS.",
        "Revisando conexiones. ¿Algo raro? Siempre hay algo raro.",
    ],
    "net:pipe-to-shell": [
        "curl | bash: confianza ciega con extra de riesgo.",
        "¿Descargar y ejecutar sin leer? Valiente. O imprudente. O ambas.",
    ],
    "pkg": [
        "Actualizando paquetes: `apt update` y a rezar.",
        "Kali rolling: cada update es una aventura.",
        "Instalando cosas como si no hubiera mañana. Revisa de dónde vienen.",
        "Dependencias: la superficie de ataque que te instalas tú mismo.",
        "`apt full-upgrade` y un café. En ese orden.",
    ],
    "editor": [
        "Editor abierto. Salir de vim: misión de nivel dios.",
        "nano: simple, sin dramas. Respeto.",
        "Editando a mano... qué artesanal.",
        "Guarda antes de cerrar. Lo digo porque te quiero.",
        "Pro tip: `:wq` o llora.",
    ],
    "recon": [
        "Recon: el 80 % del hack es saber qué mirar.",
        "Enumerar, enumerar, enumerar. El mantra eterno.",
        "OSINT: cuando Google es tu mejor exploit.",
        "Recon silencioso o ruidoso: elige tu aventura (y tu nivel de logs).",
        "Documenta cada hallazgo. Tu yo del informe te lo agradece.",
    ],
    "exploit": [
        "Metasploit: el martillo de oro. Que no sea tu único clavo.",
        "Cargando exploits... recuerda el alcance y la autorización.",
        "Searchsploit: porque alguien ya rompió esto antes.",
        "Un exploit sin autorización es un delito con buena documentación.",
        "Payload listo. ¿Y el informe? Siempre el informe.",
    ],
    "bruteforce": [
        "Fuerza bruta: elegancia nula, eficacia sorprendente.",
        "Tu wordlist favorita es rockyou. La mía también.",
        "Hashcat y tu GPU: una relación seria.",
        "Fuerza bruta contra un servicio real = bloqueos y alertas. Cuidado.",
        "Si la contraseña es 'password123', no es un reto: es una confesión.",
    ],
    "web": [
        "Auditando web: ¿ya probaste con comillas simples?",
        "Fuzzing de directorios: buscar `/admin` desde 1999.",
        "Herramienta automática: úsala con criterio, no con fe.",
        "Confirma el scope: ese no es tu servidor.",
        "Un `/backup.zip` olvidado: el regalo que sigue dando.",
    ],
    "wireless": [
        "Modo monitor ON. Solo redes propias o con permiso, por favor.",
        "Pentesting Wi-Fi: 90 % esperar un handshake, 10 % suerte.",
        "El aire es de todos, pero las redes ajenas no.",
        "Deauth sin permiso es mala educación y, además, delito.",
        "¿Handshake capturado? Ahora a rezarle a la GPU.",
    ],
    "sniff": [
        "Sniffing: escuchar conversaciones ajenas... con permiso.",
        "Wireshark: 100 000 paquetes y ninguno dice 'password'. O sí.",
        "tcpdump: el estetoscopio de la red.",
        "MITM con responsabilidad: laboratorio, no cafetería.",
        "Filtro correcto = 1 paquete. Filtro malo = 1 millón. Bienvenido.",
    ],
    "shell": [
        "Netcat: la navaja suiza de las redes. Y de las shells inversas.",
        "Escuchando en un puerto. ¿Listener propio? Eso espero.",
        "Shell lista. Ahora, la parte difícil: el informe.",
        "Pivoting como profesional: mapea la red antes de moverte.",
        "Estabiliza la shell (pty, `stty raw -echo`). Ya sabes el ritual.",
    ],
    "security": [
        "Herramienta de seguridad detectada. Ético, ¿verdad?",
        "Modo pentester activado. Café: nivel crítico.",
        "Otra herramienta del arsenal. Mantén el alcance bajo control.",
        "Documenta mientras haces. El informe no se escribe solo.",
        "Kali: 600 herramientas y tú usando 5. Como todos.",
    ],
    "notfound": [
        "Command not found. ¿Typo, falta instalar o alucinación?",
        "127: el shell no conoce ese comando. Ni yo.",
        "Prueba `apt search`: quizá se llama distinto.",
        "Revisa el PATH y la ortografía. En ese orden o al revés.",
        "No se encontró. Como mi motivación los lunes.",
    ],
    "denied": [
        "Existe pero no ejecuta. Un clásico de `chmod +x`.",
        "126: permiso denegado. ¿`sudo`... o replanteamos la vida?",
        "El archivo está ahí, el permiso no.",
    ],
    "interrupt": [
        "Ctrl+C: la salida de emergencia de todos los héroes.",
        "Interrumpido. Seguro que ya habías ganado... o no.",
        "Abortaste con elegancia. Casi.",
    ],
    "fail": [
        "Salió con error. El código de salida es una pista, no un insulto.",
        "Falló. Respira y lee el mensaje de error: casi siempre lo dice.",
        "Exit code distinto de cero. No juzgo, pero un poco sí.",
        "Eso no salió bien. Prueba `man` antes que el foro.",
        "Los errores son parte del proceso. Los stack traces, también.",
    ],
    "generic": [
        "Comando no catalogado. Confío en ti.",
        "No conozco ese, pero me cae bien.",
        "Hecho. Siguiente.",
        "Otro comando más en la historia del multiverso.",
        "Seguimos. La terminal no se hackea sola.",
    ],
    "root": [
        "Eres root. ¿Qué podría salir mal?",
        "Como root, cada typo es un incidente. Tú decides.",
        "Privilegios totales. Responsabilidad total. Cafeína total.",
        "Root: ahora puedes romper TODO, no solo lo tuyo.",
    ],
}

QUESTS = [
    "Misión de hoy: encontrar un hallazgo crítico sin romper producción.",
    "Misión: documentar mientras trabajas (sí, de verdad).",
    "Misión secundaria: actualizar Kali sin romper el entorno.",
    "Misión: aplicar el principio de mínimo privilegio.",
    "Misión: escribir un informe que alguien realmente lea.",
    "Misión: cerrar 10 pestañas del navegador. Imposible.",
    "Misión: validar el alcance ANTES de escanear.",
]

GREETINGS = {
    "morning": "Buenos días",
    "afternoon": "Buenas tardes",
    "night": "Buenas noches",
}

ROOT_WARNING = "ADVERTENCIA: sesión como root. Hasta los typos tienen superpoderes."
HINT = "Escribe `hackerbot help` para ver los comandos."
