<p align="center">
  <img src="docs/banner.jpg" alt="Junkyard Titan: a playable Unreal Engine 5.9 game built by GPT-6.3 Astra with every model made in Tripo">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Unreal_Engine-5.9-1f1f1f?style=for-the-badge&logo=unrealengine&logoColor=white" alt="Unreal Engine 5.9">
  <img src="https://img.shields.io/badge/GPT--6.3-Astra-10a37f?style=for-the-badge&logo=openai&logoColor=white" alt="GPT-6.3 Astra">
  <img src="https://img.shields.io/badge/3D_models-Tripo-f28c33?style=for-the-badge" alt="Tripo">
  <img src="https://img.shields.io/badge/build_time-3h_33m-8a5a2b?style=for-the-badge" alt="Build time 3h 33m">
  <img src="https://img.shields.io/badge/C++-0_lines-3b2a1d?style=for-the-badge" alt="0 lines of C++">
</p>

<p align="center">
  <b><a href="PROMPT.md">The prompt</a></b> ·
  <a href="#what-you-play">What you play</a> ·
  <a href="#how-long-it-took">Build log</a> ·
  <a href="#use-the-prompt">Use the prompt</a> ·
  <a href="#how-it-is-built">How it is built</a> ·
  <a href="source/">Source</a>
</p>

---

**Junkyard Titan** is a short third-person adventure in Unreal Engine 5.9. A desert scavenger wakes a broken little robot, repairs him, blasts through a canyon, opens an ancient gate and walks a giant mech out into the dunes.

GPT-6.3 Astra built all of it in Codex, in 3 hours 33 minutes from an empty folder to the packaged EXE:

- **What it built:** the desert, the canyon, the story logic, the HUD, the minimap, the menu and every sound.
- **How it built it:** Python scripts run by headless Unreal, with the Blueprints written as text. It never clicked around in the editor.
- **Where the models come from:** every one was generated in **Tripo**: image → 3D, auto-rig and AI animation.

**[PROMPT.md](PROMPT.md)** is the full prompt. Paste it into Codex with Unreal Engine 5.9 and a Tripo account, and you get this game.

## What you play

