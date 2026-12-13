# Beacon gameplay rebalance

User-directed revision: earlier design intentionally deferred bonuses, resulting in buildings that only charged money. This replaces those costs-only definitions with meaningful native modifiers on all 70 architecture tiers and 47 fit-outs. The basic keep pays 10 gold/month once; keep administration and service wing produce savings. Selected luxury/security wings cost additional small amounts, with benefits. Existing IDs, historic tier presets, visuals, build costs/times, compatibility and on_complete logic retained. Values are cumulative incremental modifiers, following native estate syntax. Native effects apply to eligible domicile holder, not strictly physical presence or condition; this intentionally relaxes the previous design's residence-only limits in response to user feedback. No extra decisions, regiment creation, artifact generation or new institution. The original Red Keep archive was unavailable this turn: its base-upkeep philosophy is user supplied; modifier keys cross-checked against AGOT 0.5.2.1 native estate buildings (CK3 1.19.0.6); learning is a standard attribute modifier. No runtime test. AI upgrades remain disabled pending projected reserve checks.

## Architectural net monthly gold before interiors
- 132: -10
- 144: -8.65
- 166: -7.05
- 193: -6
- 217: -6.05
- 257: -6.1
- 284: -6.15
- 300: -6.15
- max: -5.25

## Tier increments
### ancestral_keep
1. domicile_monthly_gold_add -10, domicile_monthly_prestige_add 0.05, domicile_external_slots_capacity_add 13
2. domicile_monthly_gold_add 0.5, monthly_stewardship_lifestyle_xp_gain_mult 0.02
3. domicile_monthly_gold_add 0.5, domicile_build_speed -0.05
4. domicile_monthly_gold_add 0.5, domicile_monthly_prestige_add 0.1, dynasty_house_opinion 1
5. domicile_monthly_gold_add 0.5, domicile_monthly_prestige_add 0.1, monthly_court_grandeur_change_add 0.1

### tower
1. character_travel_safety 1
2. character_travel_safety 1
3. domicile_monthly_prestige_add 0.05
4. domicile_monthly_gold_add -0.05, domicile_monthly_prestige_add 0.1, character_travel_safety 2
5. domicile_monthly_prestige_add 0.15, monthly_dynasty_prestige 0.03

### great_hall
1. courtier_and_guest_opinion 1
2. monthly_diplomacy_lifestyle_xp_gain_mult 0.02
3. domicile_monthly_gold_add -0.1, domicile_monthly_prestige_add 0.15
4. domicile_monthly_gold_add -0.1, courtier_and_guest_opinion 2, monthly_court_grandeur_change_add 0.1
5. domicile_monthly_gold_add -0.1, domicile_monthly_prestige_add 0.2, monthly_diplomacy_lifestyle_xp_gain_mult 0.03

### main_gate
1. enemy_hostile_scheme_success_chance_add -1
2. enemy_hostile_scheme_success_chance_add -1, domicile_monthly_gold_add 0.1
3. enemy_hostile_scheme_success_chance_add -2
4. domicile_monthly_gold_add 0.1, enemy_hostile_scheme_success_chance_add -1
5. enemy_hostile_scheme_success_chance_add -2

### white_guard_quarters
1. enemy_hostile_scheme_success_chance_add -1
2. enemy_hostile_scheme_success_chance_add -1
3. enemy_hostile_scheme_success_chance_add -2
4. domicile_monthly_gold_add -0.1, enemy_hostile_scheme_success_chance_add -1, monthly_intrigue_lifestyle_xp_gain_mult 0.02
5. domicile_monthly_gold_add -0.1, enemy_hostile_scheme_success_chance_add -1, domicile_monthly_prestige_add 0.05

