# Beacon household corruption (phase II)

## Scope and accounting
The Beacon is the direct holding title b_castle_farring, independent of the current owner. Unresolved crimes are references to characters on the title's variable list; each culprit stores the actual stolen amount. Gold is generated from an abstract administrative revenue pool (not the personal balance of the Lord and not the Four Banners pact treasury). A 120-day holding-wide opportunity lock and three-year personal cooldown limit the money generated. One unresolved theft or restitution debt per culprit. No world-wide character scans.

Councillors of the actual holder can steal; direct vassals with stewardship >=10 need greedy, deceitful or ambitious. AI decisions favour greedy/deceitful characters and exclude honest/just AI. Human eligibility does not require these personality traits for councillors.

## Investigation
A holder with Keep II, Servants' Quarters II and an available councillor pays 25 gold, or 60 for a thorough audit. The title stores investigator, current suspect, progress and cooldown. Up to three existing cases are selected sequentially; only living current subjects are eligible. No generated culprit or fabricated accusation. A suspect can spend 0/20/45 gold to reduce discovery chance by 0/20/40 points. The detection value is clamped between 5 and 95, computed as 55 + 2*investigator intrigue + 0.5*investigator stewardship - 2*suspect intrigue - cover + 15 if thorough. A 30-day timeout resolves an unanswered cover event; the audit session expires at 180 days. Failed cases remain on the ledger. An exposed culprit gains a five-year public modifier.

## Judgment
Immediate restitution transfers the actual amount to the current holder if the culprit can afford it; otherwise a persistent debt and prestige penalty are created. A repayment decision transfers the amount only when affordable. No free money is created by repayment. The other options are imprisonment, pardon, execution, the Night's Watch for eligible men, or exile for eligible women. Landed exile/Watch sentences require a living heir distinct from the current Beacon holder, and use the existing mod's succession transaction pattern without touching unrelated oathbreaker flags. The ruler's personal balance is not reduced by theft. No sexual coercion.

## Runtime test matrix
1. At 166 AC select a Beacon councillor or eligible direct vassal, open the theft decision and divert 40/80. Confirm that the lord's gold is unchanged and the culprit receives precisely that amount. Decline: no resources or cooldown gained. Repeat: blocked until eligible.
2. As owner, upgrade Keep II and Servants II if necessary, open the audit. Try no crimes, one crime, multiple crimes and a failed investigation. Confirm the named culprit is real only when found.
3. Switch between two playable characters in debug/saves to test concealment, no answer, insufficient funds, and an investigator with higher/lower intrigue. Check delayed-event scopes, prevention of duplicate outcomes, and the 3-case limit.
4. Force a restitution verdict with enough/insufficient money; check real transfer, debt, and eventual repayment. Test a new owner after succession.
5. Test the Wall and exile with landed/unlanded eligible subjects, valid/missing heirs, and an absent Night's Watch holder; verify no titles pass to the investigator. Confirm execution and imprisonment work with native effects.
6. Death, loss of title, change of liege or prolonged unanswered judgment: no stale punishment; session expires, unpaid undiscovered cases remain. Confirm save/load preservation.
7. Check error.log and script_docs for list operations, variable scope chains, random chance script values, dynamic event scopes, and native judgment effects. No CK3 runtime is available to this editor.

## Limits
No treasury GUI or actual Flamelands treasury has been created. The abstract fund is rate-limited, not a balance with income and expenditures. Only current subjects can be tried; former subjects and dead suspects are not prosecuted by this chain. Restitution is payable once affordable, not automatic negative personal gold. If a judgment becomes invalid mid-event, the session may expire before a new audit becomes available. All decisions use existing provisional Beacon artwork. English and Spanish localization included.
