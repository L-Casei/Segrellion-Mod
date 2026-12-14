# Beacon garden respite (phase IV)

Standalone ordinary decision (decision_group_type = decisions), replacing the old garden option under Visit the Beacon. Free, annual personal cooldown, actual eligible owner, adult, able to act, not travelling, physically at province 4373, garden tier II or higher, condition at least 15 and not under repair. Existing library and Great Hall visits remain. No building or GUI changes.

Weighted outcomes: 55% quiet walk, 20% heart tree reflection (Quiet Lake III+), 13% conversation with present adult courtier, 7% memory, 3% exceptional Moonbloom, 2% romantic encounter. Unavailable outcomes fall back to quiet walk without increasing the weights of other rare branches. All normal options give stress relief. Moonbloom requires established cultivation and is delivered using the existing non-unique Moonbloom artifact effect; successful collection imposes a ten-year castle-wide cooldown for this new decision. Original travel/lore events are not changed. The heart-tree branch uses the Quiet Lake tier as the current scenery proxy; there is no separate verified tree flag.

Romantic encounters use an adult spouse or mutually attracted adult courtier (existing partner or both unmarried, excluding close family for new partners), opinion >=30, neither imprisoned/incapable/travelling, both physically present. The host invites, companion receives an independent accept/refuse event, host can then agree or leave. The native had_sex_with_effect handles the actual accepted encounter; no automatic lover relationship is created. Refusal causes no punishment. AI can use the garden decision when stressed.

## In-game tests
- 144/166 AC: confirm ordinary decision shows only for the eligible owner and is available when physically at the Beacon; try travelling, imprisonment, damaged/repairing gardens and garden tier I.
- Test each event by debug triggering iaf_beacon_garden.1000 with a valid owner. Check stress and 180-day character modifiers, opinion, and annual cooldown.
- Use tier II versus III for the lake outcome; introduce Moonblooms through Moonbloom Beds or Gardens IV and test artifact delivery and ten-year lock.
- Inspect romantic eligibility, acceptance, refusal, changed location/availability between events, and vanilla pregnancy/memory behaviour. Both adults must agree; the invitation alone never triggers the intimacy effect.
- Check error.log for trigger syntax, native scope/portrait behaviour, and artifact effect. Static tests alone cannot establish runtime compatibility.
- Existing art is provisional until the supplied DDS arrive. No game runtime available.