### training_grounds
1. monthly_martial_lifestyle_xp_gain_mult 0.02
2. monthly_martial_lifestyle_xp_gain_mult 0.02
3. monthly_martial_lifestyle_xp_gain_mult 0.03
4. domicile_monthly_gold_add -0.05, monthly_martial_lifestyle_xp_gain_mult 0.03
5. domicile_monthly_gold_add -0.1, domicile_monthly_prestige_add 0.1, prowess 1

### war_council
1. monthly_martial_lifestyle_xp_gain_mult 0.01
2. monthly_martial_lifestyle_xp_gain_mult 0.02
3. monthly_martial_lifestyle_xp_gain_mult 0.02
4. domicile_monthly_gold_add -0.05, advantage 1
5. domicile_monthly_gold_add -0.05, monthly_diplomacy_lifestyle_xp_gain_mult 0.02, monthly_martial_lifestyle_xp_gain_mult 0.02

### private_chambers
1. stress_gain_mult -0.01
2. dynasty_house_opinion 1
3. domicile_monthly_gold_add -0.05, stress_loss_mult 0.04
4. domicile_monthly_gold_add -0.05, negate_health_penalty_add 0.05
5. domicile_monthly_gold_add -0.1, stress_gain_mult -0.04, dynasty_house_opinion 2

### moonbloom_gardens
1. stress_loss_mult 0.02
2. stress_loss_mult 0.03
3. domicile_monthly_gold_add -0.05, stress_loss_mult 0.04
4. domicile_monthly_gold_add -0.05, stress_gain_mult -0.03
5. domicile_monthly_gold_add -0.05, stress_loss_mult 0.04

### family_crypt
1. domicile_monthly_piety_add 0.05
2. dynasty_house_opinion 1
3. domicile_monthly_piety_add 0.1
4. monthly_dynasty_prestige 0.03
5. domicile_monthly_gold_add -0.05, domicile_monthly_piety_add 0.1, monthly_dynasty_prestige 0.04

### ancestral_vault
1. monthly_stewardship_lifestyle_xp_gain_mult 0.01
2. domicile_monthly_gold_add 0.1, enemy_hostile_scheme_success_chance_add -1
3. domicile_monthly_gold_add 0.1, monthly_stewardship_lifestyle_xp_gain_mult 0.02
4. domicile_monthly_prestige_add 0.1
5. domicile_monthly_gold_add 0.1, monthly_dynasty_prestige 0.03

### library
1. monthly_learning_lifestyle_xp_gain_mult 0.02
2. monthly_learning_lifestyle_xp_gain_mult 0.03
3. domicile_monthly_gold_add -0.05, monthly_stewardship_lifestyle_xp_gain_mult 0.02
4. domicile_monthly_gold_add -0.05, monthly_learning_lifestyle_xp_gain_mult 0.04
5. domicile_monthly_gold_add -0.05, monthly_learning_lifestyle_xp_gain_mult 0.04, learning 1

### guest_chambers
1. courtier_and_guest_opinion 1
2. courtier_and_guest_opinion 2
3. domicile_monthly_gold_add -0.05, monthly_diplomacy_lifestyle_xp_gain_mult 0.02
4. domicile_monthly_gold_add -0.05, courtier_and_guest_opinion 2
5. domicile_monthly_gold_add -0.1, courtier_and_guest_opinion 3, domicile_monthly_prestige_add 0.05

### servants_quarters
1. stress_gain_mult -0.01
2. domicile_monthly_gold_add 0.8, monthly_stewardship_lifestyle_xp_gain_mult 0.01
3. domicile_monthly_gold_add 0.8, domicile_build_speed -0.05
4. domicile_monthly_gold_add 1, stress_gain_mult -0.02
5. domicile_monthly_gold_add 1.2, domicile_build_speed -0.05

## UI and descriptions
47 distinct bilingual interior descriptions now explain physical use rather than repeating an upkeep sentence. Five sidebars receive explicit domicile context (native resource strings/tooltips), narrower content/labels, removal of expanding row spacers and the native background click shield. These are targeted layout fixes for screenshot clipping, not tested in-engine.
