# Icebringer Awakening V2: integration and playtest guide

## Scope

All artwork remains provisional. The revised Guardian, Justice, and Darkness chains use existing DDS references. The Azor Ahai narrative and its pre-existing Lightbringer transformation are not redesigned.

Darkness has its own `iaf_icebringer_darkness` namespace. The original `segrellion_icebringer.8500` through `.8510` training events remain untouched. Do not copy the new Darkness events into that namespace.

## Player-facing design

- Judgement choices explain that the decision is remembered, without exposing the hidden moral score.
- Skill-dependent trials show their probability brackets and consequences.
- The Darkness decisions list their visible requirements, cooldowns and consequences.
- Contemplate the Descent is a read-only progress report showing the current act and, in Acts I and II, the count of adult deaths attributed by CK3.
- Renunciation is available before Act VII. Once the final act begins, only the event's dangerous refusal options apply.
- Hunters are chosen from the county of the camp, not the landless character's nonexistent neighbouring realm. A challenge needs acceptance from both parties; normal single combat determines the winner, then the winner may spare or kill the defeated. The Guardian/Justice and Azor Ahai introductions are conditional on an eligible character actually existing.

## Regression checklist

Use a disposable game, debug mode, and a copy of the current AGOT version. Check error.log and game.log. The following cases have not yet been executed in CK3.

| Test | Expected outcome |
| --- | --- |
| Master Icebringer | Original training pool opens; no Darkness events appear. |
| Stage IV, five maximum judgements | Stage V Justice route, never the ordinary Guardian route. |
| Stage IV, five minimum judgements | Stage V Darkness gate; no shortcut past the judgements. |
| Stage IV, mixed scores | 15–19 Guardian; 8–14 dormant and closed; 1–7 unworthy and closed. |
| Loss of blade during trial | No transformation by a non-owner; active trial is closed. |
| Legacy Guardian lock without V2 score | Restarts Stage IV; no free awakening. |
| Guardian success | Correct trait, nickname and awakened blade; artifact modifiers active. |
| Justice success | Truest Warrior trait, not Guardian; awakened template grants its effects and name becomes Justice. |
| Renunciation, Acts I–VI | Descent ends permanently; no restoration of titles. |
| Renunciation, Act VII | Decision is disabled; only event refusal risks apply. |
| Landed exile | Normal successor receives titles; old ruler becomes a landless adventurer; camp exists. |
| Exile at war / without adventurer content | Warning explains unavailable path; no forced invalid conversion. |
| Adult deaths | Correctly attributed killer advances the 3/10 counters exactly once; unrelated deaths do not advance them. |
| Contemplate the Descent | Live act text and kill count; no cost, state change, or extra RNG. |
| Unleash the Darkness | County loses development and control and receives the 20-year modifier; repeat cannot farm corruption. |
| Let the Darkness Embrace Me | Camp moves only to a valid neighbouring county; no-movement text otherwise; possible companion death. |
| First corrupted transformation | Corrupted blade is equipped and its modifiers can benefit the Forsaken. |
| Successful final transformation | Final trait, powers and nickname active; old descent modifiers removed. |
| Failed final transformation | Custom cause of death; no duplicate sword is created. |
| Transfer / inheritance | Original owner loses personal awakened powers; relic reverts to dormant on monthly maintenance. |
| Hunter available in camp county | Both parties can accept/decline; if accepted, native single combat launches. |
| Hunter absent or invalidated | No phantom fighter, no forced battle, no repeat notification from the annual check. |
| Hunter victory / Darkness victory | Correct player receives the aftermath; defeated can be spared or killed. |
| In-game localization | No raw localization keys, blank decision buttons, broken portrait scopes or malformed tooltips. |

## Known limitations

- Runtime playtesting is still required: particularly the landless succession transition, in-place reforging, duel scopes, monthly cleanup, and the localized live variable display.
- Unleash the Darkness applies county devastation; native AGOT ruin conversion is not integrated. Do not guess its scripted API without the target AGOT version's source.
- Blackout is a timed narrative sequence, not a complete interface lock.
- Some chronological memories require additional links to the corresponding historical events, especially Alex's defence of Alyssa.
- Final form-specific visual assets and icons will be added when supplied.
- A legacy save already in a previous in-progress event may not migrate perfectly. Test on a fresh game first.

## Presentation pass

97 visible V2 events now use the house Ice and Fire event icon, the established blue header, an explicit background, and a character portrait. 47 scenes have been reassigned to more appropriate existing artwork. The 19 memory scenes are differentiated by setting. No new DDS are required for these provisional references. The blue header and wilderness are inherited from the game/mod stack; they are not shipped by this repository.

### Final artwork slots (not yet supplied)

| Asset | Current fallback | Intended use |
| --- | --- | --- |
| Justice blade icon and weapon model texture | Awakened Icebringer | Justice artifact and equipped sword |
| Darkness final trait icon | Touched by the Darkness | Separate completed transformation from corruption track |
| Five Judgements scene illustrations | Vhalerion throne room, bedchamber | Fisherman, complaint, winter stores, sanctuary, greyscale |
| Guardian trials | Ruins, blizzard, insidious castle | Burning village, final door, oath |
| Justice trials | Barren expanse, Icebringer event | Unarmed adversary, mirror duel, silver-white awakening |
| Historical memories | Existing thematic backgrounds | Dedicated historical scenes if supplied |
| Darkness powers and descent decisions | Awaken Icebringer decision art | Individual decision illustrations |
| Darkness final scenes | Darkness, barren expanse | Last death, final transformation, aftermath |

Check the exact displayed conditional chance in 8591, the visible blackout modifier and its cleanup, and the final transformation text. The actual screenshots and rendering of the DDS remain runtime checks.
