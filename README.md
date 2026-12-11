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

```bash
tar xzf kali-hacker-pet.tar.gz && cd kali-hacker-pet
./install.sh                 # detecta ~/.zshrc y ~/.bashrc
# opciones: --shell zsh|bash|all   --no-rc (no toca tus rc)
exec $SHELL                  # o abre una terminal nueva
```

El instalador: copia el programa a `~/.local/share/hackerbot`, crea `~/.config/hackerbot/config.json`,
hace **backup** de tu rc (`~/.zshrc.hackerbot-backup-<fecha>` y una copia original `~/.zshrc.hackerbot-original`)
y añade **un único bloque** entre `# >>> hackerbot >>>` y `# <<< hackerbot <<<`. Es idempotente.

## Personajes y animaciones

Al abrir la primera terminal con el banner activo, elige del 1 al 6 o pulsa Enter para usar HACKER-BOT. La elección se guarda para las siguientes sesiones. Usa `hackerbot character` para volver al menú o `hackerbot character 3` para cambiar directamente. Cada personaje tiene su propio retrato, título y frases de presentación.

En terminales UTF-8 con 256 colores o truecolor, el banner incluye una breve entrada animada. Puedes desactivarla con `hackerbot animation off` y recuperarla con `hackerbot animation on`. Usa `hackerbot style bubble` para ver el retrato junto a los comentarios.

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

**Frecuencia:** por defecto 35 %. Las herramientas de seguridad (nmap, msfconsole, hydra, sqlmap…) tienen el doble de probabilidad
(`security_boost`). Un `command not found` (127), `Ctrl+C` (130) o `rm -rf /` casi siempre reciben comentario. Nunca repite las últimas frases usadas.

**Frases propias:** `~/.config/hackerbot/phrases.json` → `{"nmap": ["mi frase"], "git": ["otra"]}` (se suman a las integradas; se sanean caracteres de control).

Usa `hackerbot commands` para ver el catálogo o `hackerbot commands storage` para consultar una categoría. Las mascotas también comentan sobre almacenamiento (`df`), procesos (`htop`), archivos comprimidos (`tar`), servicios (`journalctl`), búsquedas (`find`) y compilación (`make`). Puedes escuchar una muestra con `hackerbot say build`.

**Qué reconoce:** `nmap ls cd pwd whoami sudo git python ping ssh clear` + `rm`, lectura (`cat grep…`), red (`curl ip…`), paquetes (`apt pip`), editores,
y ~100 herramientas de ciberseguridad agrupadas en `recon / exploit / bruteforce / web / wireless / sniff / shell / security`.
Entiende `sudo -u x nmap`, `FOO=1 ls`, `/usr/bin/nmap`, `cd x && nmap y`, `curl … | bash`, alias típicos (`ll`, `la`).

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
| Romper comandos / scripts | Solo shells **interactivas con TTY**; se ejecuta *después* del comando (no lo envuelve, no lo ejecuta ni modifica argumentos); `$?` guardado y restaurado; todo error se silencia. |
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
