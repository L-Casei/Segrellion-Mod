# Canon synchronization notes (AC dates; CK3 dates use 8000 + AC)

Sources: latest All Segrellion Characters and History, 2026-12-07; The White Unicorns ancestral chronicle.

Confirmed chronology:
- War of the Stag and the Dragon: 146. War of the Two Stags: 147–148.
- Aeryn's marriage: 144; Rhaegar 144, Valerion 146, Aemma 148, Hugh 156, Aegon 160.
- Valerion dies unexpectedly in 173, not drowned. Poisoning remains disputed. Valor is devoured by Cannibal (provisional date 169.12.20); Cannibal, Vhalyrax and Benjen die in the final duel in 170.
- Samantha dies delivering Rhaegar in 190; Tyana marriage in 195 is an approximate gameplay date.
- Maegor's daughters Saera and Rhaella born approximately 151 and 153, given sanctuary in 160.
- Alys Sunrise 243; Joffrey Stormflame 258 before Aenys; Aenys's suspected murderer unconfirmed.

Open implementation checks:
- Gameplay dates authorized by author: Maenar 109 (Daenerys dies in childbirth in 109), Aemma 148, Samantha 165. Aemma marries Valerion on 164.5.1 after turning 16; Samantha is born on 165.10.2 and marries Aegon on 181.11.10 aged 16. Daeron remains born on 182.11.10. The forced-marriage window remains open through 182 AC. These exact days are gameplay anchors.
- Elaena is Targaryen_85, not Targaryen_17. Her native 150 birth is incompatible with adult motherhood in 162–164. Do not override her native birth or Maidenvault history silently.
- Saera married Baelor briefly per chronicle; his existing septon status from 165 requires a deliberate alternate-history decision before installing the marriage.
- Confirm native Reyne child dates before remapping their births; existing IDs and historical parent repair are retained.
- Starfort barony ID, Starborn later-generation parentage, remain unconfirmed.
- New historical characters do not automatically spawn in campaigns that started before their births. Dynamic cycles, scripted conflicts, relic transfers, appointments and dragon runtime behavior need dedicated in-game validation.
- Dates not given by the chronicle are explicit gameplay anchors, not new official lore.
