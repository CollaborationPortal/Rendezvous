# Rendezvous: Art List

Art for the game in [PLAN.md](PLAN.md). It's split into 3 priorities, so start with Priority 1.

## How to use this list

- **Save every image to `Rendezvous/assets/`** with the exact filename shown. The code will use these names.
- **Each prompt = one style block + the subject.** Paste the style block named in the table in front of the subject text. In Cursor you can paste this whole file and say: *"Generate all Priority 1 images with GenerateImage. For each row, combine the named style block with the subject, and save it to Rendezvous/assets/ with that filename."*
- **Sizes** match Hunter Gatherer. Don't worry about exact pixels, because I'll resize and compress everything when building `embedded.js`.
  - **Portrait (3:4):** characters and cards, about 864×1152
  - **Wide (16:9):** backgrounds, minigame scenes, and the map, about 1280×720 (make the map 1920×1080 or bigger)
  - **Square (1:1):** icons, about 1024×1024
- **No text in any image.** Generated text comes out garbled, so the game adds all titles and labels.
- **Use the same look as Hunter Gatherer**, not Pioneer Trail or Corps of Discovery. Kids are cute storybook cartoon characters, and landscapes are soft painterly watercolor. Good references: `HunterGatherer/assets/char-hunter-k1.jpg` (characters), `card-campfire-stories.jpg` (scenes with people), and `bg-camp.jpg` (landscapes). Attach one of them as a style reference if Cursor allows it.
- **Reject and regenerate** anything on the checklist at the bottom.

---

## Style blocks

**STYLE-KID** (the 8 player characters)
> Cute storybook cartoon illustration of a single child about 10 years old, big round expressive brown eyes, rosy cheeks, warm happy smile, friendly and adventurous, three-quarter-length view from the knees up, painted in soft warm watercolor with fine pencil linework, plain warm cream parchment background with a subtle paper texture and no scenery, muted earthy palette of browns, tans, and soft greens with one accent color in the clothing. Historically accurate Rocky Mountain fur trapper clothing of 1827, sized for a child. No text, no letters, no signature, no frame.

**STYLE-SCENE-PEOPLE** (cards and backgrounds with people in them)
> Storybook cartoon illustration in soft warm watercolor with fine pencil linework on a cream parchment texture, characters drawn in a cute friendly cartoon style with big expressive eyes and round faces, gentle warm light, muted earthy palette of browns, sage greens, golds, and soft sky blue, cheerful and inviting for children ages 9 to 11, historically accurate details of the Rocky Mountain fur trade in 1827. No text, no letters, no words, no signature, no frame.

**STYLE-LANDSCAPE** (backgrounds and cards with no people)
> Soft painterly watercolor landscape on warm cream parchment, golden natural light, gentle storybook realism, muted earthy palette of sage green, wheat gold, warm browns, and soft blue, the Rocky Mountains of northern Utah, southern Idaho, and western Wyoming in 1827 with no roads, buildings, or fences. No people unless described, no text, no letters, no signature, no frame.

**STYLE-ANIMAL** (cards that are mainly animals)
> Soft watercolor illustration on warm cream parchment, gentle storybook realism with accurate natural detail, a slightly friendly expression, muted natural colors, warm light. No text, no letters, no signature, no frame.

**STYLE-OBJECT** (icons)
> A single object centered on a plain warm cream parchment background with a soft shadow beneath it, three-quarter view, cute storybook watercolor and colored-pencil illustration, muted earthy palette, fine ink linework, bold simple shapes that read clearly at small sizes. No text, no letters, no other objects.

**STYLE-MAP** (the board)
> Illustrated storybook map in soft watercolor on warm cream parchment, bird's-eye view, muted earthy palette of sage green, wheat gold, warm browns, and soft blue rivers and lakes, fine ink linework for rivers and mountains, small painted pine trees and hills, friendly and simple for children. No text, no labels, no place names, no compass lettering, no legend, no game spaces, no dotted paths, no frame.

---

## Priority 1: needed for the first playable version (24 images)

