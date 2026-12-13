# The Great Tourney of Driftmark — 126 AC (Final Edition)

Replaces the obsolete Book I tournament draft. Laena and Laenor died years earlier; Aemond already has Vhagar and lost his eye. No funeral, resurrection, new Laena/Laenor death or Aemond eye-loss chain belongs here. Criston is an unplayable Kingsguard NPC; no player options for him.

## Activity design

Eight phases: arrivals, champion/opening, Decreed Duels, lesser lists, greater lists, judgement, Grand Melee, closing. The source's seven competition days are represented through compressed narrative; CK3 travel and phase-transition days mean this is not a literal seven-day calendar. Only selected scenes appear; archery, races and feasting remain flavour. 20 fixed historical invitees with verified IDs; named youths may join if the engine allows. Host is Corlys, Velaryon_31. Ordinary competition fallback if required characters absent, player declines, or Alex lacks Icebringer. AI follows the scripted canon; human Alex may refuse entry and human Daemon/Joffrey/Orys/Edmure must opt into their roles in the melee. No choices for Cole. Activity outcome resolution occurs once before presentation. Both DLC paths currently use the scripted competition fallback; native DLC contests not integrated.

## Final Edition chronology

Decreed Duels: Alex reaches final, defeats Aemond if present; Arryn_90 wins. Lesser lists: Tristan wins. Greater lists: Alex beats Cole twice, then Cole wounds him; Tristan intervenes, Alex stops him. No death here. Judgement: Viserys and Corlys settle public honour, not legal guilt; no Kingsguard stripping. Melee: Joffrey changes sides, Orys joins last, Edmure yields under suspicious circumstances, Tristan uses Icebringer only at the turning point, defeats Cole and returns the blade. No actual artifact ownership transfer. Closing: friendship between Tristan, Joffrey, Edmure. Outcomes are canonical abstractions, not simulated native brackets.

## Canonical final companies (reference, NOT all implemented as live characters)

| Blacks | Greens |
| --- | --- |
| Tristan Vladwyn | Criston Cole |
| Daemon Targaryen | Quentyn Martell |
| Joffrey Arryn | Vaemond Velaryon |
| Orys Baratheon | Jon Roxton |
| Enfren Bar Emmon | Edmure Tully |
| Erwyn Errol | Gwayne Hightower |
| Garlan Tower | Desmond Mallister |
| Kennos Wickling | Arryk Cargyll |
| Harlan Sunglass | Steffon Darklyn |
| Tommard Hale | Alan Beesbury |

Verified core IDs: Segrellion_1 Alex, Segrellion_2 Alysanne, Segrellion_9 Alyssa, Segrellion_10 Maenar, Segrellion_11 Daenerys; Vladwyn_1 Tristan; Cole_11; Targaryen_60 Viserys, _59 Rhaenys, _61 Daemon, _63 Rhaenyra, _65 Aegon, _67 Aemond; Hightower_97 Alicent; Arryn_90 Joffrey; IAF_Tully_Edmure_1; Baratheon_38 Orys; IAF_Tower_1 Garlan; IAF_Sunglass_1 Harlan; Velaryon_37 Vaemond. Other character IDs require installed AGOT/history verification. The melee is a scripted reconstruction around the verified core, not twenty actual combatants. The remaining pairings and incidental outcomes can be omitted or integrated later without inventing characters.

## Deferred / history conflicts

- Maenar is already married to Alyssa on 8126.1.1 in the repository and born 8109.8.18 (age 16), vs the source's intended future marriage and age 12–13. Maenar's mother is Segrellion_3 rather than Alysanne. Orys Baratheon is born 8098 and married to Fell_31 rather than the source's 21-year-old with Osmera Selmy. Do not silently rewrite history or unmake marriages in an activity. Elyse Sunglass death 8122 agrees with source. Tristan currently receives Black Sentinel nickname in 8129 history; runtime melee awards existing nickname if he wins. No genealogy modifications in this commit.
- Marriage proposal, children's quarrel, Serwyn Errol accidental death, Quentyn Martell death, Vaemond hand loss, specific other combatants, actual 1000-gold prize and Maenar fostering: not mechanically implemented. No fake deaths, guardianship, betrothal, invented IDs or gold creation. Vaemond receives a wound and rivalry, not an amputation. No permanent modifiers yet; prestige/injuries/rivalries/friendships are the current rewards. Existing global history dates are untouched.
- Native Tours and Tournaments integration, game rules, DDS and CK3 validation remain pending. Header uses Winterfell placeholder; no new art required beyond previous list. Phase hooks, attendance (especially children and unlanded knights), scope propagation through events, artifact variable, relationship effects, cancellation and multiplayer need in-game testing. Keep preview separate until verified.

Follow-up: the blue-and-white favour has its own optional scene when both Alyssa and Aemond attend. It does not create romance, betrothal or a rivalry with Alex. Human Alex explicitly chooses whether to place the real Icebringer within Tristan's reach before the melee; AI Alex does so in the canonical route. Refusal prevents the scripted canonical finish without forcing an alternative winner.
