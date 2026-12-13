# The Beacon: royal domicile (CK3 1.19.0.6)

## Eligibility and intended lifecycle
- Direct holder of b_castle_farring, with highest held title tier >= kingdom.
- The physical special building segrellion_beacon_01 or a later tier must be constructed in province 4373.
- Acquisition is automatic after eligibility, not a player decision; historical starts with a completed Beacon must qualify as well.
- A duke/count cannot use it, nor can a king who does not directly own the Beacon. No dynasty, independence, capital or DLC restriction has been added.
- Improvements are intended to remain with the physical castle across succession, conquest and temporary loss of eligibility.

## Implemented
- Central eligibility trigger used by both the native definition and the old prototype.
- Native domicile database type iaf_beacon_estate and 17 building definitions (five chains), using the 1.19.0.6 schema.
- The eight existing DDS remain in the correct paths. Five provisional icon markers use the available building textures; real silhouette masks, fixed building placement and remaining assets are pending.
- The old event menu is now a debug-only fallback. Its levels are independent test data, not native building progress.

## Blocker: automatic native title attachment
The actual grant, transfer and reattachment of the native domicile title have NOT been implemented. 1.19 has no create_domicile_title effect. The public Red Keep compatibility discussion refers to create_adventurer_title and a government with domicile_type = red_keep_estate. It also documents title gains breaking the domicile linkage. Need the exact Red Keep 1.19 effect/on_action and AGOT government definitions to implement without blindly changing landed government behavior or risking succession.
Reference: https://steamcommunity.com/sharedfiles/filedetails/comments/3662281614
CK3 schema inspected: jesec/ck3-mod-base commit c1d509d4561980cb963a8783258b8ef5c29fe49e (base/.ck3-version.json = 1.19.0.6).

## Regression matrix (after native attachment)
1. King/emperor holding built Beacon at game start: automatic native domicile, no activation decision.
2. Count/duke with built Beacon: no domicile; gain kingdom and automatically unlock.
3. King holding unbuilt Beacon: no domicile; build first special level and unlock.
4. King without Beacon: no domicile. Transfer/inherit the castle; old holder loses access.
5. Conquest, grant, inheritance of unrelated titles, realm capital relocation and save/reload must not reset construction.
6. Only one native residence instance. Do not duplicate existing Dragonpit, duchy buildings or White Guard institution.
7. Test with and without Roads to Power; actual DLC compatibility is not yet established.

Native construction prices/durations are provisional. No bonuses or upkeep yet. No runtime tests performed.