### Characters (all 3:4, STYLE-KID)
Everyone is a trapper, so give every child at least one trapper item: a powder horn on a strap, a possibles bag (small leather shoulder bag), or a knife in a sheath. Keep skin tones and hair varied across the 8.

| File | Subject |
|---|---|
| `char-trapsetter.jpg` | **Girl, Trap Setter.** Light skin with freckles, red-brown hair in two braids under a soft brown wool cap. Fringed buckskin shirt, wool leggings, moccasins. She proudly holds up a small steel leg-hold trap (open jaws, chain hanging down) in one hand and a peeled willow stick in the other. |
| `char-sharpshooter.jpg` | **Girl, Sharpshooter.** Medium brown skin, dark curly hair tied back with a leather thong. Long hooded wool capote coat in cream with a blue stripe near the hem, tied with a red sash. She holds a long flintlock rifle upright beside her (wooden stock, taller than she is), with a powder horn and shot pouch across her chest. |
| `char-scout.jpg` | **Girl, Scout.** Warm olive-tan skin, long straight black hair in one braid, wide-brimmed floppy felt slouch hat. Fringed buckskin shirt and leggings. She shades her eyes with one hand as if looking far away and holds a small brass pocket compass in the other. A spyglass hangs at her belt. |
| `char-trader.jpg` | **Girl, Trader.** Deep brown skin, hair wrapped in a bright red and yellow cotton kerchief. Fringed buckskin dress-length hunting shirt over leggings, moccasins. She holds a folded wool blanket (cream with colored stripes at the ends) and a small string of blue glass trade beads, making a friendly hand gesture as if talking in sign language. |
| `char-campkeeper.jpg` | **Boy, Camp Keeper.** Light tan skin, shaggy sandy-blond hair. Rolled-up linen shirt sleeves, leather vest, wool trousers, moccasins. He holds a round willow-branch hoop with a brown fur pelt stretched and laced inside it, and has a small iron scraping tool in his other hand. |
| `char-wrangler.jpg` | **Boy, Horse Wrangler.** Medium-dark brown skin, short black hair, a fur cap with a little tail of fur at the back (not a raccoon tail with stripes). Fringed buckskin shirt, wool leggings, moccasins. He holds a coiled rawhide rope over one shoulder and a simple rope halter in his hand, grinning. |
| `char-riverrunner.jpg` | **Boy, River Runner.** Warm reddish-brown skin, black hair cut to the jaw. Knit red wool cap like a French-Canadian boatman, loose linen shirt, colorful woven sash at the waist, leggings rolled up to the knee and wet. He holds a wooden canoe paddle upright beside him. |
| `char-storyteller.jpg` | **Boy, Storyteller.** Pale skin with pink cheeks, messy dark brown hair, a battered wide felt hat pushed back. Wool capote coat in gray-blue. One arm is thrown out wide as if telling a giant tall tale, mouth open mid-story, eyebrows raised, holding a tin cup in the other hand. |

### Board and backgrounds
| File | Ratio | Style | Subject |
|---|---|---|---|
| `board-map.jpg` | 16:9, large | MAP | Beaver country of the Rocky Mountains, seen from above. **Center:** a long green valley (Cache Valley) with a river winding through it. **Right of center:** a large bright turquoise-blue lake (Bear Lake) between mountains. **Lower left:** a huge pale, salty lake with white shores (Great Salt Lake). **Lower middle:** a river flowing out of the mountains west toward the salt lake (Weber River), with a small green mountain basin beside it. **Far right:** a wide river flowing south through sagebrush plains (Green River). **Top:** a big river curving across lava-rock plains (Snake River). Snowy mountain ranges run between the valleys (Wasatch range down the middle, Uinta range lower right). Many small creeks with tiny beaver dams. Leave wide, open, uncluttered strips along the rivers and valleys so game spaces and trails can be drawn on top. |
| `bg-title.jpg` | 16:9 | SCENE-PEOPLE | A cheerful group of 4 kid trappers (2 girls, 2 boys) in buckskin and capotes, leading two loaded pack mules along a mountain stream at sunrise, pine trees and snowy peaks behind them, a beaver swimming in the stream with its head above the water. Leave the upper-middle sky fairly empty for the game title. |
| `bg-winter-camp.jpg` | 16:9 | SCENE-PEOPLE | Winter camp in a snowy sheltered valley: a few small hide lodges and a brush-and-log shelter with smoke rising, a campfire, kid trappers bundled in capotes and fur caps warming their hands, horses with blankets under cottonwood trees, deep snow and a frozen creek, soft blue evening light. |
| `bg-rendezvous.jpg` | 16:9 | SCENE-PEOPLE | The 1827 summer rendezvous at the south end of Bear Lake, Utah: a wide grassy meadow beside a bright turquoise lake, dozens of Shoshone hide tipis and trappers' canvas lean-tos spread across the meadow, hundreds of horses grazing, a row of white canvas trade tents, a small brass cannon on two wooden wheels, people visiting and trading, mountains behind, festive sunny summer day. Shoshone people in accurate 1820s clothing (fringed hide dresses and shirts, blankets, braided hair), drawn respectfully in the same friendly cartoon style. |

