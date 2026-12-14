Build a complete, playable third-person game called **Junkyard Titan** in Unreal Engine 5.9 for Windows x64. Every model in the game comes from Tripo (image to 3D, auto-rig and AI animation). You build everything else: the desert, the canyon, the story logic, the HUD, the minimap, the menu and every sound. Create the project, build the world and the gameplay, play it through yourself with offscreen test runs, look at the screenshots, fix what is wrong, package the game and test the finished EXE. Deliver the EXE, the editable Unreal project, the best screenshots and a README. Keep working until all of it is ready.

Talk to me in my language. Write all in-game text in English.

---

## 1. The game

A young desert scavenger wakes a broken little robot, repairs him and, with his help, finds and pilots an ancient titan mech.

The world is a sunset desert. The heroine starts at the edge of a huge junkyard basin: rusty car shells, scrap heaps, oil drums, stacks of tyres, shipping containers, a junkyard crane, old windmills and the broken bow of a cargo ship half buried in the sand. Red sandstone walls close in ahead and become a winding canyon lit by lanterns. The canyon opens onto a plaza in front of a giant stone gate cut into a cliff. Behind the gate is a hall with a sleeping titan, and behind the hall are open dunes with a colossal city and floating islands on the horizon.

The story, in order:

1. **The junkyard.** Bolt, a little treaded robot, lies dead and tilted in the sand. The player puts a shoulder to a shipping container and shoves it about 3 m aside. In the hollow under it lies a glowing drive core. The player picks it up, carries it to Bolt and gives it to him. The core flies into his chest and he powers up, rights himself and starts to follow. Then the player finds his optic eye and his servo arm somewhere in the junkyard and hands them over one by one.
2. **The canyon.** Bolt follows through a red sandstone canyon lit by warm lanterns until a rockfall blocks it. On E, Bolt rolls up, charges his arm cannon and fires a laser. The boulders blow apart and fly off with dust, flash and camera shake.
3. **The gate.** Two levers stand in the plaza. The player pulls the left one. Bolt rolls over and pulls the right one by himself. The ground shakes and the giant gate sinks into the earth.
4. **The titan.** A giant mech sleeps in the hall. On E, Bolt flies into its chest socket and its eyes light up. On the next E, the player climbs in and walks the titan out of the hall into the dunes, toward the city and the floating islands. "THANKS FOR PLAYING · to be continued..."

The three moments that must look great: the first view of the junkyard at sunset, the laser blast in the canyon, and the titan walking out into the dunes with the city on the horizon. Aim for warm, saturated, readable images: deep orange sandstone, golden sand, teal and blue paint on rusty metal, cyan glow on the robot parts, a bright sky. Avoid grey mud, crushed blacks and harsh neon.

No combat, no enemies, no inventory screen, no loading screens in the middle. The game opens straight on the junkyard view, and the player is in control as soon as the short opening title fades. There is no time limit.

---

## 2. Environment, tools and folders

Work inside the open workspace folder. Read its AGENTS.md first if one exists. Leave neighbouring projects untouched.

Check what is installed: Unreal Engine 5.9 and its Third Person Blueprint template, GPU, free disk space, Python with numpy and Pillow, FFmpeg. Find the real engine path on this PC (for example `D:\UE_5.9\Engine\Binaries\Win64\UnrealEditor-Cmd.exe`, the template in `Templates\TP_ThirdPersonBP`, `RunUAT.bat` in `Engine\Build\BatchFiles`).

Folder layout, relative to the workspace:

- `Game/Titan/Titan.uproject`: a project made from the Third Person Blueprint template.
- `/Game/Titan/Junkyard`: the one map. Make it the default map for the editor and the game.
- `Game/Scripts/`: every script that builds the game. Rerunning a script must update its assets without creating duplicates. Use fixed random seeds.
- `models/`: the Tripo files (section 3).
- `Build/Windows/Titan.exe`: the file I double-click to play. Keep the Engine and Titan folders next to it.
- `Renders/`: test screenshots at 1920×1080.
- `README.md`: how to play, the controls, how the project is built.

