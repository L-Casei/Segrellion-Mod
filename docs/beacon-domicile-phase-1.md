# The Beacon: native royal domicile (CK3 1.19.0.6)

## Eligibility and activation
The direct holder of b_castle_farring must hold at least a county and have the completed special building segrellion_beacon_01 or any higher tier in province 4373. No dynasty, independence or capital requirement. No activation decision or additional foundation price.
Native activation initially supports feudal_government and lp_feudal_government, and the two corresponding Beacon variants. A character with an unrelated domicile or a different government is not forcibly converted. The old prototype decision stays debug-only and uses separate progress.

## Reference implementation inspected
The supplied The Red Keep v1.16.2 archive, especially events/red_keep_kl_events.txt (rk_kings_landing.0001 and .0002), common/governments/red_keep_government_types.txt and common/on_action/red_keep_on_action.txt, establishes the 1.19 mechanism: a feudal variant with domicile_type, change_government, create_adventurer_title and change_title_holder via a title-and-vassal transaction. This implementation uses a separate Beacon variant, not the Iron Throne government, and does NOT reproduce the reference's destructive every_held_title cleanup. No reference graphics or narrative code are copied.

## Native lifecycle
Startup and a single monthly global check reconcile the recorded title and castle owner. Construction and relevant title gain/loss additionally queue a one-day hidden reconciliation. A castle-scoped guard prevents recursion. Existing dynamic titles are transferred rather than intentionally duplicated; when there is no eligible ruler, only the recorded secondary title may be destroyed, never a primary title or other realm title. Previous Beacon government variants return to their corresponding feudal base government when eligibility is lost.
Completed native building levels are stored on b_castle_farring, with on_complete and reconciliation snapshots, and restored if a residence is created or transferred. All fourteen physical wings now start at level 1; White Guard Quarters represent empty barracks until the institution is active. Upgrades to the barracks still require the active order. Monotonic levels intentionally do not support demolition as a permanent loss in this prototype.

## Test matrix
1. 144 AC and every later historical start: the eligible direct holder of the completed Beacon receives the residence during after-lobby initialization.
2. A feudal count or duke with completed Beacon receives the residence. An unfinished special building does not grant one, regardless of rank. Completion or the foundation event invokes reconciliation directly.
3. Inherit/conquer the Beacon while royal: new owner receives the recorded native title; prior owner retains all ordinary titles.
4. Save/reload, unrelated title gain, rank loss, regain, death and successor not yet royal. Verify primary title, government, succession, contracts, liege, vassals, ordinary domain, and completed building levels.
5. Check native UI and map location; the exact location after a capital move and fixed visual slot behavior still need runtime verification.
6. No DLC claim until tested. No guarantee that AGOT hard-coded government equality checks accept the custom variants.
7. Check error.log for iaf_beacon_native, iaf_beacon_estate, change_government, create_adventurer_title and on_complete.

## Limits
No CK3 runtime is available in this environment. Government variant compatibility (including exact AGOT feudal flags/contract definitions), dynamic title persistence, DLC behavior, and succession must be tested before release. All fourteen icon textures are integrated; exact label placement and optional silhouette masks remain subject to visual testing. Construction costs/times provisional; no gameplay bonuses/upkeep yet. The code targets 1.19.0.6 and does not use create_domicile_title (introduced in 1.20).

## First in-game visual hotfix
The first test confirmed that the native domicile opens, but its external slots were locked and its map duplicated the building icons over the completed panorama. The first keep tier now provides four external slots (inherited, not multiplied on upgrades). All building and empty-slot scene textures are transparent PNGs with a rectangular mask; banner icons remain unchanged. Slot positions were moved inward based on the screenshot; exact hotspot placement still needs visual testing. Added separate AGOT-style royal flavorization entries and complete government localization; no shared AGOT files replaced. Both startup hooks and a one-day post-lobby retry reconcile eligibility. No native progress or title IDs are reset. The original dynamic title localization remains for existing saves.

## Remaining nine building assets
Integrated nine unique root-level DDS blobs into gfx/interface/icons/domicile_building, with no overwrite of existing assets. Total: 14 chains, 44 building definitions, 13 external slots and one main slot. The ancestral keep grants external capacity once, inherited by later tiers. The native record and restoration now cover all fourteen chains. New physical wings start at level 1 on eligible old and new saves, without resetting previous levels or native titles. White Guard upgrades still require the order; the initial empty quarters neither establish nor recruit the order. The new buildings use provisional gold costs and construction times without new gameplay bonuses or AI spending. Existing slot IDs are retained, but exact positions of automatically placed external buildings require testing in CK3. No in-game testing performed.

## Gameplay and second visual pass
All 44 levels have native cumulative character modifiers, balanced construction costs, increasing build times and native monthly upkeep or service savings. Upgrades to other wings require the corresponding tier of the keep; White Guard upgrades still require the institution. Base physical wings are restored without charge; refunds are zero to prevent destruction/refund/automatic restoration exploits. AI may upgrade when at peace with a substantial gold reserve. Labels were shortened and repositioned using the latest in-game screenshot, avoiding the bottom and right frame. Royal flavorization explicitly includes special=domicile and type=domicile rules with literal bilingual strings and non-top-liege matching; rank flavorization covers all five title tiers. No shared AGOT files or existing castle progress variables were changed. Runtime verification remains required, particularly title display and native resource balance.

All 14 source icons were verified as 256×256 DXT5 (BC3), and new muted DDS copies reduce RGB endpoints to 72% brightness with modest desaturation; alpha blocks and dimensions are preserved. All 44 building levels reference the muted icons, while original DDS remain available. No game UI override was necessary.

Added one native-residence visit decision with five activities unlocked at level II in the relevant wing, a shared 180-day character cooldown, and actual affordability/eligibility checks. The options provide stress relief, study, ancestral remembrance, military preparation or hospitality. No activation decision, artifact generation, or White Guard duplication. Canceling the visit is free and does not start the cooldown.
