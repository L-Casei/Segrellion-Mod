# Living Legacy of the Flamelands

## Beacon capital fix (CK3 1.19 / AGOT 0.5.2.1)
AGOT's startup action was resetting the ducal seat to Greenpall for starts before 236 AC, after this mod's history had established the Beacon. The included version-matched `common/on_action/agot_on_actions/agot_game_start.txt` changes that cutoff to the Beacon's foundation on `8144.1.28`. Other AGOT startup behavior is unchanged.

The installed landed titles already put `c_farring_cross` and `b_castle_farring` first and declare the correct capital. The old `tools/patch_beacon_duchy_capital.py` only edits that static definition and is not the fix for this startup issue. See [beacon-duchy-capital-hotfix.md](beacon-duchy-capital-hotfix.md) for existing-save repair and validation.

## QA checklist
- 144 AC: Beacon duchy slot; normal Academy 01 -> 02 -> 03; other four buildings unchanged.
- 160 AC, 195 AC: historical academy; 216 AC onward: abandoned -> restored 02 -> restored 03; reinstitute Riders only at full academy. Historic construction dates 150/168/174 are provisional.
- Trueflame before 150 AC: decision without rumour; 300 gold, peace, adult Segrellion holder or spouse; 90+45 day narrative expedition; no duplicate sword; sickness on return; historical later bookmarks unaffected.
- 144 AC: Argella attacks; Edmure joins; Rolland if landed joins, otherwise temporary 400-man retinue. AI Errol/Penrose answer; other AI vassals refuse. Human vassals retain choice. Test victory, defeat, white peace and player as Argella; defeat must transfer Stormlands and queue refuge. Canonical 146 date remains for later bookmarks, 144 scenario begins early as requested.
- Aeryn only: Oaths call all living eligible landed allies, cooldown one year.
- Regional pool: 37 primary ideas plus two continuation events and two egg outcomes. 65% yearly per distinct kingdom/empire holder, 15-year per-character individual cooldown; one-off discoveries tracked globally. Legacy variants are current-ruler identities; no assumptions that every historical predecessor was born. Most other lore deliberately uses generic past figures. No dynasty restriction.
- New content uses existing DDS assets and English/Spanish localization.
- Static checks only; in-game startup, CB, scripted modifiers, scope validity and AGOT compatibility still need verification.