Rules:

- Build a native Windows game: Blueprints, UMG, Unreal materials and editor-side Python only. No C++, no Visual Studio, no custom binary plugins, no web version. All gameplay must survive packaging and run without Python or the editor.
- Write Blueprint logic as text. If the engine has the Blueprint DSL toolset (`unreal.BlueprintDslToolset`, GraphDsl plugin), generate the whole story as one Blueprint from a Python script that writes DSL text. Compile, save, reload and test it. An empty Blueprint or a script that never ran does not count as a working mechanic.
- Enable Python Editor Script Plugin, Geometry Scripting and Movie Render Queue.
- Work in the background. Do not take over my screen, keyboard or mouse, do not open windows on top of my apps, and do not play sounds through my speakers. Prepare assets with `UnrealEditor-Cmd -run=pythonscript -unattended -NoSplash -nosound -nullrhi`. Test the game with `-game -RenderOffscreen -windowed -ResX=1920 -ResY=1080 -ForceRes -NoScreenMessages -nosound`. Start every Unreal process hidden and at BelowNormal priority. Run only one editor at a time.
- Do not download models, textures, environments, music or icons. Models come only from Tripo. Everything else is procedural (Geometry Script, materials with custom HLSL, textures and sounds generated by Python).
- Never delete my files.

---

## 3. Models from Tripo

Make every model in Tripo Studio. If you can drive my browser (for example through a browser extension), do it there in my logged-in account. Otherwise give me the list below and wait for the files. Never skip straight from text to 3D:

1. Use **Generate Image** with the prompt below.
2. Check the image: clean silhouette, the whole object visible, plain background. Regenerate if needed.
3. Use that image for **Image to 3D**, textured.

Export static props as GLB into `models/<name>.glb`. Export the heroine and the titan as rigged FBX after Tripo's auto-rig.

Every prop prompt starts the same way: *"..., isolated object, three-quarter view, plain light grey background, soft even studio light."* and ends with *"Stylized realistic AAA game art, highly detailed ..."*.

**Characters**

| File | Prompt |
|---|---|
| `models/heroine_src/*.fbx` (rigged) | Full body character for a 3D game, standing in a relaxed A-pose, arms slightly away from the body, front view, plain light grey background, soft even studio light. A young female desert scavenger, about 20 years old, sun-tanned skin, short messy dark auburn hair, brass aviator goggles pushed up on her forehead, a short faded teal scarf wrapped snugly around her neck, cropped rust-orange canvas jacket with rolled sleeves over a cream tank top, leather tool belt with small wrenches and pouches, olive cargo pants tucked into worn brown leather boots, fingerless leather gloves, small backpack with a coiled copper cable. Stylized realistic AAA game art, clean readable silhouette, detailed fabric, leather and metal buckles, both feet flat on the ground, whole body visible from head to boots. |
| `models/bolt.glb` | Small cute scrap robot companion for a 3D game, about 1.1 m tall, standing, front three-quarter view, plain light grey background, soft even studio light. Round dented barrel-shaped body made of riveted rusty metal plates with worn chipped yellow paint, a round glowing cyan power core window in the middle of the chest, two short rubber tank treads instead of legs, two thin articulated arms with three-finger claw hands, a separate dome head on a short neck with one big round camera eye lens and a small bent antenna, exposed cables, small gears and cooling vents on the back. Stylized realistic AAA game art, friendly character, highly detailed rivets, bolts, gears, vents and scratched metal. |
| `models/titan_src/*.fbx` (rigged) | Giant ancient titan mech for a 3D game, humanoid bipedal war machine about 9 m tall, standing in a neutral A-pose, front view, plain light grey background, soft even studio light. Massive rounded chest with an empty circular socket in the center where a power core fits, a cockpit hatch with a narrow glass visor above it, small head with two dark round eye lenses, heavy layered shoulder armor, long arms with three-finger hands, thick legs with hydraulic pistons and wide flat feet. Weathered sand-colored armor plates with faded red stripes, rust streaks, desert dust in the seams, ancient engraved glyphs on the chest and shoulders, exposed hydraulic pistons, cables and gears at every joint. Stylized realistic AAA game art, highly detailed rivets, vents, bolts and panel lines, whole body visible from head to feet. |

