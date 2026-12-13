# The Great Tourney of Driftmark — 126 AC (Final Edition)

Replaces the obsolete Book I tournament draft. Laena and Laenor died years earlier; Aemond already has Vhagar and lost his eye. No funeral, resurrection, new Laena/Laenor death or Aemond eye-loss chain belongs here. Criston is an unplayable Kingsguard NPC; no player options for him.

## Activity design

Eight phases: arrivals, champion/opening, Decreed Duels, lesser lists, greater lists, judgement, Grand Melee, closing. The source's seven competition days are represented through compressed narrative; CK3 travel and phase-transition days mean this is not a literal seven-day calendar. Only selected scenes appear; archery, races and feasting remain flavour. 20 fixed historical invitees with verified IDs; named youths may join if the engine allows. Host is Corlys, Velaryon_31. Ordinary competition fallback if required characters are absent or a playable competitor declines; lacking Icebringer produces an alternate Greens victory if the melee can otherwise proceed. AI follows the scripted canon; human Alex may refuse entry and human Daemon may opt into his role in the melee; Joffrey, Edmure and Orys are NPCs with scripted canonical roles. No choices for Cole. Activity outcome resolution occurs once before presentation. Both DLC paths currently use the scripted competition fallback; native DLC contests not integrated.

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

Follow-up: the blue-and-white favour has its own optional scene when both Alyssa and Aemond attend. It does not create romance, betrothal or a rivalry with Alex. Human Alex explicitly chooses whether to place the real Icebringer within Tristan's reach before the melee; AI Alex does so in the canonical route. Refusal now gives the Greens a scripted alternate victory when all essential melee participants are present.

## Player POV pass

Human POVs only; Tristan, Cole, Joffrey, Edmure and Orys are excluded from presentation and options. Joffrey changes sides, Orys joins last, Edmure yields automatically. Daemon retains consent if human; Alex decides entry and placement of Icebringer. First-person variants for Alex, Rhaenyra, Viserys, Corlys, Daemon and Rhaenys at selected events, with a generic observer fallback. If the melee is viable but Icebringer is unavailable or refused, the Greens win the alternate scripted ending; both captains retain office, and the three knights' friendship still forms. No invented punishments or deaths. This alternate outcome is adaptation, not manuscript canon. Pending native DLC integration, asset hookup, unresolved minor character IDs and CK3 tests.

## Closing and political consequences

New rule iaf_driftmark_tourney_rule: enabled by default, disabled prevents new starts; ordinary tournaments unaffected. Optional A Union of Two Dragons (124) follows the favour only when Alex, Alysanne, Alyssa, Alicent and Aemond attend. AI Alex refuses firmly; human Alex chooses firm or courteous refusal; no marriage is created or annulled. A Ward of the Sea Snake (161) requires Alex and Maenar present with Corlys hosting after melee; AI consents, human principals choose. Both consent before the shared effect, which grants opinion and a mentorship flag; no actual guardianship or court transfer because existing history makes Maenar 16. The Secrets of Icebringer (162) is private to human Alex, requires Alysanne present and the Blacks victory. No artifact transfer or invented supernatural knowledge for other POVs. Seven non-stacking temporary opinion modifiers; no permanent stat inflation. Still no verified minor combatant deaths or prize payout; native DLC contests and testing pending.

## Prize, injury and presentation pass

Actual playability now uses the existing CK3 is_playable_character trigger alongside human control and explicit NPC exclusions. The shared prize resolver is activity-scoped and runs once after a completed melee, independent of player POV. Each verified attending winner receives 100 gold directly from Corlys via pay_short_term_gold; Blacks: four core and two optional recipients (400–600); alternate Greens: three verified recipients (300). No money is created; if the full implemented amount is unavailable no one is paid. This is intentionally not the full 1,000-gold purse until the ten actual IDs per side are verified. The host sees a tooltip in the closing event. Vaemond gains a persistent hand-injury flag alongside the existing serious wound; not a new trait or a verified visual amputation. No Serwyn/Quentyn deaths until their IDs are established. Thirteen key events have portraits using known participants, no DDS edits. Native DLC contest integration remains blocked by the absence of installed vanilla/AGOT activity scripts in the repository (reference snapshot contains landed titles only). Do not override activity_tournament or assert native integration. Scripted fallback continues with and without DLC. Runtime validation pending: prize transfers to unlanded characters, scope access in phase hooks, portraits, player options, attendance, DLC states. No art changes.

## First artwork integration

Four user-supplied DDS from main commit 0763f472e5345489081a614486c465a1ecc8404a moved from staging folder to engine paths without recompression. Header 2048x768 DXT1; grounds and arena 1920x1080 DXT1; icon 256x256 DXT5; all single mip level. Activity icon aliases match the existing Winterfell Council naming convention: activity_iaf_driftmark_tourney.dds and activity_iaf_driftmark_tourney_header.dds under gfx/interface/icons/activities. Nineteen events have the new static backgrounds; three use the existing council_chamber reference; private scenes (113, 124, 162) retain default theme backgrounds pending pavilion artwork. Dedicated melee arena and High Tide great hall still pending. No new interactive locale implementation; this is art for the scripted activity. Historical visibility and actual start requirements are now separated so Corlys can see the activity in 126 even when start requirements fail, until completed (or disabled by game rule). Native DLC integration, automatic historical call, actual attendance and in-game validation are still pending. Test as Corlys in 126 on main with the rule enabled; inspect the activity card, invite list, arrival, joust and melee backgrounds, then completion.

## Planner UI and cost

Base organisation cost is 1,000 gold for both player and AI hosts, with existing separate melee prize transfers unchanged (currently 400–600 for the Blacks, 300 for the alternate Greens result, only if funded). Activity name excludes its article to avoid duplicated articles in UI; host/guest article and description keys added in English and Spanish. The real start gate is preserved but hidden from ordinary requirement rendering; a single localized failure tooltip is used instead of the raw internal checks. CK3 UI and actual gold deductions must be confirmed in game.

## Phase icons and choice feedback

All eight phase IDs have matching DDS in gfx/interface/icons/activity_phases, following the vanilla filename convention and the existing Winterfell implementation. Reuse existing mod textures provisionally (no native binary assets accessible); opening and greater joust share the Driftmark emblem. Every event option has English and Spanish explanatory custom_tooltip text. Historical outcome tooltips explicitly describe effects already resolved by phase hooks, never apply them twice. Existing branch choices and timers preserved. Host receives 150 Prestige on successful activity completion with a historical melee, otherwise 75, guarded by completion global flag. Runtime verification of phase icons and tooltips still required.
