# Four Banners expansion: testing notes

- The common treasury starts at 0. Voluntary deposits and payments use 50/100/250 gold. A donor must have sufficient gold. No forced peacetime contributions.
- The leader may grant funds to another member. A leader requesting funds needs independent approval from the eligible signatory with the highest diplomacy. Requests and grants have a six-month cooldown per recipient; pending requests expire after 45 days.
- Direct payments can be made in war or peace. A rejected voluntary request is not oathbreaking.
- The leader can host a native council activity in the capital for 75 gold or plan it from the activity menu. A two-year shared cooldown applies. Arrival, debate and closure phases grant opinion or allow financial support and mediation.
- Mediation requires both parties to consent, excludes active wars between them and has a one-year shared cooldown. A successful mediation removes rivalry and grants mutual opinion.
- The archive retains the latest 48 entries, including ballot totals, war calls, replies, actual payments, grants, mediation and council completion. War records retain caller/opponent and call number rather than relying on a deleted war object. No invented pre-update history. Former signatories retain access.
- On dissolution, the balance is divided among surviving signed rulers, with remainder allocated to one of them. If none survive, the fund remains inaccessible; no gold is created.

## In-game test matrix (not executed here)

1. 160 AC bookmark, initial four members: open fund, deposit 100; verify personal -100 and common +100.
2. As a different member, request 50; accept as leader; verify common -50 and recipient +50. Test rejection, insufficient balance, stale letter and leader self-request.
3. Give 100 and request 50 in peace; verify debit, credit, notification, archive.
4. Trigger military-only, gold-only and both war summons; compare archive and actual aid. End a war, verify old record remains.
5. Pass and reject a ballot, including renewal; verify archived proposer, yes/no/abstention totals.
6. Convene activity, accept invitations, travel, progress all three phases, check opinion and contribution.
7. Mediate an actual rivalry; accept on both sides or refuse on either side; check outcomes, stale letters and cooldown.
8. Dissolve on Aeryn's death; check fund distribution and archived entries.
9. Save/load an active pact, including a pending grant, then verify balances and scope references.

## Unified decision UI
Players use Pact of the Four Banners with nine native selectable options. Selection is a preview; confirmation executes the chosen action. Foundation remains a separate historical decision; personal diplomacy stays in character interactions. AI-only decisions retain the old autonomous schedules. The council is launched exclusively through the shared effect, not the activity planner; 75 personal gold is charged once in that effect. Activity phases advance only from on_phase_active. Test selector availability, switching between options without effects, insufficient balance, stale letters, invitations, cost and phase timing in CK3. No save variables renamed.

## Diplomacy and mediation UI
All five remaining character interactions have explicit descriptions/effect previews. Voluntary transfers show the payer and beneficiary with positive cost magnitudes, and the actual payment remains hidden from the generic engine preview. Mediation is now the tenth option of the unified pact decision (leader only); it lists unique eligible pairs, six per page, with opinion previews and a two-portrait confirmation. Opening the list is free and does not send letters. Old pending mediation letters still use their original event IDs. Council debates open the same overview. Test in CK3: all three sums, insufficient funds, voluntary decline, expulsion of founder/non-founder, new invitations, no disputes, unilateral hostility, rival pair, >6 disputes and both consent paths.