**Story props**

| File | Prompt (middle part) |
|---|---|
| `core.glb` | A portable glowing power core canister, about 40 cm tall. Thick glass cylinder with a bright cyan glowing energy coil inside, heavy brass end caps with rivets and bolts, two curved side handles, a thin yellow and black hazard stripe band, small cooling fins, scratched and dusty. |
| `roboteye.glb` | Small robot camera eye module, round rusty metal housing with a big glowing blue glass lens, antenna and loose cables. |
| `robotarm.glb` | Rusty robot servo arm part, a mechanical robot forearm with exposed brass gears, pistons and frayed wires, weathered yellow paint. |
| `lever.glb` | A heavy industrial floor lever mechanism, about 1.3 m tall. Cast iron base plate bolted to the ground, a long steel lever arm tilted forward with a worn red rubber grip, a toothed gear quadrant and a spring, chipped dark green paint with rust. |
| `gate.glb` | A giant ancient stone gateway carved into a red sandstone cliff face, about 14 m tall. Two massive closed stone doors meeting in the middle, a big circular bronze lock mechanism with gears across the seam, engraved glyphs and a carved titan silhouette above the doors, weathered layered sandstone frame with cracks, sand drifts at the base. |

**Junkyard, canyon and horizon**

| File | Prompt (middle part) |
|---|---|
| `container.glb` | A rusted corrugated steel shipping container. Faded teal paint with large rust patches, one door hanging open, dents, old stencil markings, sand piled against one side. |
| `sedan.glb` | A rusted wrecked 1970s sedan car shell. No wheels, resting on its belly, dented roof, broken windows, open trunk, peeling faded sky-blue paint over orange rust, torn seats visible inside, sand in the crevices. |
| `scrap.glb` | A large pile of scrap metal junk, about 5 m wide and 3 m tall. Crushed car doors, bent pipes, big gears, springs, old wheels, sheet metal, a broken fridge, chains and cables heaped together, mixed faded paint colors under heavy rust. |
| `drums.glb` | A cluster of five old oil drums. Three standing and dented, one tipped over on its side, one stacked on top, faded red, teal and mustard paint, heavy rust, oil drips, worn hazard labels. |
| `tires.glb` | A stack of old worn car tires. Six tires piled unevenly, one leaning against the stack, cracked rubber, worn treads, dust and sand. |
| `crane.glb` | An old rusty junkyard crane, about 12 m tall. A lattice steel tower on a heavy tracked base with a small operator cab with cracked windows, a long lattice boom angled up, a steel cable hanging from the boom tip ending in a big round industrial electromagnet disc, faded yellow paint with heavy rust and oil stains. |
| `ship.glb` | The rusted bow section of an old cargo ship hull, broken off and half buried in desert sand, about 15 m long. Huge riveted steel plates, a torn jagged back edge, an anchor hole, faded red and black paint peeling off, long rust streaks. |
| `windmill.glb` | An old rusty farm windmill water pump, about 9 m tall. A lattice steel tower on four legs, a multi-blade fan wheel with a tail vane on top, some blades bent or missing, a pump rod and a small water tank at the base, faded red paint and rust. |
| `rock.glb` | A tall red sandstone desert rock formation, about 25 m tall. Layered horizontal strata in warm red, orange and cream bands, eroded vertical cliffs, overhangs, cracks and fallen rocks at the base. |
| `boulders.glb` | A rockfall of large red sandstone boulders, about 6 m wide and 3 m tall. Eight big angular boulders and smaller rocks piled together, layered strata on broken faces, dust and sand between them. |
| `lantern.glb` | Old rusty miner's oil lantern hanging from a tall weathered wooden post with a small crossbeam, warm amber glass. |
| `city.glb` | Colossal futuristic desert megacity skyline, dense cluster of giant towers and domes rising from a rocky plateau, one enormous central spire, distant landmark. |
| `island.glb` | Floating sky island, huge chunk of red sandstone rock with hanging roots underneath, ancient ruined temple and small waterfalls on top. |

