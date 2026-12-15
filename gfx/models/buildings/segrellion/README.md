# The Beacon

The castle stands in province 4373 (`b_castle_farring`). Its existing province
overrides in `common/buildings/zz_if_holding_art_patch.txt` and the five stages
of the special building in `common/buildings/segrellion_special_buildings.txt`
all select `segrellion_beacon_mesh`. The county illustration remains independent.

The static mesh is 13.094 units wide, about three times the visible width of
`building_western_castle_04`. The origin is at ground level, with the rocky
base extending below it. To adjust the footprint, change `scale` in
`segrellion_beacon.asset`. The three local DDS textures use a single UV set
and the winter shader. The beacon flame is modeled geometry.

For a map check, zoom in on Castle Farring at the 144 AC start and again
after a castle upgrade. Check the gate at ground level, the light tower,
nearby settlement markers and the snowy appearance in winter.