### Main minigame
| File | Ratio | Style | Subject |
|---|---|---|---|
| `mini-stream.jpg` | 16:9 | LANDSCAPE | **Used for "Set Your Traps":** players tap the best spot on this picture, so all five spots must be clearly separate and easy to see. A mountain stream seen from the bank, flowing left to right. **Left third:** a beaver dam of sticks and mud holding back a calm pond, with a dome-shaped beaver lodge of sticks in the pond. **Center:** a smooth muddy beaver slide running from the grassy bank down into shallow, calm, clear water, with a few chewed, pointed tree stumps beside it. **Right third:** fast, deep, foamy water rushing over rocks. **Foreground:** a dry grassy bank with no water. **Background:** tall pines on a high rocky ledge far from the water. Willows and aspens. No animals, no people, no traps. |

### Icons (all 1:1, STYLE-OBJECT)
| File | Subject |
|---|---|
| `icon-pelt.jpg` | A brown beaver pelt stretched flat and round inside a willow-branch hoop, laced with rawhide. The game's main score icon, so make it bold and simple. |
| `icon-trap.jpg` | A small steel leg-hold trap with open jaws and a short chain. |
| `icon-supplies.jpg` | A curved cream-colored powder horn on a leather strap, with a small leather shot pouch. |
| `icon-beaver.jpg` | A cute, chubby cartoon beaver sitting up, facing forward, with its flat paddle tail visible. Used to show how many beaver are left on a stream. |
| `icon-dice.jpg` | A single wooden die, carved and slightly worn, with dot pips, sitting on a cream background. |

### Cards (all 3:4)
| File | Style | Subject |
|---|---|---|
| `card-set-traps.jpg` | SCENE-PEOPLE | A kid trapper wading knee-deep in a calm stream at dawn, leaning down to set a steel trap underwater near the bank, with a peeled willow stick pushed into the mud above it. Mist on the water, a beaver lodge in the background. |
| `card-grizzly.jpg` | ANIMAL | A large grizzly bear standing on its hind legs at the edge of a willow thicket by a stream, looking surprised and grumpy rather than vicious. No blood, no people. |
| `card-icy-water.jpg` | SCENE-PEOPLE | A kid trapper standing in an icy stream with frost on the willows, shivering with chattering teeth and a comic "brrr" expression, breath visible in the cold air. |
| `card-shoshone-village.jpg` | SCENE-PEOPLE | A Shoshone summer village of hide tipis in a green valley by a river, Shoshone families and a kid trapper sitting together trading, a beaver pelt and a wool blanket on the grass between them, horses nearby. Respectful, warm, friendly. Accurate 1820s Shoshone clothing, no feathered war bonnets. |
| `card-salt-lake.jpg` | SCENE-PEOPLE | A young adult trapper (Jim Bridger, about 20, buckskins, dark hair) kneeling at the white salty shore of a huge pale-blue lake, tasting the water from his hand with a funny puckered "salty!" face. Islands and mountains in the distance. |
| `card-stretch-pelts.jpg` | SCENE-PEOPLE | A trappers' camp by a stream with several brown beaver pelts stretched on round willow hoops leaning against a log to dry in the sun, and a kid trapper scraping a pelt with a small tool. |

