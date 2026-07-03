# China Mechanism Factor Screen Before Figure Revision

Generated: 2026-05-28

## Verdict

The current v30 mechanism figure can show price-pathway anatomy, but it is not yet
enough to answer why some lower-tail communities remain locked while others recover.
The strongest immediate external-factor screen is the China urban-village / built-
environment layer. District functional mix provides a second mechanism layer, while
submarket concentration is useful as a market-segmentation descriptor but is partly
status-derived.

## Inputs audited

| file                                                         | status   |   rows |   columns |   bytes |
|:-------------------------------------------------------------|:---------|-------:|----------:|--------:|
| community_level_pathway_transition_detail_table.csv          | present  |   1651 |        15 |  183817 |
| urban_village_pop_exposure_panel_2026-04-23.csv              | present  |  27643 |        21 | 6168075 |
| urban_village_roof_density_panel_2026-04-23.csv              | present  |  27643 |        21 | 6135493 |
| city_role_mechanism_profile_2018_2022.csv                    | present  |     12 |        69 |   12684 |
| static_morphology_companion_bridge_city_panel_2026-04-23.csv | present  |     47 |        35 |   24970 |
| urban_village_law_phase_bridge_city_panel_2026-04-23.csv     | present  |     20 |        29 |    9496 |
| urban_village_roof_density_city_summary_2026-04-23.csv       | present  |     20 |        14 |    4002 |
| urban_village_pop_exposure_city_summary_2026-04-23.csv       | present  |     20 |        11 |    3548 |
| sinobf1_phase_selector_candidate_city_summary_2026-04-23.csv | present  |     15 |        21 |    5654 |
| sinobf1_上海_housing_merge_2026-04-22.csv                      | present  |     15 |        47 |    7713 |
| sinobf1_北京_housing_merge_2026-04-22.csv                      | present  |     12 |        47 |    6971 |
| sinobf1_南京_housing_merge_2026-04-22.csv                      | present  |     10 |        47 |    5725 |
| sinobf1_呼和浩特_housing_merge_2026-04-22.csv                    | present  |      4 |        47 |    2577 |
| sinobf1_哈尔滨_housing_merge_2026-04-22.csv                     | present  |      6 |        47 |    3774 |
| sinobf1_唐山_housing_merge_2026-04-22.csv                      | present  |      4 |        47 |    2619 |
| sinobf1_大连_housing_merge_2026-04-22.csv                      | present  |      6 |        47 |    3639 |
| sinobf1_天津_housing_merge_2026-04-22.csv                      | present  |     16 |        47 |    8395 |
| sinobf1_太原_housing_merge_2026-04-22.csv                      | present  |      5 |        47 |    3153 |
| sinobf1_常州_housing_merge_2026-04-22.csv                      | present  |      4 |        47 |    2778 |
| sinobf1_廊坊_housing_merge_2026-04-22.csv                      | present  |      4 |        47 |    2731 |
| sinobf1_无锡_housing_merge_2026-04-22.csv                      | present  |      5 |        47 |    3336 |
| sinobf1_沈阳_housing_merge_2026-04-22.csv                      | present  |      9 |        47 |    5487 |
| sinobf1_石家庄_housing_merge_2026-04-22.csv                     | present  |      9 |        47 |    5441 |
| sinobf1_长春_housing_merge_2026-04-22.csv                      | present  |      5 |        47 |    3339 |

## Community-level urban-village screen

