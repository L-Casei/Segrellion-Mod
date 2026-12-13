# Beacon architectural gameplay: second balance pass

All 70 architecture tiers and 47 interior fit-outs reviewed. Effects are additive across native upgrade tracks. Base upkeep remains 10 gold, administrative savings preserved, luxury premiums retained. Every stage and fit-out has non-financial effects. Native 1.19 estate/camp/Chinese estate/yurt/Japanese manor modifier keys were checked against the reference files. Artifact conservation, defensive security, knight training, diplomacy, legitimacy, supply, health and household life are deliberately differentiated. Native character modifiers affect the owner (not every courtier, artifact or province); no new White Guard institution, direct artifact creation, event or decision. Existing IDs, construction requirements, time/cost, historical presets, condition logic, AI policy and visuals retained. Runtime validation required; exact aggregate native behavior and tooltip presentation not tested. No changes to sidebars in this balance-only commit.

## Architecture incremental modifiers
### ancestral_keep
1. domicile_monthly_gold_add -10, domicile_monthly_prestige_add 0.15, domicile_external_slots_capacity_add 13
2. domicile_monthly_gold_add 0.5, monthly_stewardship_lifestyle_xp_gain_mult 0.03
3. domicile_monthly_gold_add 0.5, domicile_build_speed -0.05, councillor_opinion 1
4. domicile_monthly_gold_add 0.5, domicile_monthly_prestige_add 0.2, direct_vassal_opinion 2
5. domicile_monthly_gold_add 0.5, domicile_monthly_prestige_add 0.25, monthly_court_grandeur_change_add 0.2, legitimacy_gain_mult 0.04

### tower
1. character_travel_safety 2
2. character_travel_safety 2, character_travel_speed_mult 0.03
3. domicile_monthly_prestige_add 0.1, character_travel_safety 1
4. domicile_monthly_gold_add -0.05, domicile_monthly_prestige_add 0.15, character_travel_safety 3
5. domicile_monthly_prestige_add 0.2, monthly_dynasty_prestige 0.04, legitimacy_loss_mult -0.03

### great_hall
1. courtier_and_guest_opinion 2, domicile_monthly_prestige_add 0.05
2. monthly_diplomacy_lifestyle_xp_gain_mult 0.03, direct_vassal_opinion 1
3. domicile_monthly_gold_add -0.1, domicile_monthly_prestige_add 0.2, legitimacy_gain_mult 0.02
4. domicile_monthly_gold_add -0.1, courtier_and_guest_opinion 3, monthly_court_grandeur_change_add 0.15
5. domicile_monthly_gold_add -0.1, domicile_monthly_prestige_add 0.25, monthly_diplomacy_lifestyle_xp_gain_mult 0.04, direct_vassal_opinion 2

### main_gate
1. enemy_hostile_scheme_success_chance_add -2
2. enemy_hostile_scheme_success_chance_add -1, domicile_monthly_gold_add 0.1
3. enemy_hostile_scheme_success_chance_add -2, enemy_hostile_scheme_phase_duration_add 3
4. domicile_monthly_gold_add 0.1, enemy_hostile_scheme_success_chance_add -1, defender_holding_advantage 1
5. enemy_hostile_scheme_success_chance_add -2, enemy_hostile_scheme_success_chance_max_add -3

### white_guard_quarters
1. enemy_hostile_scheme_success_chance_add -1
2. enemy_hostile_scheme_success_chance_add -2, monthly_intrigue_lifestyle_xp_gain_mult 0.02
3. enemy_hostile_scheme_success_chance_add -2, knight_effectiveness_mult 0.03
4. domicile_monthly_gold_add -0.1, enemy_hostile_scheme_success_chance_add -1, enemy_hostile_scheme_phase_duration_add 3
5. domicile_monthly_gold_add -0.1, enemy_hostile_scheme_success_chance_add -1, knight_effectiveness_mult 0.04, domicile_monthly_prestige_add 0.1

### training_grounds
1. monthly_martial_lifestyle_xp_gain_mult 0.02
2. knight_effectiveness_mult 0.03, monthly_martial_lifestyle_xp_gain_mult 0.02
3. knight_effectiveness_mult 0.04, monthly_martial_lifestyle_xp_gain_mult 0.03
4. domicile_monthly_gold_add -0.05, knight_effectiveness_mult 0.04, prowess 1
5. domicile_monthly_gold_add -0.1, domicile_monthly_prestige_add 0.1, knight_effectiveness_mult 0.04, knight_limit 1