---

## Priority 2: Part 2 (the rendezvous) and more events (19 images)

### Contests (all 16:9, used as minigame backgrounds)
| File | Style | Subject |
|---|---|---|
| `contest-footrace.jpg` | LANDSCAPE | A wide flat grassy racecourse beside Bear Lake with a finish line marked by two stakes and a rawhide rope, a crowd of tipis and trade tents far in the background. Leave the lower half open for runners drawn by the game. No people. |
| `contest-shooting.jpg` | LANDSCAPE | A shooting range at the rendezvous: a wide meadow with a large flat wooden board propped against a dirt bank in the middle distance, a plain round painted target on it (simple rings, no numbers). Mountains behind. No people. |
| `contest-horserace.jpg` | LANDSCAPE | A long grassy meadow racecourse stretching to the right along the lake shore, with a few fallen logs across the course to jump, flags made of cloth tied on poles. No people, no horses. |
| `contest-tomahawk.jpg` | LANDSCAPE | A thick round slice of a cottonwood log standing on end as a throwing target, with a plain painted circle on its face, on a grassy meadow in front of trade tents. No people, no axes in the target. |
| `contest-talltale.jpg` | SCENE-PEOPLE | Evening at the rendezvous: a grown-up mountain man with a big beard and a fur cap (Jim Bridger, about 23) waving his arms while telling a tall tale by the campfire, with a group of wide-eyed kid trappers and Shoshone kids listening. Above them, the story appears as a faint dreamy cloud showing a stone bird singing on a stone tree. Same composition idea as Hunter Gatherer's `card-campfire-stories.jpg`. |

### Rendezvous screens
| File | Ratio | Style | Subject |
|---|---|---|---|
| `bg-cannon.jpg` | 16:9 | SCENE-PEOPLE | A small brass cannon on two wooden wheels firing a big harmless puff of white smoke over Bear Lake, as a dusty young trapper (Jedediah Smith, about 28, tall, thin, a scar near his ear and eyebrow, clean-shaven) rides into camp on a tired horse. Trappers and Shoshone people cheer and wave hats. |
| `bg-trade-tents.jpg` | 16:9 | SCENE-PEOPLE | Inside an open white canvas trade tent: stacked wool blankets, kegs, iron kettles, rows of steel traps, knives, bolts of red cloth, strings of blue beads, sacks of coffee and sugar. Outside, a line of pack mules that just arrived after a very long trip, and a trapper unloading bundles of beaver pelts. |
| `bg-end.jpg` | 16:9 | SCENE-PEOPLE | The end of the rendezvous: kid trappers waving goodbye as a long line of pack mules loaded with bundled pelts heads east over a grassy pass toward the sunrise. |

### The pelt's journey (end screen, all 16:9, LANDSCAPE unless noted)
| File | Style | Subject |
|---|---|---|
| `journey-mules.jpg` | LANDSCAPE | A pack mule train carrying square bundles of pelts across a wide sagebrush plain toward distant mountains. |
| `journey-riverboat.jpg` | LANDSCAPE | A long wooden keelboat loaded with bundled pelts floating down the wide muddy Missouri River, cottonwood trees on the banks. |
| `journey-hatshop.jpg` | SCENE-PEOPLE | A cozy 1820s hatmaker's workshop: a cheerful hatter shaping a soft felt hat on a wooden hat block, finished tall top hats on shelves, a beaver pelt on the workbench. |
| `journey-hat.jpg` | OBJECT (1:1) | A tall, dark brown felt beaver top hat from the 1820s, slightly flared crown, narrow curled brim. |

