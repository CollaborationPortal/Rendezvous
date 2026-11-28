# Rendezvous: A Mountain Man Season — Game Plan (draft proposal)

A game for ages 9–11, played alone or by 1–4 players taking turns on one device. Each player is a young trapper working the Rocky Mountains for one season, from the **1826 rendezvous in Cache Valley** to the **1827 rendezvous at Bear Lake**. Both places are in Utah.

The game has two parts:
1. **The trapping season** (board game): collect as many **fur pelts** as you can.
2. **The rendezvous** (minigame festival): trade your pelts and compete in mountain man contests.

The player with the most fur pelts at the end wins.

It's built like the other games: one `game-src.html` with art in `assets/`, published to GitHub Pages and the Google Site through the Apps Script build. The **art style matches Hunter Gatherer**: kid characters in a storybook cartoon style on cream parchment (see section 7).

**Naming:** the game calls the trappers' main resource **fur pelts**. The facts still say plainly that they were beaver pelts, because the beaver is the reason the trade existed.

---

## 1. Goals

**Players should come away knowing:**
1. **Why:** Beaver fur was felted into fashionable hats in the eastern United States and Europe. That demand sent trappers into the Rockies.
2. **How trapping worked:** Trappers worked streams in spring and fall, when fur was thickest. In winter they camped, and in summer they met at the rendezvous.
3. **The rendezvous:** Each summer from 1825 to 1840, trappers, traders, and Native nations met in the mountains. Trappers traded pelts for a year of supplies, and everyone raced, shot, and told stories.
4. **Who was there:** Mountain men came from many backgrounds, including French-Canadian, Black, Iroquois, and Mexican trappers. Native nations, especially the Shoshone, Flathead (Salish), Nez Perce, and Bannock, were trading partners. Many trappers married Native women, and those women did much of the work of preparing pelts.
5. **Why it ended:** Beaver were trapped out of many streams, and by the late 1830s silk hats replaced beaver hats. Mountain men then became guides for the wagon trains, which connects to Pioneer Trail.

**Play targets:**
- 25–35 minutes for 4 players, about 15 minutes solo. Part 1 is about two-thirds of the time.
- A fixed number of rounds, so a teacher knows how long it takes.
- No popup longer than 2–3 short sentences.

---

## 2. Part 1: The trapping season

### The calendar
Part 1 is **9 rounds**. Every player takes one turn per round. A season bar along the top shows where you are:

| Rounds | Season | What happens |
|---|---|---|
| 1–4 | **Fall hunt** | Trap streams. Fur is prime (thick) because winter is coming. |
| 5 | **Winter camp** | Streams freeze. Nobody moves. Each player draws a Winter card (stories, cold, trading with a Shoshone village, a hungry spell). |
| 6–9 | **Spring hunt** | Ice melts and trapping starts again. |
| — | **To the rendezvous!** | Everyone rides to Bear Lake. Part 2 starts. |

A fixed calendar means nobody waits for slow players, and it teaches that trappers only worked part of the year.

### The map
One illustrated map of beaver country (northern Utah, southern Idaho, and western Wyoming), with spaces drawn on top by x/y coordinates like Hunter Gatherer's `PATH_POS`. Unlike Hunter Gatherer's single path, the trails **branch**, so players pick which streams to work.

- **Start:** Cache Valley (1826 rendezvous).
- **Streams to trap:** Bear River, Weber River, Ogden's Hole, Green River, Snake River country, Blacks Fork, and a few small unnamed creeks. A label shows each name only after a player visits.
- **Other spaces:** event (❗), Native village (trading and help), landmark (fact card), hazard.

### Trails go both ways
The trails form a network, not a single path. After rolling, the game lights up every space exactly that many steps away (without doubling back within one move), and the player taps one on the map or picks it from a list. Players can head off in different directions and come back later.

### A turn
1. **Choose:** **Move** (roll and walk along the trail) **or Stay and trap** the stream you're on again.
2. **Resolve** the space you're on. On a stream, that's the **Set Your Traps** minigame.

### Beaver count (the big idea)
Each stream starts with **4 beaver** (shown as a number on the stream space). Every successful trapping removes 1. At 0 the stream is **trapped out** and pays nothing for the rest of the game. Spring doesn't refill it.

