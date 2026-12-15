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

The four castle tiers select `segrellion_vhal_mesh` in province 4427
(`b_berryport`). Keep the three Vhal special buildings free of map assets.
The existing illustration is shared across all four tiers.

The model includes the White Horn on the northwestern rise, Blackmark,
the southern wood, and the eastern harbour. It is one static mesh with
22,212 triangles, one material and three 2048 × 2048 textures. The sea
in the Blender preview is excluded from the game mesh.

The pivot uses the AGOT building locator at (1932.107910, 0, 3131.504883)
with quaternion (0, -0.662440, 0, 0.749115). The export translates the
north-up Blender model by (-3.91, +3.23, 0) × 0.536 and then rotates it by
+82.972453 degrees around Blender Z. This compensates for the locator
rotation. Adjust the overall size with `scale` in `segrellion_vhal.asset`.

For an in-game check, inspect the harbour waterline and the castle above
the town with north up. Confirm that there is only one castle before and
after upgrading the holding or the special building.