| factor_label                                           | family                  |   complete_n |   persistent_n |   recovered_n |   cities_with_both_classes |   city_adjusted_z_difference |   city_adjusted_auc |   direction_consistency_across_cities |
|:-------------------------------------------------------|:------------------------|-------------:|---------------:|--------------:|---------------------------:|-----------------------------:|--------------------:|--------------------------------------:|
| Positive urban-village population cells within 1,000 m | urban-village embedding |          963 |            487 |           476 |                         14 |                     0.161911 |            0.505914 |                              0.571429 |
| Urban-village roof density within 1,000 m              | urban-village embedding |          963 |            487 |           476 |                         14 |                     0.149995 |            0.48778  |                              0.571429 |
| Distance to nearest urban village                      | urban-village embedding |          963 |            487 |           476 |                         14 |                    -0.14969  |            0.450003 |                              0.785714 |
| Urban-village roof count within 1,000 m                | urban-village embedding |          963 |            487 |           476 |                         14 |                     0.147335 |            0.491786 |                              0.571429 |
| Urban-village population exposure within 1,000 m       | urban-village embedding |          963 |            487 |           476 |                         14 |                     0.136368 |            0.503437 |                              0.571429 |
| Urban-village proximity within 1,000 m                 | urban-village embedding |          963 |            487 |           476 |                         14 |                     0.10405  |            0.485845 |                              0.571429 |

## District-linked SinoBF / functional-mix screen

| factor_label                   | family                  |   complete_n |   persistent_n |   recovered_n |   cities_with_both_classes |   city_adjusted_z_difference |   city_adjusted_auc |   direction_consistency_across_cities |
|:-------------------------------|:------------------------|-------------:|---------------:|--------------:|---------------------------:|-----------------------------:|--------------------:|--------------------------------------:|
| Commercial/service mix         | service access          |         1260 |            654 |           606 |                         10 |                    -0.331027 |            0.407759 |                              0.6      |
| Essential-service share        | service access          |         1260 |            654 |           606 |                         10 |                    -0.271998 |            0.428933 |                              0.6      |
| Residential-to-service ratio   | service access          |         1260 |            654 |           606 |                         10 |                     0.246924 |            0.575755 |                              0.5      |
| Residential monofunction share | district functional mix |         1260 |            654 |           606 |                         10 |                     0.240725 |            0.566313 |                              0.5      |
| Functional entropy             | service access          |         1260 |            654 |           606 |                         10 |                    -0.239982 |            0.43729  |                              0.6      |
| Built footprint share          | built morphology        |          668 |            326 |           342 |                          9 |                     0.162909 |            0.565714 |                              0.666667 |
| Low-rise morphology share      | built morphology        |          332 |            128 |           204 |                          8 |                    -0.144696 |            0.48791  |                              0.5      |
| High-rise morphology share     | built morphology        |          332 |            128 |           204 |                          8 |                     0.122165 |            0.53743  |                              0.25     |

## City-level context screen

| factor_label                                        | family                  |   complete_n |   spearman_r |   pearson_r | externality      |
|:----------------------------------------------------|:------------------------|-------------:|-------------:|------------:|:-----------------|
| SinoBF dense hardening selector                     | built morphology        |           11 |     0.892941 |    0.855108 | derived selector |
| Top-business persistent-bottom share                | submarket concentration |           12 |    -0.797203 |   -0.755517 | status-derived   |
| Persistent-bottom business-circle concentration HHI | submarket concentration |           12 |    -0.727273 |   -0.671    | status-derived   |
| Top-region persistent-bottom share                  | submarket concentration |           12 |    -0.72028  |   -0.719175 | status-derived   |
| Persistent-bottom district concentration HHI        | submarket concentration |           12 |    -0.65035  |   -0.723798 | status-derived   |
| Mean low-rise morphology share                      | built morphology        |           11 |    -0.454545 |   -0.344147 | external         |
| Within-city price inequality                        | market structure        |           12 |     0.426573 |    0.38383  | price-derived    |
| Mean high-rise morphology share                     | built morphology        |           11 |     0.4      |    0.32555  | external         |

## Shortlist for a revised mechanism figure

