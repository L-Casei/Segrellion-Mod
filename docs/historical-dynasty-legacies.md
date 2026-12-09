# Historical starting dynasty legacies

Only the original start date is used. The initialization is called once by `on_game_start_after_lobby`; it does not subscribe to gameplay pulses and never adds new historical perks as years pass. Each dynasty has a persistent initialization marker. Already unlocked perks are preserved. No renown is injected or charged. This supplements the existing historical splendor floors without altering them.

Segrellion: canonical milestones 144, 146, 163 (chosen within 162–165), 180 (chosen), 195. Additional existing Warfare I at 216 and Warfare II at 250; no sixth/seventh custom perk was added. Vladwyn: 144, 170, 195, 216, 275, deliberately slower. Dates are January 1 of each year for deterministic historical starts.

| Start AC | Segrellion custom | Warfare extras | Vladwyn custom |
|---|---:|---:|---:|
| 106 | 0 | 0 | 0 |
| 115 | 0 | 0 | 0 |
| 128 | 0 | 0 | 0 |
| 144 | 1 | 0 | 1 |
| 146 | 2 | 0 | 1 |
| 160 | 2 | 0 | 1 |
| 163 | 3 | 0 | 1 |
| 170 | 3 | 0 | 2 |
| 180 | 4 | 0 | 2 |
| 195 | 5 | 0 | 3 |
| 216 | 5 | 1 | 4 |
| 250 | 5 | 2 | 4 |
| 275 | 5 | 2 | 5 |
| 283 | 5 | 2 | 5 |
| 300 | 5 | 2 | 5 |

Existing AGOT perks from other initialization systems are not removed. Static checks only; in-game verification of the base Warfare keys and day-one dynasty screen is still required. Existing saves are not migrated automatically.
