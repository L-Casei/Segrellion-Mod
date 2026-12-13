# Beacon sidebar first pass (CK3 1.19.0.6)
Five extra bookmark tabs for the two Beacon governments only. Native overview and construction remain. No economic balance, historical canon, decisions or game-state mutations.
- Chronicle: links to landed castle title (use its native History button) and ruler's primary title; completed tiers from persistent castle record. No custom historical narrative or inline past-owner portraits yet.
- Accounts: native monthly gold/prestige/piety breakdowns and current ruler's available gold. No independent treasury.
- Household: ruler, primary spouse, player heir, court count and employed court positions. Not a physical residence list.
- Relics: actual inventory with artifact detail links; all owned artifacts, not exclusively historical relics. No spawning or transfer.
- Defences: war status, recorded levels of defensive wings, existing White Guard institution trigger, castle-title link. No invented siege supplies/damage.
- Tab state mutually exclusive and reset when opening the domicile or clicking a native tab/building.
## Compatibility
Merged the exact six upstream changes from the user-supplied AGOT window_domicile.gui (normalized text fingerprint FNV-1a 81ac1565, 117489 characters), verified by reconstructing the supplied file from the original base. Pirate tab restrictions and rename restrictions, AGOT camp header localization, and disabled tooltip margin retained. Beacon uses native domicile name in a separate conditional header. Other mods replacing the file may conflict. No CK3 runtime available.
## Test
Open Beacon; check five tabs, switch/close/reopen, native overview/buildings/edit mode/hide UI; check title, family, artifact links and values. Test ordinary estate/camp/pirate domicile (no Beacon tabs, normal controls intact). Check error.log for GUI, script value, datamodel errors. No extra DDS required.