**Heroine animations (Tripo AI animation on the rigged heroine)**

Export each as FBX with the skin into `models/heroine_anims/` (and the slide into `models/heroine_slide/`):

- Crouch idle: *"Crouching idle, knees deeply bent, torso low, calm breathing, looking around slightly, seamless loop"*
- Crouch walk: *"Crouched sneaking walk forward in place, knees deeply bent, torso low, steady seamless loop"*
- Push: *"Pushing against a heavy wall: both arms extended straight forward at chest height, palms pressed flat on the wall, body leaning forward 40 degrees, legs braced and stepping slowly in place, straining hard, steady loop"*
- Slide: *"Sitting on the floor leaning back, supporting the body with the left hand on the floor behind, right leg stretched straight forward, left knee bent, like sliding into base"*

Check each result on the rig before you use it. Regenerate it if the pose is wrong, if it slides, or if a limb passes through the body.

**Import.** Import every GLB into `/Game/Titan/Models/<name>` as a static mesh with Nanite on (keep 100% of the triangles). Import them one Unreal process per model, so one broken file cannot stop the rest. Read each mesh's bounds and place it by its real bounding box, never by guessed offsets. Props the player can bump into get simple box collision. Junk, story props, lanterns and the horizon ignore the camera channel, so the camera never snaps forward on them.

---

## 4. The world

Units are Unreal centimetres. +X is the direction of the journey, Y runs across the valley, Z is up. The player starts at (0, 0) facing +X.

**Key positions**

| Name | Value |
|---|---|
| Rockfall | X = 20800 |
| Gate cliff | X = 30600 |
| Titan | (35200, 0) |
| End of the hall | X = 39500 |
| Hollow under the container | (6260, −1350) |

**Zones**

| Zone | X range |
|---|---|
| Junkyard basin | X < 13000 |
| Canyon | 15000–26000 |
| Plaza | 26000–30500 |
| Gate cliff and hall | 30600–39500 |
| Open dunes | beyond 39500 |

**Route shape.** Use these functions; `smooth(a,b,x)` is smoothstep of x between a and b.

```
path(x)      = smooth(13000,16000,x) * (1 - smooth(25500,28500,x)) * 1150 * sin((x-13000)/2300)
halfwidth(x) = 6200 + (1150-6200)*smooth(11500,15500,x) + (3300-1150)*smooth(25000,27500,x)
               + (4300-3300)*smooth(30600,32200,x) + (30000-4300)*smooth(39100,42500,x)
base(x)      = 190*smooth(15000,26000,x) + 60*sin(x/2700) - 220*smooth(39500,45500,x)
wallheight(x)= max(300, 950 + 3250*smooth(11000,16000,x) + 700*smooth(30300,31200,x) - 3600*smooth(39200,41300,x))
```

The canyon meanders; the basin and the hall stay centred. The walkable floor is `|y - path(x)| < halfwidth(x)`.

**Terrain.** Build the terrain as one Geometry Script mesh with collision. Make the grid dense near the route (100 cm along X, 60 cm across) and coarse far away. The terrain reaches about 2 km so the horizon is real ground. Height is the base plus these layers:

- **Dunes.** Two crossing sine waves plus fBm, about 1–2 m high, flatter near the route.
- **Walls.** Terraced sandstone walls rise past the half width. Ledges come every 520 cm with soft steps. Add noise so no two walls look alike.
- **Rim dunes.** Tall dunes close the basin behind the start.
- **Gate cliff.** A cliff band crosses the valley at the gate (Gaussian, 650 cm wide) with a doorway gap in the middle: fully open for |y| < 760 cm and closing by |y| = 1150 cm.
- **Far dunes.** Big rolling dunes start beyond the hall and keep away from the walk-out lane.
- **Hollow.** A soft dip about 1 m deep sits at the hollow position, with a small sand rim.
- **Path wear.** Store a path-wear mask in the vertex colour: darker packed sand along the route.

