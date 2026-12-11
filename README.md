# 🕹️ KALI HACKER PET — HACKER-BOT

Mascota de terminal en **pixel art** (RPG 2D retro, verde neón / negro / gris) para Kali Linux.
Aparece al abrir una terminal y comenta tus comandos con humor sarcástico. Python (solo librería estándar) + hooks seguros para **Zsh** (shell por defecto de Kali) y **Bash**.

## Galería de mascotas

### HACKER-BOT

Pentester metódico y sarcástico. Antes de probar algo, delimita el alcance y abre la libreta.

![HACKER-BOT en la terminal con sus barras y su diálogo](assets/hacker-bot.png)

### N1L.EXE

Un puntero nulo con humor seco. Interpreta el mundo en referencias, excepciones y valores que faltan.

![N1L.EXE en la terminal con sus barras y su diálogo](assets/nil.png)

### SHADE

Especialista del equipo rojo. Habla poco, estudia el terreno y siempre tiene presente dónde termina el ejercicio.

![SHADE en la terminal con sus barras y su diálogo](assets/shade.png)

### AZURE

Analista del equipo azul. Cuida los registros, cuestiona las alertas y deja buenas notas para el relevo.

![AZURE en la terminal con sus barras y su diálogo](assets/azure.png)

### VISOR

Cazador de amenazas paciente. Formula hipótesis y busca una segunda observación antes de llamar anomalía a una pista.

![VISOR en la terminal con sus barras y su diálogo](assets/visor.png)

### ROOKIE

Aprendiz entusiasta. Admite sus metidas de pata y convierte cada error de terminal en una pregunta nueva.

![ROOKIE en la terminal con sus barras y su diálogo](assets/rookie.png)

## Instalación (sin root)

Desde Kali, clona el repositorio con una cuenta que tenga acceso y ejecuta el instalador con tu usuario habitual.

```bash
git clone https://github.com/ShadowD4dot/kali-hacker-pet.git
cd kali-hacker-pet
bash install.sh
```

Si tienes el archivo `kali-hacker-pet.zip` distribuido con el proyecto, extráelo con `unzip kali-hacker-pet.zip`, entra en `kali-hacker-pet` y ejecuta `bash install.sh`. Si descargaste el ZIP desde GitHub, entra en la carpeta extraída que contiene `install.sh`.

El instalador copia el programa a `~/.local/share/hackerbot`, guarda una copia de los archivos de inicio de shell que modifica y crea la configuración si hace falta. Abre una terminal nueva para elegir tu mascota. Puedes limitar la instalación a Zsh con `bash install.sh --shell zsh` o a Bash con `bash install.sh --shell bash`.

Para actualizar una instalación hecha desde Git, ejecuta estos comandos dentro del clon y abre otra terminal.

```bash
git pull --ff-only
bash install.sh
```

## Personajes y animaciones

Al abrir la primera terminal con el banner activo, elige del 1 al 6 o pulsa Enter para usar HACKER-BOT. La elección se guarda para las siguientes sesiones. Usa `hackerbot character` para volver al menú o `hackerbot character 3` para cambiar directamente. Cada personaje tiene su propio retrato, título y frases de presentación.

En terminales UTF-8 con 256 colores o truecolor, el banner incluye una breve entrada animada. Puedes desactivarla con `hackerbot animation off` y recuperarla con `hackerbot animation on`. Usa `hackerbot style bubble` para ver el retrato junto a los comentarios.

Al escribir `clear` en una terminal con la mascota activa, el personaje vuelve a aparecer antes del siguiente prompt.

### Diálogos de la mascota

La mascota elegida comenta según su personalidad, el comando y su resultado. Por ejemplo, ante un comando desconocido, VISOR propone dos hipótesis y ROOKIE recuerda cómo escribió mal `python`. Las frases propias de `phrases.json` también participan.

- `hackerbot talk` inicia una charla breve con tu mascota.
- `hackerbot mission` propone un reto de su especialidad para hacer por tu cuenta.
- `hackerbot say notfound` permite escuchar cómo reacciona sin provocar el error. Prueba también `git`, `denied` o `interrupt`.

## Uso

| Comando | Efecto |
|---|---|
| `hackerbot off` / `on` | Desactivar / activar (persistente, todas las shells al instante) |
| `hackerbot freq 50` | % de probabilidad de comentario por comando (0–100) o `off\|low\|normal\|high\|always` |
| `hackerbot style bubble` | Mini sprite + bocadillo (`line` = una línea, por defecto) |
| `hackerbot lang en` | Idioma de frases (`es` / `en`) |
| `hackerbot color truecolor` | Forzar `auto\|truecolor\|256\|ansi\|none` |
| `hackerbot banner [on\|off]` | Mostrar ahora / activar-desactivar el banner de inicio |
| `hackerbot say nmap` | Previsualizar frases de una categoría |
| `hackerbot status`, `doctor`, `config`, `reset` | Estado, diagnóstico, config, valores por defecto |

Desactivar solo en la sesión actual: `export HACKERBOT_DISABLE=1`.

La frecuencia base es del 35 %. La categoría y el resultado del comando ajustan la probabilidad de recibir un comentario. Con `hackerbot freq 0` se silencian los comentarios automáticos. Puedes seguir consultando frases con `hackerbot say`.