| candidate_factor                                       | family                  | level                     | main_metric                |   main_value |   support_n |   cities_with_support | evidence_strength    | claim_ceiling                                         |
|:-------------------------------------------------------|:------------------------|:--------------------------|:---------------------------|-------------:|------------:|----------------------:|:---------------------|:------------------------------------------------------|
| Positive urban-village population cells within 1,000 m | urban-village embedding | community                 | city_adjusted_z_difference |    0.161911  |         963 |                    14 | moderate_screen      | association screen; not causal attribution            |
| Urban-village roof density within 1,000 m              | urban-village embedding | community                 | city_adjusted_z_difference |    0.149995  |         963 |                    14 | moderate_screen      | association screen; not causal attribution            |
| Distance to nearest urban village                      | urban-village embedding | community                 | city_adjusted_z_difference |   -0.14969   |         963 |                    14 | moderate_screen      | association screen; not causal attribution            |
| Urban-village roof count within 1,000 m                | urban-village embedding | community                 | city_adjusted_z_difference |    0.147335  |         963 |                    14 | moderate_screen      | association screen; not causal attribution            |
| Urban-village population exposure within 1,000 m       | urban-village embedding | community                 | city_adjusted_z_difference |    0.136368  |         963 |                    14 | moderate_screen      | association screen; not causal attribution            |
| Urban-village proximity within 1,000 m                 | urban-village embedding | community                 | city_adjusted_z_difference |    0.10405   |         963 |                    14 | moderate_screen      | association screen; not causal attribution            |
| Persistent-minus-never UV roof-count gap               | urban-village embedding | city                      | spearman_r                 |   -0.307692  |          12 |                    12 | weak_or_context      | contextual screen only because city N is small        |
| Persistent-minus-never UV population gap               | urban-village embedding | city                      | spearman_r                 |   -0.251748  |          12 |                    12 | weak_or_context      | contextual screen only because city N is small        |
| Persistent-minus-never UV proximity gap                | urban-village embedding | city                      | spearman_r                 |   -0.013986  |          12 |                    12 | weak_or_context      | contextual screen only because city N is small        |
| Commercial/service mix                                 | service access          | district-linked community | city_adjusted_z_difference |   -0.331027  |        1260 |                    10 | moderate_screen      | district-level association; clustered dependence risk |
| Essential-service share                                | service access          | district-linked community | city_adjusted_z_difference |   -0.271998  |        1260 |                    10 | moderate_screen      | district-level association; clustered dependence risk |
| Residential-to-service ratio                           | service access          | district-linked community | city_adjusted_z_difference |    0.246924  |        1260 |                    10 | moderate_screen      | district-level association; clustered dependence risk |
| Functional entropy                                     | service access          | district-linked community | city_adjusted_z_difference |   -0.239982  |        1260 |                    10 | moderate_screen      | district-level association; clustered dependence risk |
| Residential monofunction share                         | district functional mix | district-linked community | city_adjusted_z_difference |    0.240725  |        1260 |                    10 | moderate_screen      | district-level association; clustered dependence risk |
| Industrial adjacency burden proxy                      | district functional mix | district-linked community | city_adjusted_z_difference |    0.0230971 |        1222 |                     9 | weak_or_context      | district-level association; clustered dependence risk |
| SinoBF dense hardening selector                        | built morphology        | city                      | spearman_r                 |    0.892941  |          11 |                    11 | context_only_small_n | contextual screen only because city N is small        |
| Mean low-rise morphology share                         | built morphology        | city                      | spearman_r                 |   -0.454545  |          11 |                    11 | context_only_small_n | contextual screen only because city N is small        |
| Mean high-rise morphology share                        | built morphology        | city                      | spearman_r                 |    0.4       |          11 |                    11 | context_only_small_n | contextual screen only because city N is small        |

## Recommended factor hierarchy

1. Urban-village / informal built-environment embedding should be the primary
   mechanism factor family. It has community-level joins and speaks directly to
   why lower-tail exposure can harden rather than recover.
2. Service access and functional mix should be the secondary factor family. The
   current evidence is district-linked, so it should be used as a mechanism screen,
   not as a property-level determinant.
3. Submarket concentration should be treated as a segmentation descriptor. It is
   useful for explaining spatial lock-in but is partly derived from the persistent
   status and therefore should not be described as an external driver.
4. POI should remain a future extension unless the POI archive is schema-locked
   and joined at community or subdistrict level with clear category definitions.

## Claim ceiling

Allowed: external-factor association screen for lock-in versus recovery among
ever-exposed communities.

Blocked: causal attribution, individual purchase guidance, property-level forecast,
or national mechanism law.
