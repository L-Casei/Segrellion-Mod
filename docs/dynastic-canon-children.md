# Dynastic canon children: first integration

The existing Canon Children rule remains Enabled/Disabled. The independent Canon Parents rule defaults to Dynastic Canon, with Strict Canon as an alternative. Both must be enabled for the new path.

Pilot families:
- Ammanda Baratheon (IAF_Baratheon_2) with Elys Fell or another eligible Fell spouse: IAF_Baratheon_3, IAF_Baratheon_4, IAF_Baratheon_Lyonel_1, IAF_Baratheon_6 and IAF_Baratheon_Tyana_1 (historical alias IAF_Baratheon_7).
- Aegon Dragonspear (Segrellion_21) with Tyana or another eligible Baratheon spouse: Stormflame_1 and twins Segrellion_27 / Segrellion_28.

Actual father owns the story and actual mother is registered without giving her the missing original identity or ending an existing pregnancy. The old exact paths are disabled only for these two groups while dynastic mode is active. The native global triggered-child list is reused; the historical Tyana alias and both twin identities are checked. If only one twin has already been created, the twin pregnancy is not repeated. Dates remain the original earliest pregnancy windows. Birth effects, DNA, dynastic identity, and other canonical story events are unchanged.

Canon Marriages enabled: AI reservations can remain until the historical wedding year, then are released so a missing original partner cannot permanently prevent marriage. Original available partners are preferred; if unavailable, an unmarried and unbetrothed AI anchor may be matched with an eligible adult unlanded AI from the required dynasty in the original marriage window. No substitute is forced on a player anchor. Already-married or betrothed characters are not separated. No candidate is fabricated.

QA checklist (requires CK3/AGOT runtime):
1. Strict mode: Ammanda + Elys and Aegon + Tyana still use their original cycles. Other spouses do not produce the listed canon children.
2. Dynastic mode: marry Ammanda to a noncanonical Fell; confirm five unique children, real father, Baratheon house, canonical Tyana identity, original birth-year windows.
3. Dynastic mode: marry Aegon to a noncanonical Baratheon; confirm Stormflame_1 and twins use actual mother, no fabricated Tyana identity, correct canonical traits.
4. Switch spouses after a canon birth; check no duplicated identities and no interruption of a normal pregnancy.
5. Canon Children disabled: no dynastic cycle. Canon Marriages disabled: no automatic pairing, manually formed eligible marriages still work.
6. Wrong dynasty: no canonical pregnancy. Dead, infertile or imprisoned parents do not start pregnancies. Test historical starts and dynamic-born identities.
7. Other family cycles, secret parentage, and original sibling unions remain unchanged.

This is a pilot, not an extension to all lineages. Native AGOT helper behavior was checked against a public source snapshot; the installed game version has not been run here.

## 160 AC regression fix

Ammanda is 11 at the 160 bookmark, becomes an adult in 165, and her first planned canon child is Alanna in 172 (earliest conception April 171). An unrelated birth in 165 is not a failed canonical birth; it is a leak in the pre-canon natural-pregnancy reservation. The actual marriage is now registered directly via on_marriage and the global monthly registration, and the actual mother is inserted into her spouse's native canon_mothers list. AGOT's canon_children_prevent_pregnancy flag is refreshed for two months while an eligible union still has pending canon children, without terminating an existing pregnancy. The new stories check monthly and recover missing story cycles using any_owned_story, rather than a potentially stale flag. The strict route remains unchanged.

Retest with Dynastic Canon and Canon Children enabled, Canon Marriages disabled, and AGOT's native canon children enabled: marry Ammanda matrilineally to Elys's brother at age 16 in 165; verify no natural pregnancy before the 171 window, then confirm Alanna and the remaining identities through 178/179. A random child already born in an old save is not removed. Run the same test with Aegon and an alternative Baratheon spouse in 195.
