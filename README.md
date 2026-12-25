# Nymphs - Kithkin Voices

Eight new voices and 312 new lines for the Kithkin, the halflings that turn up among Skyrim's bandits, hunters and villagers. They no longer sound like the vanilla bandits. Made for the Nymphs Savage World modlist.

**Download** one of these from [Releases](../../releases) and install it with your mod manager:

| Version | What it changes | Needs |
|---|---|---|
| **Full:** `Nymphs-Kithkin-Voices.zip` | Voices, plus bandit and Stormcloak spawn lists shared with the Dawi | Kithkins, Dawi NPC Encounters, SkyPatcher |
| **Kithkin only:** `Nymphs-Kithkin-Voices-Kithkin-Only.zip` | Voices only | Kithkins, SkyPatcher |

Both have the same voices and lines and use the same plugin name, so install only one.

## What it does
- Gives rogues, old bandits, hunters, village guards and villagers their own West Country voices, male and female, with lines for greetings, idle chatter, combat, getting hurt, fleeing and dying.
- **Full version only:** patches four bandit spawn lists and one Stormcloak list, so the Kithkin and the Dawi both keep their place in them. Kithkin make up roughly 15-33% of the bandit lists, depending on level.
- Edits no NPC records. SkyPatcher assigns the voices.

## Requirements
- [Kithkins (Halfling-Hobbit) creature mod](https://www.nexusmods.com/skyrimspecialedition/mods/140009)
- Dawi NPC Encounters (full version only)
- SkyPatcher (and SKSE)

## Load order
Load `NymphsKithkinVoices.esp` after `Kithkins.esp`. For the full version, also load it after `Dawi_NPC_Encounters.esp` and, if you use it, `NW_Sons_of_Skyrim.esp`. It is a light plugin, so it takes no full plugin slot.

## Repository contents
| Path | What it is |
|---|---|
| `release/` | The plugin, SEQ file and SkyPatcher ini for each version. The voice files are only in the release zip. |
| `script/` | Every line, and which in-game file it goes to |
| `plugin/build_plugin.py` | Builds the full plugin. Add `--kithkin-only` for the other version. |
| `split.py`, `package_audio.py` | Cut the master recording and name the clips for the game. The recording itself is not included. |

## Credits
- The author of Kithkins (Halfling-Hobbit) creature mod, whose mod this patches
- The authors of Dawi NPC Encounters and SkyPatcher
- Voices are AI-generated, designed and recorded with ElevenLabs