- That makes "Stay or move on?" a real choice, and players who crowd the same stream run it dry.
- **Fact shown the first time a stream empties:** "Trappers caught so many beaver that whole streams ran empty. The Hudson's Bay Company even tried to trap out the Snake River country on purpose to keep American trappers away."
- **End screen fact:** beaver came back after trapping ended, and they still live in Utah's rivers today.

### Resources
| Resource | Icon | Used for |
|---|---|---|
| **Fur pelts** | bundled pelt | Score. Also spent at the rendezvous. |
| **Traps** | steel trap | You start with 3. Each trap is one try in the minigame. Losing traps hurts, and you can get one back at a Native village or from a passing trapper. |
| **Supplies** | powder horn | Paying for hazards. Running out costs pelts ("you trade pelts to a passing trapper for food"). |

### Event cards (sample)
- **Grizzly!** Jedediah Smith was attacked by a grizzly in 1823, and his friend Jim Clyman sewed his ear back on. Escape minigame (tap fast) or lose 2 pelts.
- **Icy water.** Trappers waded into freezing streams at dawn to set traps. Lose a turn warming up, unless you're the Camp Keeper.
- **Trap stolen by the current.** Lose 1 trap.
- **A lake of salt water!** Jim Bridger was one of the first trappers to see the Great Salt Lake. He tasted it and thought he'd reached the Pacific Ocean. Gain a landmark card.
- **Etienne Provost passes by.** Provo is named after him. He tells you about a good stream: move 2 spaces free.
- **Peter Skene Ogden's brigade.** A Hudson's Bay Company trapper (Ogden, Utah is named after him) is working the same valley. The stream you're on loses 1 beaver.
- **Shoshone village.** Trade 1 pelt for supplies, or get directions to an untouched stream.
- **Stretch and dry your pelts.** Pelts were scraped and stretched on willow hoops to dry. Tap-to-scrape minigame: +1 pelt if you finish in time.

**Rule carried over from Corps of Discovery:** Native nations are never hazards. Their spaces are trade, help, and directions.

---

## 3. Part 2: The rendezvous (Bear Lake, summer 1827)

The board fades into a big rendezvous camp scene by the lake: tipis, trappers' lodges, horses, the traders' tent. Each part below is a short screen.

### 1. Arrival
- Players arrive in order of pelts (most first). **Real event:** the 1827 traders brought a small cannon on wheels all the way from St. Louis. When Jedediah Smith rode in from his trip to California, the camp fired it to celebrate. A cannon boom plays on this screen.

### 2. The traders' tents (one fact screen, no buying)
- A short screen shows the supply train's goods (traps, powder and lead, knives, blankets, coffee, sugar) with one fact: goods were hauled about 1,200 miles from St. Louis by pack mule, so they cost far more in the mountains. Nobody spends pelts here.

### 3. The contests
Five contests. Every player plays each one, passing the device around. **Prizes:** 1st place 2 pelts, 2nd place 1 (ties share a place). Prizes are kept small so the trapping season still decides most games. **Solo:** beat a target score ("the fastest runner in camp") for 2 pelts.

| Contest | Mechanic | Accuracy note |
|---|---|---|
| **Foot race** | Tap fast against rival runners | Foot races are well recorded at rendezvous |
| **Shooting match** | Tap the target as it sways, 5 shots, rings score | Shooting matches were a favorite. Rifles were the trappers' most important tool. |
| **Horse race** | Side-scrolling runner: the horse gallops in place with the player's own rider on it, logs roll in, press Space (or tap) to jump; hitting a log slows you, and the last stretch speeds up | Horse races were common, and Native riders often won them |
| **Tomahawk throw** | Release when the spinning tomahawk lines up with the target | A favorite at rendezvous reenactments today. Old accounts mention it much less than racing and shooting, and its fact card says exactly that. |
| **Tall Tale or True?** | A story is told; tap **True** or **Tall Tale**. 6 questions. | Jim Bridger was famous for tall tales |

