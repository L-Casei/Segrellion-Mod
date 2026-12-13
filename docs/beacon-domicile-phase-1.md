# The Beacon residence: phase 1

Baseline: descriptor.mod declares CK3 1.19.0.6. A native custom domicile title without relying on a vanilla government type is introduced in CK3 1.20 (create_domicile_title). This initial test uses an isolated event widget and title-scoped state, not the native domicile engine. No government, title history, Dragonpit, duchy building, or White Guard institution behavior is overridden.

## Testing

1. Load a bookmark as the actual holder of b_castle_farring.
2. Open Decisions, dynasty group, Manage the Beacon.
3. Confirm panorama and five building icons load, select each building, check image and displayed level.
4. Buy an upgrade; confirm the stated gold cost and +1 level, then close and reopen. Check max level and insufficient-gold restrictions.
5. The White Guard Quarters start at 0 and cannot be upgraded without the existing White Guard institution trigger. No knights are created.
6. Save/reload. Transfer/inherit b_castle_farring and confirm levels are retained by the castle and the former holder loses access.
7. Test a non-Beacon ruler, and check error.log for iaf_beacon_domicile and event_window_widget_iaf_beacon.
8. Test without Roads to Power. This prototype does not directly require a DLC API.

Prices are placeholders (100–150 gold, instant upgrades). No income, modifiers, construction times or upkeep are applied. The remaining building art was not in the source commit. Map hotspots and the native domicile title remain outstanding. Native 1.19 support needs a separate compatibility test; do not change landed rulers' government types to force the domicile.
