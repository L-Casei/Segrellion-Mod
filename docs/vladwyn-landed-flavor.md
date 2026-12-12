# Landed Vladwyn flavor (144 AC and later)
- Landed Vladwyn dukes and above; kingdom foundation duke only; forge requires kingdom holder. AI does not initiate the new decisions; an AI successor can continue the forge stages.
- Academy is a duchy-capital building at Antlers (4318). Levels cost 500/850/1350, require development 10/14/18 and barracks I/II/III. Accreditation costs 650 gold and 400 prestige and requires level III, development 20, Master-at-Arms 20 Martial/15 Prowess, fame 3 and Antlers as capital. Permanent dynasty and founder modifiers and existing Black Sentinels unlock. Martial pupils at the court gain annual education points; 3 years of attendance grant +2 Prowess at age 16.
- Tournament tally records distinct winners once from actual martial tournament winner modifiers, survives deaths and succession; expired pre-patch victories are not reconstructed.
- Greatest Knights: 5 distinguished serving Vladwyn knights, 3 recorded distinct winners, Master-at-Arms 24 Martial/18 Prowess, fame 4, 500 gold, 750 prestige. Raise: accreditation, 8 serving knights including 3 distinguished Vladwyns, Martial 16, fame 3, 500 gold, 500 prestige. Existing True Sentinels legacy and older global recruitment unlock preserved.
- Iron Marches: Deerfield and Antlers, 2 landed duchies, prestige and piety level 4, 500 gold, peace, direct landed vassals' opinion >75, direct liege opinion >75 if not independent. A liege must be empire rank or higher because a king cannot be a vassal of a king. Only personally held landed duchies move de jure. Retain the old eligible liege.
- Ironsteel is now a native Great Project at Antlers, unlocked by holding the Iron Marches. See below.
- Minor decisions are introductory; no canonical parentage is exposed. White Unicorn knight only transfers with lord's consent.
- Directional dynastic oath: permanent dynasty modifier plus non-stacking +25 opinion of living Segrellions by Vladwyns, renewed annually and at startup. No overwrite of AGOT generic interaction scripts, and no separate AI acceptance reason.
- QA: start Eldric 144 AC; check decision requirements, Antlers duchy slot, education and tournament pulses, graduation, academy unlock and MAA recruitment/raise, kingdom de jure and liege, forge succession and insufficient funds, artifacts, bilingual localization and error.log. Static checks only; in-game testing required.

## December rework
- Black Sentinels recruitment now requires the dynasty flag set by Raise the Sentinels only. Legacy global unlock no longer controls recruitment. The academy accredits the institution but does not unlock the regiment.
- Chronicle becomes visible from 198.7.2 AC, historical loss of Antlers. Landed and playable landless Vladwyns may commission it. Plain CK3 book visual; narrative expansion pending. Ironsteel has a separate visual and template.
- AI decisions use differentiated weights, personality and treasury reserves. Static verification only; balance and engine behaviour require gameplay testing.

- The Sword That Chose Tristan now has native round trips to the Red Keep and Beacon. Visible to playable Vladwyns while Tristan lives and is Kingsguard. Persistent quest stages and planner cancellation/watchdog allow resuming after interrupted journeys. Host is the current holder of c_farring_cross; actual artifact ownership is required for the trial. Eldric is guaranteed the explanation and has 90/10 AI permission weights for the trial; others have opinion/trait-based weights. The test reuses segrellion_icebringer_accepted_trigger; no artifact transfer or awakening. Rewards: 500 prestige, +25 opinion for ten years, five-year personal modifier; rejection: wound and light burn. QA still required: actual route callbacks, save/reload and multiplayer, interruptions, real artifact ownership and AI outcomes.
- Decision art: the original Vladwyn military host and Antlers courtyard DDS files are now included in the repository and assigned to all twelve landed-flavor decisions according to their themes.

## Ironsteel Great Project
- Founding the Iron Marches has no commission event; the native project is available directly.
- Five required contributions: 600, 400, 300, 250, 450 gold (2,000 total), then 730 days.
- Native contributor filters permit eligible rulers from the dynasty, friends and fellow pact members. Additional two-way diplomatic transfers of 100 gold reach other eligible characters; these add gold to the patron's treasury, not a particular native contribution. No automatic acceptance of requests.
- Historical creation date 165.1.1 AC (chosen before Eldric's death), inherited by Vladwyn_6 in 174 and Annis in 182, transferred to Archmaester Othmar on 198.7.2, then Edwyn (225), Ronnel (252), Halbert (280). Historical bookmark initialization does not force creation in older campaigns. Actual loss requires Annis's death and loss of Antlers. Historical kingdom title is unchanged.
- Old commission decisions and 0300–0306 events removed. Existing completed Ironsteel remains unique. Unfinished old investments are refunded once to the Vladwyn holder of the kingdom on startup/yearly maintenance; native contributions can then be funded normally.
- Dedicated DDS paths use temporary copied assets until original art is supplied.
- Runtime QA required: native project visibility, invitation filters, donor interactions, completion/succession, Citadel initialization and artifact inheritance, localization and error.log.

- Final artwork: gfx/interface/icons/great_projects/vladwyn_ironsteel.dds (256x256, DXT5/BC3, 9 mip levels); gfx/interface/illustrations/great_projects/vladwyn_ironsteel.dds (1100x440, DXT1/BC1, no mipmaps); gfx/interface/icons/artifact/artifact_vladwyn_ironsteel.dds (240x240, DXT5/BC3, no mipmaps, alpha). These match the existing Dragonpit and Deathwish DDS headers.

## Eldric: A Name of Our Own
- 144 AC intro choice initializes one personal route (five chapters each). Only the current chapter decision is visible; objectives are enforced both before opening and on resolution. Optional investments have explicit gold costs. Chapters use actual academy, tournament, Sentinels, Iron Marches, Ironsteel, pact and oath systems, never fabricate titles or canon events.
- Original 20-year ambition modifier is the deadline; legacy saves with a surviving modifier migrate on the monthly playable pulse without resetting its duration. Completion removes the initial modifier and grants a lifetime personal capstone and 200 renown. Voluntary abandonment or timeout is permanent (-150 prestige, +20 stress). AI advances through native decisions; no world scans. Existing art reused.
- QA: choose each route in 144, check each chapter's conditions, both options, missing gold, changed conditions, abandon/cancel, timeout, save/reload and existing intro modifier migration. CK3 runtime not executed.

- Chapter and abandonment popups use serial tickets so expired letters cannot consume or resolve a newer request. Old saves whose original ambition modifier has already expired are not restarted.
