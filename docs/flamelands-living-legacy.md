# Living Legacy of the Flamelands

## Required map fix (AGOT 1.19)
The duchy title history already uses set_capital_county. The actual duchy building slot is selected from the first county in the static landed title definition, not that history effect. The repository does not contain AGOT's source landed-title file. Run from this repository:

    python tools/patch_beacon_duchy_capital.py "C:\Program Files (x86)\Steam\steamapps\workshop\content\1158310\2962333032"

Use the actual AGOT installation directory if different. The tool writes a version-matched copy to the identical relative path under this submod, moves c_farring_cross to first county in d_wendwater_forest and b_castle_farring to first barony, sets capital = c_farring_cross, preserves all other titles and refuses to overwrite an existing different override. Commit that generated file separately. Start a new campaign. Do not copy a newer 1.20 title file into a 1.19 install.

## QA checklist
- 144 AC: Beacon duchy slot; normal Academy 01 -> 02 -> 03; other four buildings unchanged.
- 160 AC, 195 AC: historical academy; 216 AC onward: abandoned -> restored 02 -> restored 03; reinstitute Riders only at full academy. Historic construction dates 150/168/174 are provisional.
- Trueflame before 150 AC: decision without rumour; 300 gold, peace, adult Segrellion holder or spouse; 90+45 day narrative expedition; no duplicate sword; sickness on return; historical later bookmarks unaffected.
- 144 AC: Argella attacks; Edmure joins; Rolland if landed joins, otherwise temporary 400-man retinue. AI Errol/Penrose answer; other AI vassals refuse. Human vassals retain choice. Test victory, defeat, white peace and player as Argella; defeat must transfer Stormlands and queue refuge. Canonical 146 date remains for later bookmarks, 144 scenario begins early as requested.
- Aeryn only: Oaths call all living eligible landed allies, cooldown one year.
- Regional pool: 37 primary ideas plus two continuation events and two egg outcomes. 65% yearly per distinct kingdom/empire holder, 15-year per-character individual cooldown; one-off discoveries tracked globally. Legacy variants are current-ruler identities; no assumptions that every historical predecessor was born. Most other lore deliberately uses generic past figures. No dynasty restriction.
- New content uses existing DDS assets and English/Spanish localization.
- Static checks only; in-game startup, CB, scripted modifiers, scope validity and AGOT compatibility still need verification.
