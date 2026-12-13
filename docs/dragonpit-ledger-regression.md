# Dragonkeepers' Register — regression checklist
- Start in 166 AC and check that Maenor stays in the Great Dragonpit. The historical repair is unchanged.
- Open Manage the Dragonpits. Verify the total active county pits and housed dragons, and all four menu actions. With one active pit, Move is disabled, but Inspect and Release remain available. With no housed dragons, Move and Release are disabled.
- Inspect an empty pit: count zero, no dragon option. Inspect populated pits: each option shows the dragon's actual name, age and prowess; detail shows size, dread and rider. No empty dynamic localization.
- Build a third generic Dragonpit. It appears automatically. With four or more pits, Next page appears and every pit is listed once. With 10 residents, expect pages of 3, 3, 3, 1.
- Move: only occupied source pits are offered; empty destinations are allowed. Confirm the selected dragon, source and destination; verify native dragons_in_pit lists, in_dragonpit flag, pitted_dragon_location and modifier. No changed rider. Check the same choice survives time advancement.
- Release: select occupied pit and resident; confirm. Native county list, flag and location are cleared, the rider is unchanged, and canonical housing does not override the manual choice.
- Busy dragons remain inspectable but cannot be moved or released. Loss of source/destination ownership or inactive pit invalidates confirmation.
- White Guard: test recognized knight trait and completed squire track, both own court and outside court; verify visible Diplomacy action, explanation for ineligible adults and the vacancy after a member dies. A lord who refuses or knight who declines must not be recruited.
- Runtime CK3 and error.log verification required. No historical Maenor logic changed.