### More event cards (all 3:4)
| File | Style | Subject |
|---|---|---|
| `card-provost.jpg` | SCENE-PEOPLE | A friendly grown-up French-Canadian trapper (Etienne Provost, about 40, stocky, dark mustache, red knit cap) pointing up a valley to show a kid trapper a good stream. |
| `card-ogden-brigade.jpg` | SCENE-PEOPLE | A big trapping brigade of the Hudson's Bay Company passing through a valley: many horses, trappers, and their families, led by a sturdy grown-up man in a dark coat and round hat (Peter Skene Ogden). A kid trapper watches from a hill, looking worried about their stream. |
| `card-trap-lost.jpg` | SCENE-PEOPLE | A kid trapper on a stream bank reaching out in dismay as a steel trap and its chain tumble away in a fast current. |
| `card-river-crossing.jpg` | SCENE-PEOPLE | Two kid trappers and a pack horse crossing a wide river, the kids paddling a small round bull boat (bison hide stretched over a willow frame) with bundles of pelts inside. |
| `card-trapped-out.jpg` | LANDSCAPE | A quiet, empty stream with an old abandoned beaver dam that has a gap broken in it, a sagging empty lodge, and chewed old stumps. Slightly gray and faded colors. Used when a stream runs out of beaver. |
| `card-winter-stories.jpg` | SCENE-PEOPLE | Kid trappers huddled in blankets around a fire inside a cozy hide lodge during a snowstorm, one telling a story with a shadow puppet of a bear on the lodge wall. |
| `card-hungry.jpg` | SCENE-PEOPLE | A kid trapper looking sadly into an empty iron cooking pot in the snow, with an empty food bag beside them and a growling-stomach expression. |

---

## More stream scenes for "Set Your Traps" (10 images)

The game picks a random stream picture each time, so players have to look for beaver sign instead of tapping the same spot. After these are made, I'll map the tap spots on each one.

**Use STYLE-LANDSCAPE plus the STREAM RULES below, then the scene.** All are 16:9 and save to `Rendezvous/assets/` with the filename shown.

**STREAM RULES** (paste after STYLE-LANDSCAPE for every scene)
> A mountain stream scene seen from eye level on the bank, used for a children's game where players tap the best place to set a beaver trap. Every feature described must be large, clearly visible, and well separated from the others, at least one fifth of the picture's width apart. Beaver sign (dams, lodges, chewed pointed stumps, fresh-cut branches) must sit right at the edge of calm, shallow, clear water. Fall or spring only, no snow on the ground and no ice. No animals, no people, no traps, no beaver slides or mud chutes, no buildings, no text.