Add about 70 layered buttes and mesas on the horizon all around, 520–950 m away and 35–110 m tall.

**Desert material.** It is one procedural material with custom HLSL. Generate two tileable data textures with numpy first:

- `T_DesertNoise`: strata warp, fine slopes and fBm.
- `T_Ripple`: ripple slopes, ripple height and grain.

The material uses world-space and triplanar mapping, with no stretched UVs on the walls. It blends these layers:

- Sand from deep rust (0.50, 0.26, 0.13) to warm gold (0.80, 0.52, 0.30), with three noise scales.
- Wind ripples on flat sand only.
- Horizontal sandstone strata on the walls in red, orange and cream bands, warped so the lines wander.
- Darker packed sand where the path wear mask says so.
- Roughness and normal detail at three scales.

**Light.**

- **Sun.** Movable directional light, pitch −13.5°, yaw 235°, intensity 9, colour (1, 0.93, 0.84), source angle 1.2. Turn on volumetric scattering 1.6, light shafts and cloud shadows.
- **Sky.** Sky Atmosphere with a slightly warm Mie (scattering 0.006, anisotropy 0.82). Real-time Sky Light at intensity 3.
- **Fog.** Exponential Height Fog: density 0.0045, falloff 0.14. Warm volumetric fog (albedo 255, 214, 170), with directional inscattering from 25 m.
- **Clouds.** Volumetric clouds with the engine's simple cloud material, layer bottom 4.2 km, height 3.2 km.
- **Post process.** One unbound volume:
  - bloom 0.55, threshold 1, vignette 0.32, lens flare 0.06;
  - exposure bias +0.45, white temperature 6100;
  - saturation 1.1, contrast 1.06, slightly cool shadows;
  - no film grain, no motion blur, no depth of field.
- **Lumen and shadows.** Lumen for GI and reflections, Virtual Shadow Maps.

**Props.** Label every placed actor `W P <name> <n>` so the script can clear and rebuild them. Give gameplay actors tags the story Blueprint looks up (`Bolt`, `Core`, `Eye`, `Arm`, `Lift`, `Gate`, `Titan`, `LeverA`, `LeverB`, `Rockfall`, `Horizon`, `Beam`, `Charge`, `Spark`).

Junkyard (scale is a multiplier on the Tripo mesh; place on the ground with a small sink):

- **Big landmarks.**
  - Ship bow at (9600, 4100), yaw 62, scale 26.
  - Crane at (5300, −3300), scale 17.
  - Windmills at (3300, 4200) scale 14 and (11300, −4700) scale 11.5.
- **The push container.** Scale 11. Its near face sits 130 cm before the hollow and its side covers the hollow, so the core is hidden until it moves. Save the face position and the box extents to `push.json` for the story script.
- **Other containers.** Three more at (3100, −3300), (8200, 3700) and (10500, −2000).
- **Junk.**
  - 7 sedans, scale 4.6.
  - 9 scrap piles around the basin edge, scale 5.5–8.
  - 7 drum clusters, scale 1.9.
  - 6 tyre stacks, scale 1.5.
- **Story props.**
  - Core in the hollow, scale 0.55.
  - Optic eye at (3050, 1350), scale 0.5.
  - Servo arm at (9650, −850), scale 0.95.
  - Bolt at (1750, 480), scale 1.25, tilted 24° on his side, dead.

Canyon:

- **Walls.** Rock formations every 950 cm on both sides from X 13400 to 39000, scale 13–22 (20–32 past the plaza), set just outside the half width.
- **Loose boulders.** Along the floor edges.
- **Rockfall.** Three big boulder piles across the canyon at the rockfall line, scale 15–18, tagged `Rockfall`.
- **Lanterns.** On alternating sides every 1150 cm from X 13900 to 30000, scale 3.4. Each has a warm point light (255, 150, 70), radius 26 m, no shadows.

Plaza and gate:

- **Levers.** Two levers at (29250, ±1750) facing each other, scale 1.5.
- **Gate.** The gate mesh sits in the doorway gap at X 30420, scale 23.
- **Boulders.** A few small boulders around the plaza.