### war_council
1. monthly_martial_lifestyle_xp_gain_mult 0.02
2. councillor_opinion 2, monthly_martial_lifestyle_xp_gain_mult 0.02
3. supply_capacity_mult 0.05, monthly_martial_lifestyle_xp_gain_mult 0.02
4. domicile_monthly_gold_add -0.05, advantage 1, supply_capacity_mult 0.05
5. domicile_monthly_gold_add -0.05, monthly_diplomacy_lifestyle_xp_gain_mult 0.03, monthly_martial_lifestyle_xp_gain_mult 0.03, advantage 1

### private_chambers
1. stress_gain_mult -0.02
2. dynasty_house_opinion 2, spouse_opinion 3
3. domicile_monthly_gold_add -0.05, stress_loss_mult 0.05
4. domicile_monthly_gold_add -0.05, negate_health_penalty_add 0.1
5. domicile_monthly_gold_add -0.1, stress_gain_mult -0.04, dynasty_house_opinion 2, spouse_opinion 2

### moonbloom_gardens
1. stress_loss_mult 0.03
2. stress_loss_mult 0.03, owned_personal_scheme_success_chance_add 2
3. domicile_monthly_gold_add -0.05, stress_loss_mult 0.04
4. domicile_monthly_gold_add -0.05, stress_gain_mult -0.03, domicile_monthly_prestige_add 0.05
5. domicile_monthly_gold_add -0.05, stress_loss_mult 0.05, stress_gain_mult -0.02

### family_crypt
1. domicile_monthly_piety_add 0.05
2. dynasty_house_opinion 2, domicile_monthly_piety_add 0.05
3. domicile_monthly_piety_add 0.1, monthly_dynasty_prestige 0.03
4. monthly_dynasty_prestige 0.04, legitimacy_loss_mult -0.03
5. domicile_monthly_gold_add -0.05, domicile_monthly_piety_add 0.1, monthly_dynasty_prestige 0.05

### ancestral_vault
1. artifact_decay_reduction_mult 0.05
2. domicile_monthly_gold_add 0.1, artifact_decay_reduction_mult 0.05
3. domicile_monthly_gold_add 0.1, monthly_stewardship_lifestyle_xp_gain_mult 0.03, artifact_decay_reduction_mult 0.05
4. domicile_monthly_prestige_add 0.15, artifact_decay_reduction_mult 0.05
5. domicile_monthly_gold_add 0.1, monthly_dynasty_prestige 0.04, artifact_decay_reduction_mult 0.1

### library
1. monthly_learning_lifestyle_xp_gain_mult 0.02
2. monthly_learning_lifestyle_xp_gain_mult 0.03
3. domicile_monthly_gold_add -0.05, monthly_stewardship_lifestyle_xp_gain_mult 0.03, monthly_learning_lifestyle_xp_gain_mult 0.02
4. domicile_monthly_gold_add -0.05, monthly_learning_lifestyle_xp_gain_mult 0.04
5. domicile_monthly_gold_add -0.05, monthly_learning_lifestyle_xp_gain_mult 0.04, learning 1

### guest_chambers
1. courtier_and_guest_opinion 2
2. courtier_and_guest_opinion 2, owned_personal_scheme_success_chance_add 2
3. domicile_monthly_gold_add -0.05, monthly_diplomacy_lifestyle_xp_gain_mult 0.03, different_culture_opinion 1
4. domicile_monthly_gold_add -0.05, courtier_and_guest_opinion 3, owned_political_scheme_success_chance_add 2
5. domicile_monthly_gold_add -0.1, courtier_and_guest_opinion 3, domicile_monthly_prestige_add 0.1, monthly_diplomacy_lifestyle_xp_gain_mult 0.02

### servants_quarters
1. stress_gain_mult -0.01
2. domicile_monthly_gold_add 0.8, monthly_stewardship_lifestyle_xp_gain_mult 0.02
3. domicile_monthly_gold_add 0.8, domicile_build_speed -0.05
4. domicile_monthly_gold_add 1, stress_gain_mult -0.02
5. domicile_monthly_gold_add 1.2, domicile_build_speed -0.05, stress_loss_mult 0.03

## Interior modifiers (net gold from existing file unless explicit)
### ancestral_keep
- registry: monthly_stewardship_lifestyle_xp_gain_mult 0.03, councillor_opinion 1
- solar: stress_gain_mult -0.04
- steward_office: domicile_monthly_gold_add 0.23, monthly_stewardship_lifestyle_xp_gain_mult 0.03