| | |
|---|---|
| ![The junkyard at sunset](docs/01_junkyard.jpg) | ![Pushing the container](docs/02_push.jpg) |
| **1. The junkyard.** Bolt, a little treaded robot, lies dead in the sand. | Shove a shipping container aside. A drive core waits in the hollow under it. |
| ![Bolt wakes up](docs/03_bolt.jpg) | ![The lantern canyon](docs/04_canyon.jpg) |
| Give Bolt the core and he follows you. Then find his eye and his arm. | **2. The canyon.** Lanterns light a red sandstone canyon until a rockfall blocks it. |
| ![Bolt's laser](docs/05_laser.jpg) | ![The gate sinks](docs/06_gate.jpg) |
| Bolt charges his arm cannon and blasts the rocks apart. | **3. The gate.** You pull the left lever, Bolt pulls the right one, and the ground shakes. |
| ![The sleeping titan](docs/07_titan.jpg) | ![The titan in the dunes](docs/09_end.jpg) |
| **4. The titan.** Past the gate a giant mech sleeps in the sand. Bolt flies into its chest and its eyes light up. | You climb in and walk the titan out into the dunes. *To be continued.* |

The HUD stays quiet so the world gets the screen: one objective line, one key prompt, and a small relief minimap.

<p align="center"><img src="docs/hud.jpg" alt="In-game HUD: objective, prompt and minimap" width="88%"></p>

## How long it took

<p align="center"><img src="docs/timeline.jpg" alt="Build timeline: first playable EXE at 1:57, final EXE at 3:33"></p>

The first playable version was ready after 1 h 57 min. Then three rounds of feedback, each one built, tested and packaged again:

| Round | What changed |
|---|---|
| 1 (2:12) | Walk speed ×2, sprint on Shift, crouch on Ctrl. A minimap with quest markers. The container no longer flies up: the heroine pushes it for 3 s and the part lies in a hollow under it. Two more robot parts in the junkyard. A charged laser for the rockfall and warm lanterns in the canyon. One lever for you, one for Bolt, an opening animation and a quake. Sprint for the titan. An Esc menu with music and sound sliders. |
| 2 (2:36) | Removed a green leftover in the air above the mech. The first part makes Bolt follow you, so the next two are handed over on the spot. A giant city and floating islands on the horizon (two more Tripo models). A simple "Thanks for playing" end title. |
| 3 (3:18) | A rectangular minimap in the bottom-left corner. A slide when you press Ctrl while sprinting. A field of view that widens with speed. |

Some steps needed more than one try:

- The push animation was generated three times in Tripo before the pose read well. The slide pose took two tries.
- The robot eye and arm were added as new Tripo models in round 1.
- The heroine's locomotion is the Unreal template's, retargeted onto her Tripo rig. Tripo's own AI animations cover the crouch, push and slide.

## Who made what

| Part | Made by |
|---|---|
| Heroine, Bolt, titan, drive core, eye, arm, levers, gate | Tripo: Generate Image → Image to 3D, auto-rig for the heroine and the titan |
| Junk: cars, scrap, drums, tyres, containers, crane, ship, windmills | Tripo |
| Canyon rocks, boulders, lanterns, horizon city, floating islands | Tripo |
| Crouch, crouch walk, push and slide animations | Tripo AI animation |
| Terrain, sandstone strata, sand ripples, sky, light, fog | Astra: Geometry Script, custom HLSL material, numpy textures |
| Story, interactions, Bolt's behaviour, laser, quake, camera | Astra: one Blueprint written as DSL text from Python |
| HUD, relief minimap, Esc menu | Astra: UMG built from Python, map art rendered from the terrain function |
| All 16 sounds | Astra: synthesised in numpy |
| Testing | Astra: offscreen autoplay runs that save a screenshot at every story beat |

## Use the prompt

You need:

- **Windows PC** with a GPU around RTX 3060 Ti or better.
- **Unreal Engine 5.9** with the Third Person template.
- **Codex** with GPT-6.3 Astra.
- **Python 3** with `numpy` and `Pillow`.
- **A Tripo account.** Optionally, give Astra a browser it can drive and it runs Tripo Studio for you.

Then:

1. Create an empty folder and open Codex in it.
2. Paste the whole of **[PROMPT.md](PROMPT.md)** as your first message.
3. Generate the models in Tripo with the prompts from section 3, or let Astra do it in your browser, and put the files in `models/`.
4. Let it work. It builds the world, tests every beat with screenshots, fixes what it sees and packages `Build/Windows/Titan.exe`.

The scripts this run produced are in [`source/`](source/), for reference. They expect the folder layout from the prompt (`Game/Scripts`, `Game/Titan`, `models`). The Tripo models are not included: generate your own.

## Controls

| Key | Action |
|---|---|
| `W A S D` | move |
| `Shift` (hold) | sprint, also in the titan |
| `Ctrl` (hold) | crouch; while sprinting: slide |
| `Space` | jump |
| `E` | interact |
| `Esc` | menu: resume, music and sound volume, quit |
| `F1` | hide the HUD for clean recording |
| `R` | restart |

## How it is built

Every script runs headless (`ue.ps1 -Task <name>`, Unreal in the background, no editor window):

| Script | What it makes |
|---|---|
| [`land.py`](source/land.py) | The world shape as math: route, canyon width, terraced walls, gate cliff, hollow, horizon mesas |
| [`tex.py`](source/tex.py), [`mats.py`](source/mats.py), [`world.py`](source/world.py) | Data textures, the desert material in HLSL, terrain mesh, sun, sky, fog, clouds, grade |
| [`import_models.py`](source/import_models.py), [`import_each.ps1`](source/import_each.ps1) | Tripo GLB files into Nanite static meshes, one Unreal process per model |
| [`rig.py`](source/rig.py), [`hero.py`](source/hero.py), [`hero2.py`](source/hero2.py), [`slide.py`](source/slide.py), [`titan.py`](source/titan.py) | Tripo-rigged characters: IK rigs, retargeter, AnimBPs, Tripo animations blended in |
| [`props.py`](source/props.py) | Junkyard, canyon walls, lanterns, rockfall, levers, gate, horizon |
| [`movement.py`](source/movement.py) | Walk, crouch and acceleration on both characters |
| [`director.py`](source/director.py) | The whole story as one Blueprint: stages, prompts, camera, slide, autoplay test |
| [`hud.py`](source/hud.py), [`mapgen.py`](source/mapgen.py), [`pause.py`](source/pause.py) | HUD, minimap art, Esc menu |
| [`sfx.py`](source/sfx.py), [`sfx2.py`](source/sfx2.py), [`audio.py`](source/audio.py) | 16 synthesised sounds, Music and SFX volume groups |
| [`look.py`](source/look.py), [`herotest.py`](source/herotest.py), [`play.ps1`](source/play.ps1) | Offscreen test runs that save screenshots |
| [`package.ps1`](source/package.ps1) | Shipping build into `Build/Windows` |

The packaged game holds about 100 fps at 1080p on an RTX 3060 Ti with Lumen and Nanite.

---

<p align="center">
  Made with <b>GPT-6.3 Astra</b> in Codex · 3D models by <b><a href="https://tripo.pxf.io/vDM3zj?p.invite_code=CUYAVQ">Tripo</a></b> · Unreal Engine 5.9<br>
  <sub>Scripts under the MIT license. Tripo models are not included.</sub>
</p>
