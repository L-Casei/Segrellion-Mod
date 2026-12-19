# Office election regression checks
- Start in 166 AC and open Manage Pact. Both election entries have separate eligibility, vote, call, transition and candidate requirements.
- Legacy election stage without live ballot does not disable the election menu. Starting a ballot repairs expired transactions before acquiring the real lock. Renewal/continuity use the candidate election system rather than the old yes/no nominations.
- Open leader election as incumbent and as another member. Incumbent withdraws only when initiating. Treasurer candidates exclude the leader. Verify human ballot choices, AI replies, abstention, page navigation, tie, and timeout; delayed ballots retain serial.
- A real vote or military summons blocks elections. Expired calls and votes recover using the founder's timer; expired or malformed office elections release the lock. Dissolution and custodian change clear office ballot state.
- Verify leader and treasurer result titles, individual vote names, and that reopening after results works immediately. Existing votes should still resolve through their legacy result handler. No CK3 runtime available.

## Office ballot format regression
- Character scopes in localization use [iaf_office_candidate_1.GetName], not [scope:iaf_office_candidate_1.GetName]. Three choices per page plus Next/Review and Abstain. Prepare inside the visible ballot event. A final page can return to page one without casting a vote. Check 4, 5, 6, 9 and 21 eligible members; all votes count, the first 20 appear in the report with a notice if the list is longer.
- The incumbent is a candidate when another member initiates a leader election, but withdraws if initiating it personally. Check both cases, ties, expired serials, changed membership and the 30 day timeout.