### tower
- signal_lanterns: character_travel_safety 3, character_travel_speed_mult 0.02
- starwatch: monthly_learning_lifestyle_xp_gain_mult 0.04
- memorial_lamps: domicile_monthly_piety_add 0.08, legitimacy_loss_mult -0.01

### great_hall
- dining_room: dynasty_house_opinion 3, spouse_opinion 2
- petition_gallery: monthly_diplomacy_lifestyle_xp_gain_mult 0.04, direct_vassal_opinion 1
- lords_gallery: domicile_monthly_prestige_add 0.15, courtier_and_guest_opinion 2

### main_gate
- gate_ledger: enemy_hostile_scheme_success_chance_add -2
- open_lodge: courtier_and_guest_opinion 4, owned_personal_scheme_success_chance_add 2
- restricted_lodge: enemy_hostile_scheme_success_chance_add -3, courtier_and_guest_opinion -3

### white_guard_quarters
- exercise_room: knight_effectiveness_mult 0.04, monthly_martial_lifestyle_xp_gain_mult 0.02
- duty_archive: monthly_intrigue_lifestyle_xp_gain_mult 0.03, enemy_hostile_scheme_success_chance_add -1
- recovery_room: negate_health_penalty_add 0.05

### training_grounds
- sparring_ring: monthly_martial_lifestyle_xp_gain_mult 0.03, knight_effectiveness_mult 0.04
- squires_classroom: monthly_martial_lifestyle_xp_gain_mult 0.03, domicile_monthly_prestige_add 0.08
- archery_walk: monthly_martial_lifestyle_xp_gain_mult 0.02, archers_damage_mult 0.03

### war_council
- map_archive: monthly_learning_lifestyle_xp_gain_mult 0.03, monthly_martial_lifestyle_xp_gain_mult 0.02
- logistics_desk: supply_capacity_mult 0.05, monthly_stewardship_lifestyle_xp_gain_mult 0.02
- peace_table: monthly_diplomacy_lifestyle_xp_gain_mult 0.04, councillor_opinion 2

### private_chambers
- nursery: dynasty_house_opinion 3, spouse_opinion 2
- sickroom: negate_health_penalty_add 0.08
- private_solar: stress_gain_mult -0.04
- bath: stress_loss_mult 0.05

### moonbloom_gardens
- moonbloom_beds: stress_loss_mult 0.05
- secluded_walk: stress_gain_mult -0.04
- public_terrace: courtier_and_guest_opinion 3, domicile_monthly_prestige_add 0.08
- herb_garden: negate_health_penalty_add 0.05

### family_crypt
- cenotaph: domicile_monthly_prestige_add 0.08, domicile_monthly_piety_add 0.03
- black_moon_memorial: monthly_dynasty_prestige 0.05, legitimacy_loss_mult -0.02
- mourning_chapel: domicile_monthly_piety_add 0.12, stress_loss_mult 0.03

### ancestral_vault
- reliquary: domicile_monthly_prestige_add 0.1, artifact_decay_reduction_mult 0.05
- conservation_bench: artifact_decay_reduction_mult 0.1, monthly_learning_lifestyle_xp_gain_mult 0.02
- treasury_ledger: domicile_monthly_gold_add 0.17, monthly_stewardship_lifestyle_xp_gain_mult 0.03

### library
- family_archives: dynasty_house_opinion 2, monthly_learning_lifestyle_xp_gain_mult 0.03
- scriptorium: monthly_learning_lifestyle_xp_gain_mult 0.05
- valyrian_studies: monthly_learning_lifestyle_xp_gain_mult 0.04, domicile_monthly_prestige_add 0.05
- reading_room: courtier_and_guest_opinion 3, monthly_learning_lifestyle_xp_gain_mult 0.02

### guest_chambers
- sanctuary_suite: courtier_and_guest_opinion 3, domicile_monthly_piety_add 0.08
- wards_rooms: dynasty_house_opinion 2, monthly_diplomacy_lifestyle_xp_gain_mult 0.03
- envoys_apartments: monthly_diplomacy_lifestyle_xp_gain_mult 0.04, owned_political_scheme_success_chance_add 2
- guest_hearth: courtier_and_guest_opinion 3, stress_loss_mult 0.03

