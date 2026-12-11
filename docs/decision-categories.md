# Decision categories

All Ice and Fire decision definitions have an explicit group. Native CK3 groups are retained; no GUI override or vanilla decision edits are required.

| Group ID | English label | Purpose | Count at this revision |
|---|---|---|---:|
| ice_and_fire | Ice and Fire | Main Winds of Winter plot and major narrative actions | 18 |
| iaf_pact | Pact of the Four Banners | Formation, management, votes, finance, councils and war support | 9 |
| iaf_white_guard | The White Guard | Founding, recruitment, training, commissions and ceremonies | 10 |
| iaf_dragons | Dragons & Dragonkeepers | Eggs, dragonkeepers and dragon lore | 4 |
| iaf_relics | Relics & Valyrian Steel | Icebringer, Trueflame, Ironsteel, Plate of Segrell and relic searches | 12 |
| iaf_military | Military & Knightly Orders | Banners, Unicorn Riders, Sentinels, military academy and knighthood | 13 |
| iaf_journeys | Chronicles & Journeys | Tristan's sword, name story, travel, origin research and Vhal investigation | 16 |
| iaf_dynasty | House & Legacy | House chronicle, alliances of kinship and family traditions | 3 |
| major | Major Decisions (native) | Found kingdoms and great territorial or throne claims | 9 |
| decisions | Decisions (native) | Personal and routine decisions | 6 |
| debug | Debug (native) | Recovery and developer tools | 3 |

Total: 103 decisions across 38 files. Existing individual sort_order and major fields are preserved. Each group is collapsible in CK3. Only Ice and Fire retains the pre-existing large-button layout and important-group flag; the new operational categories use compact native layout. Moving a decision out of an important group can change its default alert priority; the player can still configure important decisions.

When adding a decision, assign decision_group_type to the narrowest appropriate category. Do not copy vanilla group definitions or edit the decision GUI merely to add categories. Localize new group keys as decision_group_type_<id> in both languages.
