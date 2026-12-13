# Canon Marriages regression

Live scripted unions require `segrellion_forced_canon_marriages_enabled`. Historical bookmark unions remain historical even with the future-marriage rule disabled.

- 144 AC campaign: Valerion (Segrellion_19) and Aemma (Segrellion_20) should be betrothed as soon as both exist, from 148.4.22; marry from 164.5.1 once both are adults.
- Rhaegar (Segrellion_18) and Elaena (Targaryen_85): betrothal from 152.1.1 and marriage from 161.1.1, before the existing exile cutoff. The known incompatible Penrose AI union is handled by the existing targeted repair.
- Edmure Tully and Alice Vladwyn (138.4.1); Harlan and Ceryse (betrothal 160, marriage 161); Donnel (164); Vera and Arlin (165); Medgar and Mellara (betrothal 166, marriage 168). Test additional Tower, Stormflame, Fair, Baratheon, Starborn and Segrellion scheduled unions.
- General authored wedding dates remain intact; generic engagement windows begin six years earlier where feasible. CK3 cannot create a betrothal between two adults; free AI adults are reserved until the wedding date.
- Existing unrelated spouses and human-character betrothals are not automatically dissolved. Incorrect engagements involving AI characters only may be replaced. Completed unions are not repeatedly recreated after divorce.
- Test an old save and new 106/126/144/166 starts, both settings of Canon Marriages, and Canon Children enabled/disabled independently. Allow the monthly global pulse to execute. Test actual newborn identities rather than only history IDs.
- Static braces checked; CK3 engine runtime and error.log validation pending.