| File | Scene | Spots the game will use |
|---|---|---|
| `mini-stream-02.jpg` | **Aspen pond.** A wide, calm pond fills the right half of the picture, with a big dome-shaped beaver lodge of sticks standing in it right of center. In the lower middle, at the pond's edge, a cluster of chewed, pencil-pointed aspen stumps with wood chips around them. The left third is a dry, open sagebrush hillside with no water. A tall rocky cliff rises in the upper left. Golden fall aspens. | ✅ shallow water by the stumps · ✅ shallow water beside the lodge · ✗ dry sagebrush · ✗ cliff top · ✗ deep middle of the pond |
| `mini-stream-03.jpg` | **Meadow creek with a dam.** A narrow creek winds from the back left to the front right. In the middle distance at center, a long beaver dam of sticks and mud crosses the creek, with calm water pooled behind it. Below the dam, in the right foreground, the creek tumbles fast and white over rocks. The left foreground is dry green meadow far from the creek. A tall pine with long branches stands in the upper right. | ✅ calm water just above the dam · ✗ fast water below the dam · ✗ dry meadow · ✗ high in the pine branches |
| `mini-stream-04.jpg` | **Little waterfall.** On the left, a small waterfall pours into a deep, dark, churning pool. On the right, a calm, shallow side channel lined with willows, with chewed willow stems poking up along its edge and a floating pile of fresh-cut green branches (a beaver food pile) near the right edge. A large flat dry boulder sits in the center foreground. | ✅ shallow water by the food pile · ✅ shallow water by the chewed willows · ✗ under the waterfall · ✗ on top of the dry boulder |
| `mini-stream-05.jpg` | **River with a beaver canal.** A wide, slow river runs across the back of the picture. A narrow, straight channel of water dug by beavers leads from the river through the grass toward the lower left, ending beside a few freshly cut aspen stumps. On the right, a steep, high dirt cut-bank stands far above the water. The middle of the river is deep and dark blue. | ✅ shallow end of the canal by the stumps · ✗ top of the high cut-bank · ✗ deep middle of the river · ✗ dry grass between the canal and the bank |
| `mini-stream-06.jpg` | **Bank lodge.** A large beaver lodge of sticks and mud is built into the far bank on the left side, with calm water in front of it. In the middle, a fast, rippling riffle runs over stones. On the right, a quiet shallow cove with three chewed, pointed stumps at its edge. The foreground is a dry, dusty horse trail. Spring green grass and new leaves. | ✅ calm water in front of the lodge · ✅ shallow cove by the stumps · ✗ fast riffle · ✗ dusty trail |
| `mini-stream-07.jpg` | **Stair-step dams.** Two small beaver dams step down the picture from upper right to lower left, each holding back its own calm pond. The left edge is a dry, rocky slope. A snowy mountain peak rises in the background (snow only on the peak). In the lower right, a steep drop where water spills fast over a rock ledge. | ✅ calm water behind the upper dam · ✅ calm water behind the lower dam · ✗ dry rocky slope · ✗ fast spill over the rock ledge |
| `mini-stream-08.jpg` | **Willow flats.** Shallow, winding channels of water weave between thick willow bushes. One channel on the left-center has a small beaver dam with chewed willow stems beside it. In the far center, a wide, deep lake. On the right, a fast creek rushes into the lake. The lower right foreground is a dry gravel bar of round stones. | ✅ calm water at the small dam · ✗ deep open lake · ✗ fast creek · ✗ dry gravel bar |
| `mini-stream-09.jpg` | **Red-rock canyon.** Steep red-rock canyon walls rise on both sides. In the center, the stream rushes through foamy rapids. In the lower left, a calm, shallow pool sits behind a beaver dam, with chewed cottonwood stumps on its bank. High on the right canyon wall, a narrow rock ledge far above the water. | ✅ calm pool by the dam and stumps · ✗ rapids · ✗ high rock ledge · ✗ dry sand at the foot of the canyon wall |
| `mini-stream-10.jpg` | **Felled cottonwood.** A slow river lined with big cottonwood trees. In the middle of the river, a beaver lodge on a small island of sticks, surrounded by deep water. In the lower right foreground, a cottonwood tree that beavers have gnawed down lies with its top in the shallow water, with a chewed, pointed stump on the bank beside it. The left side is dry, grassy flat ground with sagebrush. Warm early-morning light. | ✅ shallow water by the fallen tree · ✗ deep water around the island lodge · ✗ dry sagebrush flat · ✗ up on the tall cottonwood trunk |
| `mini-stream-11.jpg` | **High meadow in spring.** A high mountain meadow with a small stream. On the far right, a beaver dam holds back a calm pond in the center-right, with fresh-cut branches stuck in the mud at its edge. On the left, a steep, fast snowmelt cascade splashes down rocks. The left foreground is dry ground covered with wildflowers. A tall dead tree snag stands at top center. | ✅ calm pond edge by the cut branches · ✅ calm water by the dam · ✗ snowmelt cascade · ✗ dry wildflower meadow · ✗ top of the dead snag |

**Check before saving:** you should be able to point to every ✅ and ✗ spot in the table without hunting for it. If a dam, lodge, or stumps came out tiny or hidden, regenerate.

---

## New horse race (11 images)

The horse race becomes a side-scrolling runner: the horse gallops in place on the left, the scenery scrolls past, logs roll toward the horse, and the player presses Space (or taps) to jump. It speeds up near the end. The player's own character rides the horse.

**How these work:**
- The horse is drawn **with an empty saddle and no rider**. Each character has a separate **rider picture**, and the game places the player's rider on the saddle and bobs it with the gallop.
- The horse is **one sprite sheet** in a grid: 8 running frames and 3 jumping frames. The game shows one frame at a time to animate it.
- Image tools can't make true transparency, so sprites go on a **flat, pure green background (#00FF00)**. I'll remove the green in the build. Nothing on the horse, riders, or log should be green, and there should be no shadow on the background.
- The game draws the scrolling hills, track, and logs itself, so the log and hills pictures are optional.

