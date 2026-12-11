# White Guard court positions

The active GUI override is based on the exact `window_court_positions.gui` supplied by the mod author. It uses `CourtPositionsWindow.GetCourtPositions`, rather than the newer court/council combined model. All original UI outside the available-position grid is preserved.

The active ruler's court displays The White Guard first (White Horn, First through Fourth Whiteknight), then ordinary Court Positions. Native cards retain their appointment, revoke, replacement and automation controls. Other rulers see the unchanged native grid. The denied-position foldout remains unchanged. Priorities 10000 through 9996 keep the commander first.

The header uses the temporary Guardian trait DDS. No new DDS required. The old optional generator was intended for the newer combined-model GUI and is not required for this override. When updating AGOT/CK3, compare the new upstream GUI with this file before carrying the override forward.

Static checks: exact uploaded source checksum verified, replacement restricted to one grid, balanced braces, mutually exclusive category filters. Actual GUI layout and interaction behaviour still require a game launch.

## Appointment and layout repair

All five seat keys resolve to their own DDS in `gfx/interface/icons/court_position_types`, using the existing Whiteknight image. The category grids now filter at their immediate container level and use `maxhorizontalslots = 3` instead of source-index wrapping. Native cards remain intact. Newly appointed knights receive and equip their sword and regalia cloak automatically; monthly reconciliation backfills missing first-time equipment to active sworn members. Lifetime flags prevent duplicates and the paid armour commissions remain separate. Verify grid compaction and both artifact slots in-game.

## Layout regression repair

The active category grids use native `datamodel_wrap = 3`, direct 180 x 228 court-card items with visibility on the item, and a two-row minimum for the five White Guard seats. The standard non-White Guard and denied grids remain untouched. Static checks do not replace an in-game layout test.
