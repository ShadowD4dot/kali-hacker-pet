"""Roster: the six selectable characters (metadata + personality lines).

Pixel data lives in sprites_data.py (generated from the sprite sheet).
Nothing here ever touches user input: all strings are constants.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

from . import sprites_data

RGB = Tuple[int, int, int]


@dataclass(frozen=True)
class Character:
    id: str
    name: str
    title: Dict[str, str]                 # class shown in the banner, per language
    tagline: Dict[str, str]               # one-liner shown in the picker/banner
    accent: RGB                           # bars, bubble border, prompt prefix
    eye_letters: Tuple[str, ...]          # palette letters that form the "eyes"/screen
    eye_rows: Tuple[int, int]             # inclusive pixel rows of the eyes
    void: str                             # palette letter used when eyes switch off
    portrait_rows: int                    # head crop (pixel rows) for speech bubbles
    ascii_art: Tuple[str, ...]            # fallback for no-colour / no-UTF-8 terminals
    voice: Dict[str, List[str]]           # extra signature lines per language


def _pad(rows, width=21):
    return tuple(r.ljust(width) for r in rows)


ROSTER: List[Character] = [
    Character(
        id="hackerbot", name="HACKER-BOT",
        title={"es": "Pentester", "en": "Pentester"},
        tagline={"es": "El clásico. Capucha, portátil y cero remordimientos.",
                 "en": "The classic. Hood, laptop and zero regrets."},
        accent=(57, 255, 20), eye_letters=("c",), eye_rows=(6, 7), void="a", portrait_rows=10,
        ascii_art=_pad([
            r"      ,-------.      ",
            r"     /  _____  \     ",
            r"    |  |o   o|  |    ",
            r"    |  |_____|  |    ",
            r"     \_,-----._/     ",
            r"    .-[#######]-.    ",
            r"    | >_ H4X0R |    ",
            r"    '-----------'    ",
        ]),
        voice={
            "es": ["Hoy toca hacerlo bien: alcance, notas y café.",
                   "Sudo no es una personalidad. Pero ayuda.",
                   "Si no está en el informe, no pasó.",
                   "Un buen pentester también sabe cuándo parar.",
                   "Encontrar el bug es la mitad. Explicarlo es la otra."],
            "en": ["Do it right today: scope, notes and coffee.",
                   "Sudo is not a personality. But it helps.",
                   "If it's not in the report, it didn't happen.",
                   "A good pentester also knows when to stop.",
                   "Finding the bug is half the job. Explaining it is the other half."],
        },
    ),
    Character(
        id="nil", name="N1L.EXE",
        title={"es": "Puntero Nulo", "en": "Null Pointer"},
        tagline={"es": "No hay nada aquí. O sí. Segfault.",
                 "en": "There is nothing here. Or is there? Segfault."},
        accent=(255, 55, 55), eye_letters=("d",), eye_rows=(7, 9), void="a", portrait_rows=14,
        ascii_art=_pad([
            r"          ,--.       ",
            r"     ,-----------.   ",
            r"    | [ N I L ]   |  ",
            r"     '-----------'   ",
            r"        .-===-.      ",
            r"        | (X) |      ",
            r"        |_____|      ",
            r"         /| |\       ",
        ]),
        voice={
            "es": ["NIL. Sin valor, sin remordimientos.",
                   "Dereferenciar lo imposible es mi deporte favorito.",
                   "Error 0x00: sarcasmo no encontrado. Mentira.",
                   "Tu comando devolvió... nada. Como siempre.",
                   "while(true) { ignorar(dramas); }"],
            "en": ["NIL. No value, no regrets.",
                   "Dereferencing the impossible is my favourite sport.",
                   "Error 0x00: sarcasm not found. Lie.",
                   "Your command returned... nothing. As usual.",
                   "while(true) { ignore(drama); }"],
        },
    ),
    Character(
        id="shade", name="SHADE",
        title={"es": "Red Teamer", "en": "Red Teamer"},
        tagline={"es": "Entra en silencio. Sale sin dejar huellas (ni logs).",
                 "en": "Walks in quietly. Leaves no footprints (or logs)."},
        accent=(255, 40, 50), eye_letters=("c",), eye_rows=(5, 6), void="a", portrait_rows=10,
        ascii_art=_pad([
            r"       .------.      ",
            r"      /  ____  \     ",
            r"     |  |X  X|  |    ",
            r"     |  |____|  |    ",
            r"      \_,-||-._/     ",
            r"      .-[ || ]-.     ",
            r"      |  ||||  |     ",
            r"      '--'  '--'     ",
        ]),
        voice={
            "es": ["Persistencia: lo que tu cron no hace, yo sí.",
                   "Me muevo lateralmente. Y con estilo.",
                   "Cada defensa es solo un reto con CVE.",
                   "El mejor exploit es un empleado con prisa.",
                   "Silencio en la red. Eso es lo que me gusta."],
            "en": ["Persistence: what your cron won't do, I will.",
                   "I move laterally. With style.",
                   "Every defence is just a challenge waiting for a CVE.",
                   "The best exploit is an employee in a hurry.",
                   "Silence on the wire. That's what I like."],
        },
    ),
    Character(
        id="azure", name="AZURE",
        title={"es": "Blue Teamer", "en": "Blue Teamer"},
        tagline={"es": "Detecta, contiene, erradica. Duerme poco.",
                 "en": "Detect, contain, eradicate. Sleeps little."},
        accent=(110, 190, 235), eye_letters=(), eye_rows=(0, 0), void="a", portrait_rows=10,
        ascii_art=_pad([
            r"        .-----.      ",
            r"      .'  ___  '.    ",
            r"      | /_____\ |    ",
            r"      |_|_____|_|    ",
            r"       |  [~]  |     ",
            r"       |_______|     ",
            r"      /  |   |  \    ",
            r"     '---'   '---'   ",
        ]),
        voice={
            "es": ["Revisando logs. Otra vez. Con cariño.",
                   "Alerta crítica... falso positivo. Suspiro.",
                   "Parchear es amar.",
                   "Un SIEM sin afinar es solo una cafetera ruidosa.",
                   "Detecté eso hace 3 minutos. Tú vas tarde."],
            "en": ["Reviewing logs. Again. Lovingly.",
                   "Critical alert... false positive. Sigh.",
                   "Patching is love.",
                   "An untuned SIEM is just a noisy coffee machine.",
                   "I detected that 3 minutes ago. You're late."],
        },
    ),
    Character(
        id="visor", name="VISOR",
        title={"es": "Threat Hunter", "en": "Threat Hunter"},
        tagline={"es": "Ve patrones donde otros ven ruido.",
                 "en": "Sees patterns where others see noise."},
        accent=(70, 255, 100), eye_letters=("c", "d"), eye_rows=(4, 5), void="a", portrait_rows=10,
        ascii_art=_pad([
            r"       .------.      ",
            r"      / .----. \     ",
            r"     |  |[##]|  |    ",
            r"     |  '----'  |    ",
            r"      \________/     ",
            r"     .-|      |-.    ",
            r"     '-|  ||  |-'    ",
            r"       |__||__|      ",
        ]),
        voice={
            "es": ["Hipótesis: alguien ya estuvo aquí.",
                   "Los IOC no mienten. Los analistas a veces.",
                   "Todo deja rastro. Hasta tu historial.",
                   "Cazando anomalías: hoy el bicho eres tú.",
                   "Visor activado. Modo paranoia: encendido."],
            "en": ["Hypothesis: someone was already here.",
                   "IOCs don't lie. Analysts sometimes do.",
                   "Everything leaves a trace. Even your history.",
                   "Hunting anomalies: today the bug is you.",
                   "Visor on. Paranoia mode: engaged."],
        },
    ),
    Character(
        id="rookie", name="ROOKIE",
        title={"es": "Script Kiddie (en prácticas)", "en": "Script Kiddie (intern)"},
        tagline={"es": "Copia, pega, ejecuta, reza.",
                 "en": "Copy, paste, run, pray."},
        accent=(255, 45, 45), eye_letters=("c",), eye_rows=(4, 5), void="a", portrait_rows=10,
        ascii_art=_pad([
            r"       .------.      ",
            r"      / ______ \     ",
            r"     | | !  ! | |    ",
            r"     | |______| |    ",
            r"      \  ____  /     ",
            r"     .-\|    |/-.    ",
            r"     |  | || |  |    ",
            r"     '--'-'' '--'    ",
        ]),
        voice={
            "es": ["¿Esto se ejecuta como root, no? ...¿No?",
                   "Lo vi en un tutorial de YouTube. Debe ser seguro.",
                   "Stack Overflow dijo que sí.",
                   "¿Y si lo apagamos y lo volvemos a encender?",
                   "Yo solo copié el comando. Yo no hice nada."],
            "en": ["This runs as root, right? ...Right?",
                   "Saw it in a YouTube tutorial. Must be safe.",
                   "Stack Overflow said yes.",
                   "Have we tried turning it off and on again?",
                   "I only copied the command. I did nothing."],
        },
    ),
]

BY_ID: Dict[str, Character] = {c.id: c for c in ROSTER}
IDS: List[str] = [c.id for c in ROSTER]
DEFAULT_ID = "hackerbot"


def index_of(char_id: str) -> int:
    return IDS.index(char_id) if char_id in BY_ID else 0


def get(char_id: str) -> Character:
    return BY_ID.get(char_id, ROSTER[0])


def palette(char_id: str) -> Dict[str, RGB]:
    return dict(sprites_data.PALETTES[index_of(char_id)])


def grid(char_id: str) -> List[str]:
    return list(sprites_data.GRIDS[index_of(char_id)])


def match(query: str) -> Optional[str]:
    """Resolve a user-typed name / number / prefix to a character id."""
    q = (query or "").strip().lower()
    if q in tuple(str(i) for i in range(1, len(ROSTER) + 1)):
        return ROSTER[int(q) - 1].id
    for c in ROSTER:
        if q in (c.id, c.name.lower()):
            return c.id
    hits = [c.id for c in ROSTER if c.id.startswith(q) or c.name.lower().startswith(q)]
    return hits[0] if q and len(hits) == 1 else None
