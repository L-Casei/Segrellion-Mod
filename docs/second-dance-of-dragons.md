# Second Dance of Dragons (draft integration)

Historical anchors:
- Aeryn: 128.4.27 – 167.6.13 AC (39), death_segrellion_lingering_curse.
- Valerion: 146.6.9 AC; heir and Icebringer at 14, 160.6.9.
- White Hall and Trueflame: one year later, 161.6.9; actual canon birthdays are used in live campaigns.
- Samantha: 165.10.2. Existing Valerion/Aemma marriage and canon child cycle retained.
- Elaena/Rhaegar: existing intended marriage date 166.11.1; improved historical and runtime marriage setup. Aemon (162.12.3) and Maelor (164.2.4) precede that date. Do not shift these birth dates or Elaena's base AGOT age without author approval; live children are not implemented in this draft.
- Historical outcome: 168.12.1, Rhaegar to the Wall; Aegon receives White Point/White Hall. Runtime outcome is not date-based.

Game rule enabled by default; disabled means no future scripted cycle. An earlier unrelated death, missing heir, lost title, or absent artifact can prevent its associated step. Trueflame is not conjured in games started before its discovery. Provisional regional supporters: AI direct vassals from Pyle/Rambton/Lonmouth and AI vassals favorable to Rhaegar and hostile to Valerion. This is not a full AGOT megawar split. White peace and invalidation do not impose an exile.

## In-game test matrix (not yet run)
1. Start 144 AC, reach Valerion's 14th and 15th birthdays; verify heir, swords' unique artifact IDs and castle ownership, opinion and messages.
2. Start 160 and 161 historical starts; verify artifact owners, disinheritance and historical land changes, repeat after saving/loading.
3. Start 166/167 and check both marriages; verify Samantha and reconcile Rhaegar children after the author resolves the dates.
4. Simulate June 167, confirm curse death, succession and single war; check that vassal attackers actually raise independent troops and are valid war participants.
5. Win as both sides using debug war score; inspect kingdom, duchy, county, vassal hierarchy, former spouses, claims, actual Night's Watch membership and court. If Rhaegar loses, Aegon should receive White Hall.
6. White peace, death during war and missing Night's Watch title: confirm no forced exile of a winner or unrelated actor.
7. Disabled game rule, alternate succession, absent Trueflame and third-party artifact ownership; confirm no duplication or inappropriate transfer.

Static checks are not a substitute for CK3's runtime validation. The CB's vassal-war behavior and AGOT Night's Watch transfer require in-game confirmation.