**STYLE-SPRITE** (horse, riders, and log)
> Cute storybook cartoon illustration, soft warm watercolor with fine pencil linework, matching a children's game about Rocky Mountain fur trappers in 1827. Exact side view, facing right. Flat solid pure green background (#00FF00) with nothing else on it: no ground, no shadow, no scenery. No green anywhere on the subject. No text.

### Horse, log, and scenery

The first horse sheets came out cropped (the hooves were cut off along the bottom), because image tools trim very wide pictures. So the horse is now **one square picture with every frame in a grid**, which also keeps the running and jumping horse identical.

| File | Ratio | Style | Subject |
|---|---|---|---|
| `sprite-horse.png` | 1:1 (1024×1024) | SPRITE | **Sprite sheet in a grid of 4 columns and 3 rows, 12 equal cells, with clear green space between every cell.** The same brown horse in every cell: white blaze, black mane and tail, an empty brown leather saddle on a red-and-cream striped saddle blanket. **No rider.** Every horse is the same size and **fits completely inside its cell with green space on all four sides, including below the hooves.** **Rows 1 and 2 (8 cells, left to right, top row first):** a smooth gallop cycle; the body stays at the same height and only the legs, mane, and tail change, with the legs clearly in a different position in each cell. **Row 3:** cell 1 rearing up to take off, cell 2 stretched out flat in mid-air with legs tucked, cell 3 landing with front hooves reaching down, cell 4 empty green. |
| `sprite-log.png` | 1:1 (1024×1024) | SPRITE | *(Optional: the game draws a log for now.)* A single fallen log lying on its side, seen from the side: rough brown bark, one cut end showing tree rings facing the viewer, centered with green space all around. |
| `race-hills.png` | 16:9 | LANDSCAPE | *(Optional: the game draws layered hills for now.)* Rolling golden hills and distant blue mountains under a warm summer sky, a few pine trees, no people or tents. The left and right edges should match so it can scroll endlessly. |

**Check the horse sheet:** every hoof and the tail tip should be fully inside its cell, and the 8 gallop horses should all be the same size. Delete the old `sprite-horse-run.png` and `sprite-horse-jump.png` when the new sheet is in.

### Riders (one per character, all 1:1, about 1024×1024, STYLE-SPRITE)

**Use STYLE-SPRITE plus the RIDER RULES below, then the character.** Attach the character's `char-*.jpg` as a reference if you can, so the face and clothes match.

**RIDER RULES** (paste after STYLE-SPRITE for every rider)
> One child about 10 years old sitting astride an invisible horse, seen exactly from the side and facing right: the same character as the reference picture, with the same face, hair, and clothes. Show the whole child from head to foot in a riding pose: sitting upright and leaning slightly forward with a big happy smile, both hands held out in front at waist height as if holding reins (no reins drawn). The near leg (the one facing the viewer) bends at the knee and hangs straight down, as if along a horse's side, with the moccasin foot at the bottom pointing forward as if resting in a stirrup. The far leg is hidden. The seat and thighs form a flat line at hip level, as if sitting on a saddle. Centered in the square with empty green space all around, including below the foot. No horse, no saddle, no stirrup, no props in the hands.

**What changed:** the first riders stopped at the hips, so they had no legs on the horse. These show the near leg hanging down the horse's side. Keep the same filenames and replace the old riders.

