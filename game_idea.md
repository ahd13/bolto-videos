# Bolto game (build later, around 10k followers)
A 2D pixel platformer in the browser (like classic side-scrolling platform games), starring Bolto. Original art only (our sprite, our sunset world), no copied characters, music or level designs.

## Core idea
Run and jump like a classic platformer, but every level has a science puzzle you must solve to get through. Same rule as the channel: fun first, the science is hidden in the mechanics.

## Level ideas (tie each one to a video so players and viewers cross over)
1. The Dam: water pressure breaks thin walls at the bottom. Build the wall thick at the base to cross the flood.
2. The Steel Boat: a steel block sinks, reshape it into a hull to float across the lake.
3. The Skateboard: inertia. Hit the brakes and Bolto keeps flying: use it to launch over gaps.
4. The Wall: action and reaction. Push off walls on roller skates to slide across spikes.
5. The Coaster: energy. A cart can never climb higher than where it started; pick the right start height.
6. The Wing: lift. Swap flat wings for curved ones to glide over a canyon.
7. The Balloon: hot air rises, cold air sinks. Heat or cool a balloon to move up and down.
8. The Lever and the Rock: a long lever lifts a giant boulder.
9. The Mirror Maze: bounce a light beam with mirrors to open the door.
10. The Clean Room (boss): entropy. The room keeps getting messy, reach the exit before it fills.

## Extras
- Collect lightning bolts (coins), 3 hearts, a final "GAME OVER: PHYSICS WINS" screen.
- After each level: "See the video" button to the matching Bolto short.
- Money later: ads on game portals (Poki, CrazyGames revenue share) or Google ads for games, plus Bolto skins.

## Tech
Single HTML5 canvas page, pixel art drawn with the same palette, hosted free (GitHub Pages or a Claude artifact), mobile touch controls.

## Zones, tools and secrets (Ahmed, 2026-12-04)
Every zone = 20 levels: mini-boss at 10, zone boss at 20. Beating the zone boss gives a **science tool**.
Each tool opens **secret places in earlier zones** (go back and explore, Hollow Knight style).

| Zone | Boss (20) | Tool you get | Science | What it opens |
|---|---|---|---|---|
| 1 Water Valley | Giant Squid Pump | Bubble Helmet | air pressure / buoyancy | dive underwater without getting hurt: underwater caves |
| 2 Sky Cliffs | Storm Eagle | Glider Cape | lift (air under a wing) | glide over very wide gaps to far ledges |
| 3 Lab City | Mega Robot | Magnet Gloves | magnetism | pull steel crates from far, climb steel walls, open steel gates |
| 4 Ice Peaks | Frost Yeti | Heat Boots | heat and melting | melt ice walls hiding rooms |
| 5 Outer Space | Black Hole Bot | Gravity Flipper | gravity | walk on ceilings: the last secrets everywhere |

Secrets (all zones):
- Fake walls you can walk through, and cracked walls (hit them with a falling steel crate).
- Hidden rooms with **Science Cards**: one surprising fact each (the same voice as the channel), shown in a card album.
- **Heart pieces**: 4 pieces = +1 max heart.
- Golden bolts: a secret room that only opens when you have all of them.
- A hidden secret boss and a true ending when every card is found.
- Map nodes show a small ? until you find a level's secret.

## APPROVED DESIGN v2 (Ahmed, 2026-12-04) — replaces the "levels" idea above
Mobile metroidvania (Android, Samsung Galaxy Store first), one connected open world, no level list.
Never name or market it as like any other game. Original names, art and story only. No music, SFX only.

### World (each area its own theme; only Dusk Town is sunset)
Hub: **Dusk Town**, frozen at sunset.
1. Echo Forest (sound): Giant Beetle -> Echo Horn (breaks cracked rock)
2. Deep Sea (buoyancy): Octopus -> Bubble Helmet (dive)
3. Volcano Island (pressure): Lava Dragon -> Steam Jets (double jump)
4. Sky Islands (lift): Storm Eagle -> Glider Cape (glide)
5. Ice Peaks (heat): Frost Yeti -> Heat Boots (melt ice)
6. Robot City (magnetism): Mega Robot -> Magnet Gloves (pull steel, climb steel walls)
7. Crystal Temple (light), SECRET, needs tools from 3 areas -> Light Lens (reveals hidden walls/secrets)
8. Space Tower (gravity): final, Null

### Main story: "The clock that stopped"
The inventor Elio built the Great Engine that keeps nature's forces in balance, and Null, his robot companion.
Elio died long ago, peacefully, of old age. Null's memory chip broke: he believes Elio only went out and will come back.
So Null pulled out the force cores to stop time: if the day never ends, Elio will walk through the door like every sunset. That is why Dusk Town is stuck at sunset.
Along the journey Bolto finds the pieces of **Elio's goodbye letter** to Null, which Null never read.
Ending: Null reads the letter, accepts it, lets time move again, and for the first time in years **the sun rises**.

### Side characters and side stories
- Fizz: small bubble robot, Elio's helper, Bolto's companion, jokes and hints.
- Granny Shell: tortoise; 7 lost babies, one per area -> heart pieces; all 7 -> fast travel.
- Nova: rival explorer, Elio's granddaughter, becomes a friend, helps in the final.
- Moe: crab merchant whose shop moves with you; find his sunken cargo.
- Doodle: snail who draws and sells maps.

### Secrets
Fake walls, cracked walls, hidden rooms with Science Cards (one fact each), heart pieces (4 = +1 heart), letter pieces, golden-bolt room, secret boss.

### Side stories with optional bosses (approved 2026-12-04)
1. Sky Whales: wake 3 elder whales with sound -> boss Dark Abyss Whale -> ride whales (fast travel)
2. Lightning Knights: Elio's old guard robots, duels -> boss Captain Volt -> lightning dash
3. Pirate Crabs: Moe's treasure map pieces -> boss Admiral Crab on sunken ship -> Moe's best item
4. Comet Child: lost space creature, escort it home -> boss Meteor Golem -> star shard (Space Tower secrets)
5. Feuding Twins: fire salamander vs ice salamander, choose a side (secret: reconcile them) -> the other twin as boss
6. Thief Gull: stole Granny Shell's last baby -> boss Giant Gull in its nest
7. Baron Cog: rival inventor after the Great Engine, robot army in every area -> boss his giant machine
8. Echo Bats: give them back their echo -> boss Blind Moth Queen
9. Legendary boss: The First Storm (needs most side stories done)
Note: the game hero will NOT be Bolto (Bolto stays the YouTube channel). New hero TBD.