**Tall Tale or True? samples:**
- Bridger said he found a petrified forest where petrified birds sang petrified songs. → **Tall tale**
- A grizzly tore off Jedediah Smith's ear, and his friend sewed it back on. → **True**
- Trappers used a smelly oil from beavers to lure other beavers to their traps. → **True** (castoreum)
- Bridger said a canyon echo was so slow he shouted "Get up!" at bedtime and it woke him in the morning. → **Tall tale**
- Jim Beckwourth was born enslaved, became a famous trapper, and lived with the Crow people. → **True**
- Mountain men sent their pelts to St. Louis to be made into fur coats. → **Tall tale.** They were made into felt hats.

### 4. End screen
- **Podium** by fur pelts.
- **"Where did your pelts go?"** An animation follows a pelt from Bear Lake by pack mule to St. Louis, then by boat east, then to a hatmaker, and ends as a tall felt hat.
- **"What happened next":** by 1840 the beaver were scarce and silk hats were in fashion. The last big rendezvous was in 1840. Jim Bridger built Fort Bridger and guided wagon trains, and the pioneers in Pioneer Trail followed trails the mountain men had found.

---

## 4. Characters

**8 kid trappers: 4 girls and 4 boys,** drawn in Hunter Gatherer's kid style (not portraits of real people). Everyone is a trapper, and each has one specialty bonus that uses the same `role` and `guard` system as Hunter Gatherer's cards. Each character has one look. Real mountain men appear on cards and in facts instead.

| Character | Specialty | Bonus | Art file |
|---|---|---|---|
| Girl | **Trap Setter** 🪤 | Every trap she sets in a good spot catches a beaver (if any are left) | `char-trapsetter.jpg` |
| Girl | **Sharpshooter** 🎯 | Ignores "hungry" cards, and gets an easier shooting match | `char-sharpshooter.jpg` |
| Girl | **Scout** 🧭 | May move 1 space more or 1 less than she rolls (everyone can already see beaver counts) | `char-scout.jpg` |
| Girl | **Trader** 💬 | Better trades at Native villages | `char-trader.jpg` |
| Boy | **Camp Keeper** 🔥 | Pelts can't be ruined by rain or icy water | `char-campkeeper.jpg` |
| Boy | **Horse Wrangler** 🐎 | Pack horses: starts with 4 traps instead of 3, with an easier horse race | `char-wrangler.jpg` |
| Boy | **River Runner** 🛶 | Wider safe zone in river crossings, and immune to "trap stolen by the current" | `char-riverrunner.jpg` |
| Boy | **Storyteller** 📜 | One free hint in Tall Tale or True?, and immune to winter "cabin fever" cards | `char-storyteller.jpg` |

**Character facts** (shown at character select):
- Many mountain men started young. Jim Bridger was 18 when he answered William Ashley's 1822 newspaper ad for "Enterprising Young Men."
- Trappers came from many backgrounds: Americans, French-Canadians, Black trappers like Jim Beckwourth, Iroquois trappers, and Mexican trappers from Taos.

**Game liberty to state on the intro screen:** real trappers were almost all young men. The game has equal girl and boy trappers so every kid can play. One intro card says it plainly: "Most trappers were young men. Native women, many of them married to trappers, did much of the hard work of preparing pelts and making clothes."

---

## 5. Minigames

Prototype in `minigame-tests/` first, as Hunter Gatherer did.

| Minigame | Where | Mechanic | Code |
|---|---|---|---|
| **Set Your Traps** | Stream spaces | A stream scene shows 4–5 spots. Tap the best one: shallow water near a beaver slide or dam. Wrong spots (dry bank, deep fast water) explain why. Then a timing tap to set the trap. One try per trap. | **New** (the core minigame) |
| **Check the Traps** | Stream, when you Stay | Shell game: peek at three boxes (no beaver, 1, 2), watch them shuffle (the last swaps are very fast), then pick one | New |
| **Find your cache** | Event (replaces the grizzly) | Memory game: peek at a 3×4 grid of supply cards for 5 seconds, then match the 6 pairs; 3 wrong pairs ends it | New |
| **Scrape the Pelt** | Event | Tap to scrape before time runs out | Reuses `playMash` |
| **River crossing** | Event | Press Go when the raft lines up | Reuses `playFord` / Corps' rapids |
| **Foot race / Horse race** | Contests | Tap race against rival bars | Reuses Corps' **Foot Race** |
| **Shooting match** | Contests | Tap the swaying target | Reuses `playTargets` |
| **Tall Tale or True?** | Contests | Two-button quiz | Reuses the trivia modal |
| **Tomahawk throw** | Contests | Release timing on a spinning tomahawk | Reuses Hunter Gatherer's **mammoth** throw |