### servants_quarters
- clean_water: negate_health_penalty_add 0.06, epidemic_resistance 1
- winter_stores: stress_gain_mult -0.02, domicile_monthly_gold_add 0.24
- feast_kitchen: courtier_and_guest_opinion 4, domicile_monthly_prestige_add 0.08
- rest_room: stress_gain_mult -0.02, domicile_monthly_gold_add 0.05

## Calculated architecture totals (before fit-outs)
- 144: {"domicile_monthly_gold_add":-8.65,"domicile_monthly_prestige_add":0.4,"domicile_external_slots_capacity_add":13,"monthly_stewardship_lifestyle_xp_gain_mult":0.05,"character_travel_safety":4,"character_travel_speed_mult":0.03,"courtier_and_guest_opinion":6,"monthly_diplomacy_lifestyle_xp_gain_mult":0.03,"direct_vassal_opinion":1,"legitimacy_gain_mult":0.02,"enemy_hostile_scheme_success_chance_add":-6,"monthly_intrigue_lifestyle_xp_gain_mult":0.02,"monthly_martial_lifestyle_xp_gain_mult":0.08,"knight_effectiveness_mult":0.03,"councillor_opinion":2,"stress_gain_mult":-0.03,"dynasty_house_opinion":2,"spouse_opinion":3,"stress_loss_mult":0.1,"owned_personal_scheme_success_chance_add":4,"domicile_monthly_piety_add":0.05,"artifact_decay_reduction_mult":0.1,"monthly_learning_lifestyle_xp_gain_mult":0.05}
- 166: {"domicile_monthly_gold_add":-7.05,"domicile_monthly_prestige_add":0.7,"domicile_external_slots_capacity_add":13,"monthly_stewardship_lifestyle_xp_gain_mult":0.11,"domicile_build_speed":-0.1,"councillor_opinion":3,"direct_vassal_opinion":3,"character_travel_safety":5,"character_travel_speed_mult":0.03,"courtier_and_guest_opinion":9,"monthly_diplomacy_lifestyle_xp_gain_mult":0.06,"legitimacy_gain_mult":0.02,"monthly_court_grandeur_change_add":0.15,"enemy_hostile_scheme_success_chance_add":-10,"enemy_hostile_scheme_phase_duration_add":3,"monthly_intrigue_lifestyle_xp_gain_mult":0.02,"knight_effectiveness_mult":0.1,"monthly_martial_lifestyle_xp_gain_mult":0.13,"supply_capacity_mult":0.05,"stress_gain_mult":-0.03,"dynasty_house_opinion":4,"spouse_opinion":3,"stress_loss_mult":0.15,"negate_health_penalty_add":0.1,"owned_personal_scheme_success_chance_add":4,"domicile_monthly_piety_add":0.2,"monthly_dynasty_prestige":0.03,"artifact_decay_reduction_mult":0.15,"monthly_learning_lifestyle_xp_gain_mult":0.07,"different_culture_opinion":1}
- max: {"domicile_monthly_gold_add":-5.25,"domicile_monthly_prestige_add":2.05,"domicile_external_slots_capacity_add":13,"monthly_stewardship_lifestyle_xp_gain_mult":0.11,"domicile_build_speed":-0.15,"councillor_opinion":3,"direct_vassal_opinion":5,"monthly_court_grandeur_change_add":0.35,"legitimacy_gain_mult":0.06,"character_travel_safety":8,"character_travel_speed_mult":0.03,"monthly_dynasty_prestige":0.2,"legitimacy_loss_mult":-0.06,"courtier_and_guest_opinion":15,"monthly_diplomacy_lifestyle_xp_gain_mult":0.15,"enemy_hostile_scheme_success_chance_add":-15,"enemy_hostile_scheme_phase_duration_add":6,"defender_holding_advantage":1,"enemy_hostile_scheme_success_chance_max_add":-3,"monthly_intrigue_lifestyle_xp_gain_mult":0.02,"knight_effectiveness_mult":0.22,"monthly_martial_lifestyle_xp_gain_mult":0.16,"prowess":1,"knight_limit":1,"supply_capacity_mult":0.1,"advantage":2,"stress_gain_mult":-0.14,"dynasty_house_opinion":6,"spouse_opinion":5,"stress_loss_mult":0.23,"negate_health_penalty_add":0.1,"owned_personal_scheme_success_chance_add":4,"domicile_monthly_piety_add":0.3,"artifact_decay_reduction_mult":0.3,"monthly_learning_lifestyle_xp_gain_mult":0.15,"learning":1,"different_culture_opinion":1,"owned_political_scheme_success_chance_add":2}
