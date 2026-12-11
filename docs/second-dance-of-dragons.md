# Second Dance of Dragons (draft integration)

Historical anchors (revised with author decisions):
- Aeryn: 128.4.27 – 167.6.13 AC (39), death_segrellion_lingering_curse.
- Valerion: 146.6.9 AC; heir and Icebringer at 14, 160.6.9.
- White Hall and Trueflame: one year later, 161.6.9; actual canon birthdays are used in live campaigns.
- Samantha: 165.10.2. Existing Valerion/Aemma marriage and canon child cycle retained.
- Elaena keeps native birth 150.10.15; wedding 166.11.1. Aemon 167.8.3 and Maelor 168.7.4 (revised dates); native pregnancy story added, with exact historical dates used at bookmark starts and birth windows in campaigns.
- Stormcloud (native `dragon_stormcloud`) survives the 129 AC escape with Aegon III, retains a weakened physique, and is claimed by Elaena on 166.11.1 (provisional date). Rhaenys, Elaena, Silverwing and Stormcloud all die on 168.11.14 in historical starts. Live collision requires the Second Dance to remain active and both canonical rider/dragon bonds to exist. No unconditional calendar death of Silverwing in live campaigns, no new dragon or resurrection.
- Trueflame: Rhaenys -> Rhaegar (161) -> Aegon (168, Valerion victory) -> Maelor (190, Kingsguard) -> Aegon (196, historical death of Maelor). Live gift requires Aegon to own both unique swords and Maelor actually to be a Kingsguard.
- Maegor Correy shares Rhaegar's historical exile in 168.12.1. In live campaigns the exile fires if Valerion wins and Maegor is unlanded. Noblewood's current historical holder in 168 is Correy_49, not Maegor. No unsupported title grants.
- Historical outcome: 168.12.1, Rhaegar to the Wall; Aegon receives White Point/White Hall. Runtime outcome is not date-based.

Game rule enabled by default; disabled means no future scripted cycle. An earlier unrelated death, missing heir, lost title, or absent artifact can prevent its associated step. Trueflame is not conjured in games started before its discovery. Confirmed regional supporters: AI direct vassals of Correy, Pyle and Wendwater only. This is not a full AGOT megawar split. White peace and invalidation do not impose an exile.

## In-game test matrix (not yet run)
1. Start 144 AC, reach Valerion's 14th and 15th birthdays; verify heir, swords' unique artifact IDs and castle ownership, opinion and messages.
2. Start 160 and 161 historical starts; verify artifact owners, disinheritance and historical land changes, repeat after saving/loading.
3. Start 166/167 and check both marriages; verify Samantha and both new canon children births, unique identities and the marriage.
4. Simulate June 167, confirm curse death, succession and single war; check that vassal attackers actually raise independent troops and are valid war participants.
5. Win as both sides using debug war score; inspect kingdom, duchy, county, vassal hierarchy, former spouses, claims, actual Night's Watch membership and court. If Rhaegar loses, Aegon should receive White Hall.
6. Verify Stormcloud survives 129 AC in historical starts, is ridden by Aegon III and later Elaena, and that both dragons survive the historical collision date in a campaign where the war ends early. Check the collision while the war is still active, and Trueflame handoff on a later Kingsguard appointment. Check native AGOT descendants of Elaena, including Velaryon_45 and Velaryon_46, who originally are born after her new death. Their parentage is not resolved in this draft; other vanilla families need audit.
7. White peace, death during war and missing Night's Watch title: confirm no forced exile of a winner or unrelated actor.
8. Disabled game rule, alternate succession, absent Trueflame and third-party artifact ownership; confirm no duplication or inappropriate transfer.

Static checks are not a substitute for CK3's runtime validation. The CB's vassal-war behavior and AGOT Night's Watch transfer require in-game confirmation.
