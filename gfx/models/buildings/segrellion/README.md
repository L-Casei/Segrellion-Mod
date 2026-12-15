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