Horizon. These stay hidden until the titan walks out:

- **City.** At (182000, −7000), scale 1050.
- **Floating islands.** Four, scale 70–230, at 150–420 m above the dunes.

**Lights for the story.**

| Light | Colour | Where | Starts |
|---|---|---|---|
| Bolt's chest light | warm (255, 196, 110), radius 520 | attached to Bolt | off |
| Core, eye and arm lights | cyan (90, 220, 255) | above each part | eye and arm on at 1400, core off |
| Blast light | warm | at the rockfall | off |
| Titan chest light | cyan | at the titan's chest | off |

Bolt's laser is an engine cylinder with an emissive cyan glow material `M_CoreGlow` (strength 40), hidden until used. The charge ball and the blast flash are engine spheres with the same material.

---

## 5. Characters, controls and camera

**Heroine.** Keep the template's BP_ThirdPersonCharacter and its locomotion. Hide the Manny mesh and add the Tripo heroine as a second skeletal mesh (`HeroBody`).

- **Retargeting.** Build IK rigs for both skeletons with auto-generated retarget chains, then a Manny-to-heroine IK Retargeter with fuzzy chain mapping. Her AnimBP copies the template motion with **Retarget Pose From Mesh**.
- **Blending.** Blend in her Tripo animations by AnimBP variables:

  | Variable | Plays | Blend time |
  |---|---|---|
  | `Crouch` | crouch idle and crouch walk, mixed by speed (walk play rate = speed/170, clamped 0.6–1.6) | 0.25 s |
  | `Push` | the push loop | 0.35 s |
  | `Slide` | the slide pose | — |

- **Checks.** Feet on the ground in every state, no sliding, nothing passing through the body. Look at her up close from the front and the back, standing and walking.

**Titan.** Duplicate the template character as `BP_TitanPawn` and give it the rigged titan mesh through the same retarget pipeline. Use scale 5.2. It stands in the hall at (35200, 0) facing back toward the gate, not possessed.

**Bolt** is a static mesh moved by the story Blueprint. While he follows:

- he aims for a point 210 cm behind and 150 cm to the right of the heroine;
- he moves there with `VInterpTo` at speed 3 and turns toward her with `RInterpTo` at speed 5;
- he must never block the path or sit between the camera and the heroine.

**Controls**

| Key | Action |
|---|---|
| W A S D | move relative to the camera |
| Mouse | camera, smooth, low sensitivity |
| Shift (hold) | sprint, also in the titan |
| Ctrl (hold) | crouch while held; while sprinting on the ground: slide |
| Space | jump |
| E | interact |
| Esc | menu: Resume, Music volume, Sound volume, Quit (pauses the game) |
| F1 | hide / show the whole HUD for clean recording |
| R | restart the level |

**Movement**

| Setting | Value |
|---|---|
| Walk | 860 cm/s |
| Sprint | 1720 cm/s |
| Titan walk | 820 cm/s |
| Titan sprint | 1800 cm/s |
| Heroine acceleration | 2600 |
| Titan acceleration | 1400 |
| Braking | 2400 |
| Crouched speed | 300 cm/s |
| Crouched half height | 62 |

- **Slide.** Starts only when sprinting above 1150 cm/s on the ground. It lasts 0.8 s along the current direction. Speed eases from about 2070 down to 420 cm/s (about 7–8 m in total). It plays a short scrape and a small camera shake. If Ctrl is still held at the end, the heroine stays crouched.
- **Animation rate.** Scale the leg animation with speed so the feet keep up: rate = speed/720, clamped 1–2.1 on foot, and speed/950 clamped 1–1.9 for the titan.

**Camera.**

- **Arm.** Spring arm 560 cm, socket offset (0, 70, 95), rotation lag on at speed 12.8.
- **FOV.** Smoothly from 90 at walking speed up to 101 at full sprint, and to 108 while sliding.
- **Shake.** Every shake moves the socket offset with three fast sines and decays smoothly. Never teleport the camera.
- **In the titan.** Arm 1900 cm, offset (0, 0, 420), camera lag 5, FOV 90 to 98 with speed.