**Frases propias:** `~/.config/hackerbot/phrases.json` → `{"nmap": ["mi frase"], "git": ["otra"]}` (se suman a las integradas; se sanean caracteres de control).

## Comandos reconocidos

El catálogo incluye **295 nombres de comandos y alias en 30 categorías**. Consulta la lista con `hackerbot commands` o filtra por categoría con `hackerbot commands process`. Para escuchar un diálogo sin ejecutar la herramienta, usa `hackerbot say process`.

La última ampliación incorpora **57 comandos y 48 frases en español**, también disponibles en inglés. Cada mascota tiene una respuesta propia para cada una de estas seis categorías.

| Tarea | Categoría | Comandos que reconoce |
|---|---|---|
| Almacenamiento | `storage` | `df`, `du`, `lsblk`, `blkid`, `findmnt`, `mountpoint`, `ncdu`, `smartctl`, `lsscsi` |
| Procesos | `process` | `ps`, `top`, `htop`, `btop`, `pstree`, `pgrep`, `pidof`, `uptime`, `free`, `vmstat` |
| Archivos comprimidos | `archive` | `tar`, `gzip`, `gunzip`, `zip`, `unzip`, `xz`, `unxz`, `bzip2`, `bunzip2`, `zstd` |
| Servicios y registros | `services` | `systemctl`, `journalctl`, `service`, `timedatectl`, `hostnamectl`, `loginctl`, `systemd-analyze`, `dmesg` |
| Búsqueda y rutas | `search` | `find`, `fd`, `fdfind`, `locate`, `plocate`, `whereis`, `which`, `realpath`, `readlink`, `stat` |
| Compilación y pruebas | `build` | `make`, `cmake`, `ninja`, `gcc`, `g++`, `clang`, `clang++`, `javac`, `meson`, `ctest` |

El catálogo también cubre navegación, Git, Python, paquetes, editores, redes y herramientas de seguridad. Reconoce formas habituales como `/usr/bin/git status`, `sudo systemctl status` y `ll`.

## Diseño visual

- **Terminal con truecolor/256 + UTF-8:** sprite pixel art real (16×20 px) dibujado con medios bloques `▀▄` (2 píxeles por celda).
- **Resto (TERM=linux, SSH sin color, `NO_COLOR`, sin UTF-8):** arte ASCII.
- Para redibujar el personaje edita las cuadrículas de letras en `hackerbot/sprites_data.py` (paleta en el mismo archivo).

## Seguridad y privacidad (mini threat model)

| Activo / amenaza | Control |
|---|---|
| Contraseñas, tokens, hosts en argumentos | El evento (`classify.py`) solo contiene categorías/etiquetas **constantes**; ningún token del usuario se copia ni se imprime. Flags comparados con listas fijas, valores tras `=` ignorados. Comandos desconocidos nunca se nombran. |
| Exposición vía `ps` / `/proc` | La línea viaja por **stdin** (pipe), jamás por argv. |
| Recolección / red | Cero imports de red, cero logs. El único estado en disco son ids de frases (`recent.json`, 0600), sin comandos. |
| Romper comandos / scripts | Solo shells **interactivas con TTY**; la reacción se calcula después del comando. Para redibujar el personaje, la integración llama a `clear` con sus argumentos originales; `$?` guardado y restaurado; todo error se silencia. |
| Inyección de escapes de terminal | Frases y config sanitizadas (control chars, bidi); config limitada a 64 KB y propiedad del usuario. |
| Hijacking de Python | `python3 -S -E -s` ruta absoluta `/usr/bin/python3`; ignora `PYTHON*`, site-packages de usuario y el CWD. |
| Comandos con espacio inicial / ignorados por HISTCONTROL | Bash no reacciona (no aparecen en el historial). |

Límites conocidos: en Zsh, si otro hook `precmd` (p. ej. el `precmd()` del `.zshrc` de Kali) corre antes, `$?` puede llegar alterado; entonces solo se confía en 126/127/130.

## Restaurar tu configuración de shell

Opción A (recomendada): `./uninstall.sh` — borra solo el bloque marcado y el programa; conserva tu config (`--purge` también la borra).

Opción B (manual): elimina las líneas entre `# >>> hackerbot >>>` y `# <<< hackerbot <<<` de `~/.zshrc` / `~/.bashrc`.

Opción C (volver exactamente al estado previo):
```bash
ls ~/.zshrc.hackerbot-*                      # backups disponibles
cp ~/.zshrc.hackerbot-original ~/.zshrc      # estado antes de la 1ª instalación
# (usa ~/.zshrc.hackerbot-backup-<fecha> si quieres el de una instalación concreta)
```
Si algo va mal y no abre la shell: `zsh -f` / `bash --norc` y restaura con `cp`. Los backups nunca se borran automáticamente.

## Pruebas

```bash
python3 -m unittest discover -s tests -v   # unitarias + shells reales (bash/zsh vía pty)
```

## Solución de problemas

- No aparece nada: `hackerbot status` (¿ON?), `hackerbot freq always`, `hackerbot doctor`.
- Colores raros: `hackerbot color 256` o `hackerbot color none`.
- Depurar: `HACKERBOT_DEBUG=1 hackerbot say nmap`.
- Estructura: `hackerbot/` (classify, brain, render, sprites, config, term, lang/) · `shell/` (hooks) · `tests/`.