| File | Character |
|---|---|
| `rider-trapsetter.png` | **The Trap Setter (girl):** light skin with freckles, red-brown hair in two braids under a soft brown wool cap, fringed buckskin shirt. |
| `rider-sharpshooter.png` | **The Sharpshooter (girl):** medium brown skin, dark curly hair tied back with a leather thong, cream hooded wool capote coat with a blue stripe and a red sash, powder horn on a strap across her chest. |
| `rider-scout.png` | **The Scout (girl):** warm olive-tan skin, long straight black hair in one braid, wide-brimmed floppy felt slouch hat, fringed buckskin shirt. |
| `rider-trader.png` | **The Trader (girl):** deep brown skin, hair wrapped in a bright red and yellow cotton kerchief, fringed buckskin hunting shirt, a string of blue glass trade beads around her neck. |
| `rider-campkeeper.png` | **The Camp Keeper (boy):** light tan skin, shaggy sandy-blond hair, linen shirt with rolled-up sleeves under a leather vest. |
| `rider-wrangler.png` | **The Horse Wrangler (boy):** medium-dark brown skin, short black hair, brown fur cap with a little tail of fur at the back, fringed buckskin shirt, coiled rawhide rope over one shoulder. |
| `rider-riverrunner.png` | **The River Runner (boy):** warm reddish-brown skin, black hair cut to the jaw, red knit wool cap, loose linen shirt with a colorful woven sash at the waist. |
| `rider-storyteller.png` | **The Storyteller (boy):** pale skin with pink cheeks, messy dark brown hair, battered wide felt hat pushed back, gray-blue wool capote coat. |

**Check each rider:** it should look like the same kid as their character card, face right, and show one leg bent at the knee with the foot hanging straight down. If one comes out badly, the game can show that character's round portrait above the saddle instead, so the race still works.

---

## Priority 3: nice to have (8 images)

| File | Ratio | Style | Subject |
|---|---|---|---|
| `card-beaver-lodge.jpg` | 3:4 | ANIMAL | A family of beavers at their stick lodge in a calm pond, one carrying a leafy aspen branch in its mouth, one kit peeking out. |
| `card-beaver-dam.jpg` | 3:4 | LANDSCAPE | A long curved beaver dam of sticks and mud holding back a mirror-calm pond in a mountain meadow. |
| `card-pack-pelts.jpg` | 3:4 | SCENE-PEOPLE | Two kid trappers pressing flat dried beaver pelts into a square bundle with a log press and tying it with rawhide. |
| `card-beckwourth.jpg` | 3:4 | SCENE-PEOPLE | A friendly grown-up Black mountain man (Jim Beckwourth, about 28, buckskins, long hair) on horseback beside a river, waving. Dignified and heroic. |
| `card-jedediah-grizzly.jpg` | 3:4 | SCENE-PEOPLE | Comic, not scary: a young grown-up trapper (Jedediah Smith) sitting on a log with a bandage wrapped around his head, while his friend (Jim Clyman) carefully stitches with a needle and thread. Both smiling bravely. No blood. |
| `bg-spring.jpg` | 16:9 | LANDSCAPE | Spring thaw in a mountain valley: ice breaking up on a creek, green grass pushing through melting snow, aspens with new leaves. Shown when the spring hunt starts. |
| `bg-fall.jpg` | 16:9 | LANDSCAPE | Fall in a mountain valley: golden aspens, a calm beaver pond reflecting red and gold leaves, the first dusting of snow on the peaks. Shown when the fall hunt starts. |
| `card-felt-hat.jpg` | 3:4 | SCENE-PEOPLE | A fancy 1820s city street with a cartoon gentleman proudly tipping a tall beaver felt top hat. |

---

## Checklist: reject and regenerate if you see any of these

- **Text** of any kind: letters, numbers on the targets, signatures, labels.
- **Coonskin caps** (raccoon tail with rings). Those belong to Davy Crockett stories, not Rocky Mountain trappers.
- **Cowboy hats, revolvers, lever-action rifles, cowboy boots, jeans, or metal buckles.** Those all came later. Guns must be long single-shot flintlock rifles.
- **Log cabins, fences, roads, or towns** on the map or in the mountain scenes. In 1827 there were none in this country.
- **Feathered war bonnets** or Native people shown as a costume or a threat. Shoshone people should look like real people visiting, trading, and celebrating.
- **Adult-looking player characters.** The 8 characters must look about 10, in the same style as Hunter Gatherer's kids.
- **Dead animals, blood, or animals caught in traps.** Pelts are shown only as flat, stretched, or bundled furs.
- **Drinking or gambling** at the rendezvous scenes.
- **Fur coats.** Beaver fur went into felt hats, so don't show anyone wearing a beaver fur coat.