---

## 6. The story Blueprint

Put the whole story in one actor Blueprint, `BP_Director`, written from Python as DSL text.

- **State.** It holds a stage number, a stage timer `T` (reset on every stage change) and its references, found by tag at BeginPlay.
- **Interaction.** E calls one `Interact` event: a chain of if / elif checks on stage and distance, so one press does one thing.
- **Prompts.** Shown only when the action is really available, e.g. `[E]   Push the container`.

Stages: `FIND, PUSH, CORE, BRING, WAKE, PARTS, CANYON, BLAST, LEVERS, BOLTLEVER, GATE, HALL, ENTER, CLIMB, PILOT, END`.

| Stage | Trigger | What happens |
|---|---|---|
| FIND | Opening | Title **JUNKYARD TITAN** / *wake the robot · open the gate · find the titan*. Objective: *Find a part for the little robot*. |
| → PUSH | E within 300 cm of the push spot (78 cm before the container face) | The heroine snaps to the spot facing the container and input is disabled. Push loop, scrape sound. Over 3.5 s the container slides +290 cm along X (smoothstep from 0.5 s to 3.2 s) with a small rock and shake. The heroine follows it at 93% of the offset. |
| → CORE | Push done | Input comes back, the core light comes on (1600). Title **THERE IT IS** / *a drive core, right under the container*. Objective: *Grab the drive core in the pit*. |
| → BRING | E within 300 cm of the core | The core attaches to the right hand (`hand_r`) with collision off. Pickup sound. |
| → WAKE | E within 380 cm of Bolt | The part detaches and flies into Bolt's chest (VInterpTo, speed 9, 0.55 s), then hides. Flash, fuse sound, power-up. Over 2.6 s Bolt's chest light ramps up with a flicker, he rights himself from 24° to upright and lifts a little. |
| → PARTS | Wake done | Title **BOLT CAN WALK** / *now find his eye and his arm*. Bolt follows. Objective: *Find Bolt's missing parts 0 / 2*. The eye and the arm can be picked up in any order (one at a time) and given the same way (within 420 cm). |
| → CANYON | Both parts given | Title **BOLT IS REPAIRED** / *eye online · arm cannon ready*. Objective: *Follow the canyon with Bolt*. |
| → BLAST | E within 16 m of the rockfall line | Bolt rolls to 10.5 m before the rocks and faces them. 0.4–1.95 s: a cyan charge ball grows at his arm and his light rises. 0.75 s: laser sound. 1.4–2.05 s: the beam stretches from Bolt to the rocks with a flickering width. 1.9 s: blast sound, blast light at 400000 fading fast, a flash sphere, camera shake 16 fading over 1.4 s. The boulders fly sideways, forward and up with gravity and spin. At 4.1 s they hide and lose collision. |
| → LEVERS | Blast done | Title **THE WAY IS CLEAR**. Objective: *Pull the left lever*. |
| → BOLTLEVER | E within 330 cm of the left lever | The lever rotates −28° with a clunk. Objective: *Bolt takes the right lever*. Bolt rolls to the right lever at constant speed 1300, faces it and pulls it (+28°, clunk). |
| → GATE | 0.7 s after Bolt's lever | Rumble and quake sounds, camera shake 9. The gate sinks 2600 cm over 5 s with a fine shudder, then hides and loses collision. Objective: *The gate is opening...* |
| → HALL | Gate open | Objective: *Wake the titan*. |
| → ENTER | E within 17 m of the titan | Bolt flies into the titan's chest (620 cm above its root) and hides at 2.4 s. The titan's chest light ramps to 9000. |
| → CLIMB | 3.4 s later | Awaken sound. Title **TITAN AWAKENED** / *press E to climb in*. Objective: *Climb into the titan*. |
| → PILOT | E | The heroine uncrouches, hides and loses collision. The controller possesses the titan, with the titan camera from section 5. The horizon city and islands appear. Stomp sound. Objective: *Walk the titan out into the dunes*. |
| → END | Titan passes X = 42100 | Title **THANKS FOR PLAYING** / *to be continued...*. Objective: *Thanks for playing*. The game stays open; R and Esc still work. |

