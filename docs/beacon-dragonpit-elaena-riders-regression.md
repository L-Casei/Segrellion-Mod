# Beacon dragonpit, Elaena and Unicorn Riders regression notes

Target: existing CK3 1.19.x / AGOT province-building script format.

- The Great Dragonpit at province 7263 now uses its own building keys, not King's Landing's native Dragonpit. Level I is the Great Project result (historical 160 AC), level II is the abandoned non-functional pit from Azuron's historical death on 205.1.24, level III restores functionality for 2500 gold. Existing native/generic pits at that site migrate. Restore is not automatically undone. Native AGOT localization is no longer overwritten.
- All active-pit tests added here use exact levels I/III. The player selector uses an independent county-count trigger and explicit Vhal + Beacon fallback, clears stale selections, and validates the selected title. Native AGOT effects still handle send/release.
- Family dragons are seeded once per dragon on construction/start/monthly recovery; Azuron is excluded until bonded to Aegon. Manual later relocation is allowed. Existing saves may receive a one-time migration seed. No automatic seeding after the canonical extinction date.
- Elaena's historical marriage should be restored immediately and at day 1/7/30; the enabled IAF forced-marriage rule rechecks monthly. Only exact Penrose identity is removed. Third-party canon marriage scripts may continue overriding the union; disable their automatic marriage rule to isolate. Their local scripts were not available for inspection.
- One Unicorn Riders regiment with stack 100 grows from size 1 in 144 AC to 8 in 165 AC, with each three-year historical milestone. Startup/monthly repair targets the living Aeryn holding the Beacon, does not create duplicates or shrink an existing regiment. Historical dates: 144, 147, 150, 153, 156, 159, 162, 165, all 1.28.
- The existing dragonpit icon reference is reused. Exact native 3D asset/model identifier is not available in the repository; do not guess an asset name. Verify/copy the asset block from the local AGOT dragonpit building definition before merging if needed.

## In-game regression tests (not executed here)

1. New 166 bookmark as Aeryn: Great Dragonpit I at Knight's Bridge, Vhal pit active, both visible in dragon window selection. Select each pit with a different eligible dragon; verify actual county, release, cancellation, and no relocation after a month.
2. Start 144 AC and complete the Great Project manually. Check activation immediately, and building a normal holding improvement does not evict dragons.
3. New 193 bookmark: historical active pit and available family dragons. New 217 and 300: abandoned pit, no selectable pit at Knight's Bridge. Restore level III and test housing, keepers, upkeep and save/load. Confirm King's Landing unchanged.
4. Elaena and Rhaegar on day zero, 1, 7, 30 and following month of 166, with only AGOT + IAF first, then with the external auto-marriage mod. Check no Penrose spouse and Aemon/Maelor unchanged. Verify exact Penrose identity via debug tooltip.
5. Check Aeryn at historical 144/150/160/166 dates, and a live save crossing a milestone; size 1/3/6/8 respectively. Verify cap, no duplicate personal regiment, normal reinforcement, and no repeated grants after save/load.
6. Review error.log and test supported CK3/AGOT version. A runtime test is required; brace balance alone is not parser validation.
