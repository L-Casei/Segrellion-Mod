# White Guard court positions

The active GUI override is based on the exact `window_court_positions.gui` supplied by the mod author. It uses `CourtPositionsWindow.GetCourtPositions`, rather than the newer court/council combined model. All original UI outside the available-position grid is preserved.

The active ruler's court displays The White Guard first (White Horn, First through Fourth Whiteknight), then ordinary Court Positions. Native cards retain their appointment, revoke, replacement and automation controls. Other rulers see the unchanged native grid. The denied-position foldout remains unchanged. Priorities 10000 through 9996 keep the commander first.

The header uses the temporary Guardian trait DDS. No new DDS required. The old optional generator was intended for the newer combined-model GUI and is not required for this override. When updating AGOT/CK3, compare the new upstream GUI with this file before carrying the override forward.

Static checks: exact uploaded source checksum verified, replacement restricted to one grid, balanced braces, mutually exclusive category filters. Actual GUI layout and interaction behaviour still require a game launch.
