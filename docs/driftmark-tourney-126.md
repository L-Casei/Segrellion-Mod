# Tourney of Driftmark (126 AC) – Part I / test branch

Status: infrastructure preview only; not release-ready. No DLC gate on custom activity. Advanced contests capability recorded, but no native contest integration yet. No scripted canonical injuries/deaths or tournament winners yet.

Host Corlys (Velaryon_31), holder of d_driftmark; temporary location host capital (confirm High Tide province in installed AGOT). Availability 8126.1.1–8126.12.31; once started it cannot be relaunched. AI normal monthly planner; no worldwide pulse. Five phases with per-player introductory events. Core invited IDs confirmed in this repository; remaining canon characters must be resolved from installed AGOT.

Canon from Book I, chapter IV: Alex unhorses Criston; Cole demands combat on foot; Alex wins; Cole stabs him from behind; Tristan intervenes; Corlys proposes ten versus ten; Tristan's side wins with Icebringer; Cole attempts to kill Tristan, Laenor intervenes and dies; Laena dies during crowd panic. Follow-up funerals / Aemond / Vhagar separate module. Current bookmark is 8126.1.1; reconcile history dates (older lore recaps differ) before lethal effects.

Next: resolve base AGOT IDs, verify participants are alive in 126 and attending, implement conditional canon outcomes and branching player agency; use shared effects for fallback and native DLC route. Verify actual phase hooks and planner, invitations, cancellation, save reload, AI launch and no DLC in game. Do not merge this preview to main before testing.

Art requested: activity header, lists, melee grounds, High Tide hall, pavilion, activity icon. Existing Winterfell header is temporary and will be replaced; event backgrounds not yet customized.

## Part II / scripted jousts

Verified repository identities: Segrellion_1 (Alex, born 8089, dies 8139); Vladwyn_1 (Tristan, born 8090, dies 8154); Cole_11 (Criston); Targaryen_60 (Viserys), _59 (Rhaenys), _61 (Daemon), _63 (Rhaenyra); Hightower_97 (Alicent); Velaryon_34 (Laena), _35 (Laenor). Sources: character history, Dance events and Dragonstone ancestors history. Corlys is Velaryon_31. The fixed ten-guest cast excludes the host, minors, dead and unavailable characters; it does not assert that every person is alive in 126.

Opening: human Alex explicitly opts into both contests, human Cole may withdraw, fight honourably, or choose the canon escalation. AI defaults to the canon route. A shared, activity-scoped resolver checks actual attendance, not invitations, and awards prestige/injury/rivalry once. Tristan must attend for betrayal and the melee proposal. Narrative events 110–114 never mutate shared outcomes. If Alex or Cole is absent or a human does not opt in, ordinary jousts continue. If Tristan is missing, the attack does not fire. No native DLC contests yet; no deaths, artifact transfer or team combat yet.

Chronology blocker: 00_agot_char_dragonstone_ancestors.txt has Laenor's funeral at 8120.2.20 and Rhaenyra's marriage to Daemon at 8120.5.1; Laena is Daemon's spouse from 8115.4.1. Exact Velaryon death records are not in this repository. A 126 AC bookmark requires a coordinated review of the upstream Velaryon history, Rhaenyra/Daemon marriages, Aemond/Vhagar and related children before implementing the tragedy. Do not resurrect dead characters at runtime or force historical family changes in ordinary games.

Testing pending in CK3: actual activity planning without DLC, phase hooks, activity scope propagation through presentation event options, actual arrival checks, wounded trait and rival effect, human opt-in/timeout, missing guests, saved games, and multiplayer (one mechanical resolution only). The original preview branch is not ready to merge.
