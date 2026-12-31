# The Beacon

The four castle tiers in `common/buildings/zz_if_holding_art_patch.txt` select
`segrellion_beacon_mesh` and the county illustration in province 4373
(`b_castle_farring`). Keep all five special building stages free of map assets.
CK3 places the special building separately, near the bridge.

The static mesh is 13.094 units wide, about three times the visible width of
`building_western_castle_04`. The origin is at ground level, with the rocky
base extending below it. To adjust the footprint, change `scale` in
`segrellion_beacon.asset`. The three local DDS textures use a single UV set
and the winter shader. The beacon flame is modeled geometry.

For a map check, zoom in on Castle Farring at the 144 AC start and again
after a castle upgrade. Verify that only the primary castle appears, the
bridge is clear, and the masonry and slate remain distinct in sunlight.

# Vhal

Castle tiers 1–4 select `segrellion_vhal_mesh` in province 4427
(`b_berryport`). Keep the three Vhal special buildings free of map assets.
The existing illustration is shared across all four tiers.

White Horn stands on the northwestern rise. The western and southern
slopes are clear for AGOT's existing trees. Blackmark sits on a raised
terrace with white limestone walls, a horned gate, a market and a lower
eastern quay. Only the small orchard trees and castle gardens are baked
into the model. The static mesh uses 25,077 triangles, one material and
three 2048 × 2048 textures. The preview sea is excluded.

The palisade is a graphical background building. The local override of
`common/buildings/99_background_graphics_buildings.txt` selects `walls_00`
and excludes `walls_01_tribal` and `walls_01` through `walls_04` when
`iaf_vhal_has_custom_walls_trigger` matches a tier 1–4 castle in province 4427.
AGOT defines tier 5 separately, so it retains its original graphics.
This changes only the graphics. When merging a new version of that file,
preserve all six trigger calls. Other mods replacing the same file can
restore the stock wall if they load later.

The pivot uses the AGOT building locator at (1932.107910, 0, 3131.504883)
with quaternion (0, -0.662440, 0, 0.749115). The export translates the
north-up Blender model by (-3.91, +3.23, 0) × 0.536 and then rotates it by
+82.972453 degrees around Blender Z. This compensates for the locator
rotation. Keep `scale = 1.0` to preserve the fit with the shore and trees.

For an in-game check, inspect Vhal from both sides with the province
selected and deselected. Check the road between the gates, trees near
the west gallery, waterline at the quays and visibility of the timber
fence. Repeat after a castle or fortification upgrade, as the external
wall may change height. Verify that only one castle appears.

# Starfort

Castle tiers 1–4 in Noblewood (province 4385) use the Starfort mesh and
holding illustration. The map depicts the family seat even before the
founding decision. The decision, cost, name and special building levels
remain independent of its appearance. Keep the special building free of a
second mesh. The six checks of `iaf_starfort_has_custom_walls_trigger`
in `99_background_graphics_buildings.txt` hide the generic wall at these tiers.

The AGOT locator is (1923.544312, 0, 2925.321289) with quaternion
(0, 0.279474, 0, -0.960154). The gateway and stone bridge face southeast
along the west bank of the river. The exported mesh compensates for the
locator rotation. Its 22,726 triangles include the cliff, bridge and
stone steps. The surrounding forest and water belong to the game.

Check the bridge landing against the river, and check tree clearance on
the western slope. Verify that upgrading the castle retains a single
curtain wall. Check that the normal wall still appears in nearby holdings.