**What "Set Your Traps" teaches:** trappers looked for signs of beaver (dams, lodges, slides, chewed stumps). They set a steel trap underwater near the bank and put a stick with castoreum above it as a lure. The game shows that much. How the beaver died isn't shown.

---

## 6. Content lists

**Landmark and fact cards** (about 15): Cache Valley, Bear Lake, Great Salt Lake, Weber River (named for trapper John Weber), Ogden, Provo, South Pass, beaver lodge, beaver dam, felt hat, pack of pelts (pressed bundles weighing about 100 pounds), willow hoop, steel trap, castoreum, Shoshone village.

**Trivia at the rendezvous screen** (about 15), for example:
- Why did people want beaver fur? → To make felt hats
- When did trappers set traps? → Spring and fall, when fur is thickest
- What was a rendezvous? → A summer meeting where trappers, traders, and Native nations traded
- Which two Utah places hosted rendezvous? → Cache Valley (1826) and Bear Lake (1827 and 1828)
- Why did the fur trade end? → Beaver became scarce, and silk hats became the fashion

---

## 7. Art direction

Match Hunter Gatherer, not Pioneer Trail or Corps of Discovery:
- **Characters:** a cute storybook cartoon child with big expressive eyes and a warm smile, painted in soft watercolor on cream parchment, holding a prop for their specialty. Clothing correct for 1827: a fringed buckskin shirt or wool capote coat, a wool or fur cap or a slouch hat, moccasins, and a powder horn. 8 characters (4 girls, 4 boys) with varied skin tones.
- **Cards and backgrounds:** soft watercolor scenes like Hunter Gatherer's cards: beaver streams, the Bear Lake camp, snowy winter camp, the traders' tent.
- **Avoid:** coonskin caps (that's Davy Crockett), cowboy hats, revolvers (not invented yet), feathered war bonnets, and anything that makes Native people look like a costume.

Full prompts and filenames are in [ART-LIST.md](ART-LIST.md).

---

## 8. Accuracy and sensitivity checklist

- Use nation names (Shoshone, Bannock, Ute, Flathead/Salish, Nez Perce, Crow, Blackfeet), not "Indians" in general. Native nations are never hazards.
- The Blackfeet really did fight American trappers. Leave that out of the game's events, and let teachers cover it.
- No drinking or gambling in the game, even though both happened at rendezvous. Contest prizes are framed as prizes, not bets.
- Show trap setting, not animals dying.
- Native women: show their real work and importance, not as background figures.
- Jim Beckwourth: say he was born enslaved and became a famous trapper. Don't sensationalize his life.
- **To verify before release** (a second adult, or a source like the Utah State History or the Museum of the Mountain Man):
  - The 1827 cannon and Jedediah Smith's arrival
  - Bridger and the Great Salt Lake (Provost may have seen it first, so say "one of the first")
  - Pack weight (about 100 pounds and about 60 pelts)
  - The "about 1,200 miles from St. Louis" figure on the traders' tents screen

---

## 9. Decisions made
- **Tomahawk throw:** kept as the 5th contest, with an honest fact card. Wrestling would be too hard to simulate.
- **Characters:** 8 kid trappers, 4 girls and 4 boys, all trappers with one specialty each.
- **No buying supplies** at the rendezvous. The traders' tents are one fact screen about the markup.
- **Art:** see [ART-LIST.md](ART-LIST.md).

## 10. Build status
Built in `game-src.html` (November 2026). Build with `python3 build.py` (GitHub Pages: `rendezvous.html`) and `python3 apps-script/build.py` (Google Site). See `UPDATING.txt`.

### Original build steps
1. Copy Hunter Gatherer as the base (kid character select, coordinate board, minigame framework), and add Corps' branching-trail code.
2. Season calendar, beaver counts per stream, the Stay/Move choice.
3. Set Your Traps minigame prototype in `minigame-tests/`.
4. Part 2 screens: arrival, trader, contests, end screen.
5. Content, then `ART-LIST.md` and art, then publish (GitHub Pages and Apps Script), then playtest with 10-year-olds.
