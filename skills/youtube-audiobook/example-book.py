"""Example book script for audiobook.py: an original short story, read by two voices.

Cues, in order, per part:
    ("say", text)              a narration line, read by the current voice
    ("say", text, voice_id)    one line in another voice, e.g. an accented character quote
    ("join", text)             follows the line before it with almost no gap (a quote mid-sentence)
    ("voice", name)            hand the narration to VOICES[name]
    ("pause", seconds)         silence after the last line
    ("sfx", name)              a sound effect from SFX: a "bed" fades up under the end of the
                               line before it, a "hit" plays straight after it
    ("music", key)             a song plays alone for MUSIC[key][1] s, then fades over
                               MUSIC[key][2] s under the next lines
    ("bgm", key) ... ("bgm_end", key)
                               a song plays quietly under everything in between, fading out
                               over MUSIC[key][2] s
Songs are WORKDIR/music/<key>.mp3, already cut to the point they should start.

Replace the voice ids below with ids from `audiobook.py voices`.
"""

TITLE = "The Lighthouse Fox"
VOICE = "REPLACE_WITH_VOICE_ID_A"  # the narrator until a ("voice", ...) cue
VOICES = {"a": "REPLACE_WITH_VOICE_ID_A", "b": "REPLACE_WITH_VOICE_ID_B"}
ARTIST = "Narrator names"

MUSIC = {}  # key: (description, solo seconds, fade seconds)

SFX = {  # name: (prompt, seconds, "bed" or "hit")
    "storm": ("Wild storm at sea at night, wind howling and waves crashing on rocks, no voices", 7, "bed"),
    "door": ("Heavy old wooden door creaking open, then banging shut in the wind", 3, "hit"),
    "foghorn": ("A single deep foghorn blast echoing across the water", 4, "hit"),
    "morning": ("Calm seaside morning, gentle waves and seagulls calling, no voices", 7, "bed"),
}

PARTS = [
    [
        ("say", "[warmly] The Lighthouse Fox. Part one."),
        ("say", "On a rocky island at the edge of the sea stood a lighthouse, and in the lighthouse "
                "lived a small red fox called Pip. Every night, Pip climbed the winding stairs to make "
                "sure the great lamp was shining."),
        ("say", "[tense] One night, the wind began to roar."),
        ("sfx", "storm"),
        ("say", "Rain hammered the windows. Far out on the water, a tiny fishing boat was tossing "
                "in the waves. [gasps] And then, with a flicker and a fizz, the great lamp went dark."),
        ("sfx", "door"),
        ("voice", "b"),
        ("say", "[worried] Pip pressed her nose to the glass."),
        ("join", "\"They'll never find the harbour without the light,\" she whispered."),
        ("say", "[excited] So she grabbed the old brass horn from its hook, ran out onto the balcony, "
                "and blew with all her might."),
        ("sfx", "foghorn"),
        ("say", "[warmly] By morning the storm had passed, and the little boat sat safe in the harbour."),
        ("sfx", "morning"),
    ],
]