Titles fade in over 0.7 s, hold and fade out by 6 s.

Add an autoplay test inside the same Blueprint, started by the `-TitanPlay` command-line switch:

- **Run.** Teleport the heroine to each beat, press Interact, wait for the beat and take a 1920×1080 screenshot (`Shot showui -nosuffix filename=...`) into `Renders/Play_NN_<Beat>.png`. Also run a short sprint, slide and crouch check, then quit.
- **Clean run.** A second switch, `-TitanClean`, hides the HUD first, so the same run gives clean shots.

---

## 7. HUD, minimap and menu

The HUD is quiet and belongs to the world: rust and brass colours, almost no frames or backgrounds, soft bold type with a thin dark shadow and no heavy outline, nothing overlapping. It must never cover the action.

- **Objective, top left.** A small orange tick bar, the zone name in small brass capitals above (JUNKYARD, THE CANYON, THE GATE, THE HALL, THE DESERT, THE END) and the objective line in bone white.
- **Prompt.** Bottom centre, `[E]   ...` in small letters.
- **Titles.** Centre, large widely spaced capitals with a smaller line under them.
- **Minimap, bottom left.** A rectangle, 400×240 px, 56 px from the left edge and 52 px from the bottom, with a thin brass frame.
  - **Map art.** Rendered by Python from the terrain function itself: shaded relief, sand floor, rock walls and the walked path. 25 cm per texel, drawn at 60 cm per screen pixel.
  - **Movement.** The map is north-up (up = +X) and slides under a fixed player arrow that rotates with the camera yaw.
  - **Markers.** Bolt is a blue dot. The next goal is an orange diamond; when it is off the map, it sits on the rim.
- **Esc menu.** The same style: Resume, Music and Sound volume sliders (Sound Classes Music and SFX through a Sound Mix), Quit. It pauses the game.

---

## 8. Sound

Synthesise every sound with Python and numpy (44.1 kHz WAV) and import them:

| Sound | What it is |
|---|---|
| Wind | Desert wind loop |
| Pad | Slow warm ambient pad loop |
| Scrape | Container scrape |
| Pickup | Item pickup |
| Fuse | Part fusing into Bolt |
| PowerUp | Bolt powering up |
| Chime | Soft chime |
| Charge | Cannon charge |
| Laser | Laser shot |
| Blast | Explosion |
| Clunk | Lever |
| Crane | Crane machinery |
| Rumble | Stone rumble |
| Quake | Ground quake |
| Awaken | Titan awakening |
| Stomp | Titan step |

Put music in a Music class and everything else in an SFX class, so the menu sliders work. Keep the mix soft: no harsh highs, no clipping.

---

## 9. Testing, performance and packaging

- After every build step, run the offscreen autoplay and look at every screenshot yourself:
  - composition and readability;
  - the heroine's feet on the ground;
  - parts in her hand;
  - Bolt next to her and never in the camera's way;
  - nothing floating or sunk in the sand;
  - nothing poking through walls;
  - the HUD not covering the action;
  - no black or blown-out frames.

  Fix what is wrong and run it again.
- **Performance.** Hold a stable 60 fps or better at 1080p on an RTX 3060 Ti class GPU with Lumen and Nanite. Measure it in the packaged game. If it is too slow, reduce cloud samples, shadow distance and fog resolution before you cut the look.
- **Packaging.** Cook and package with `RunUAT BuildCookRun -platform=Win64 -clientconfig=Shipping -cook -stage -pak -archive` into `Build/`, hidden and at low priority. Launch the EXE once offscreen and check the log for errors.
- **README.** How to play, the controls, which folder to copy to another PC, and a table of the scripts and what each one makes.

Done means: I double-click `Build/Windows/Titan.exe` and the game opens on the junkyard. Every beat works in order, every prompt appears only when its action works, R restarts cleanly, Esc pauses, F1 hides the HUD, and I can walk the titan into the dunes and reach the end title.
