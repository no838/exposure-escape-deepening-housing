# Mechanism Factor Sufficiency Test

Generated: 2026-05-28

## Direct verdict

The factor screen is sufficient to revise the mechanism figure as a bounded
association-screen figure, but not sufficient for a causal or independent-driver
claim. The strongest single separator is **service thinness / residential
monofunction**. **Urban-village embedding** is the strongest community-level
spatial mechanism. **Combined external stress** is useful as a compact display
object overall and in reentry cases, but it weakens after strict pathway-stage
controls and should be presented as mechanism context rather than as a standalone
predictor.

## Conditional score audit

| subset                 | score                          |   complete_n |   persistent_n |   recovered_n |   difference_persistent_minus_recovered |   bootstrap_ci_low |   bootstrap_ci_high |   rank_auc |   city_stratified_permutation_p |   direction_consistency_across_cities |
|:-----------------------|:-------------------------------|-------------:|---------------:|--------------:|----------------------------------------:|-------------------:|--------------------:|-----------:|--------------------------------:|--------------------------------------:|
| all_ever_exposed       | service_thinness_score         |         1260 |            654 |           606 |                               0.266131  |         0.156916   |           0.368688  |   0.574281 |                           0.001 |                              0.6      |
| all_ever_exposed       | combined_external_stress_score |          748 |            413 |           335 |                               0.177414  |         0.0684234  |           0.277573  |   0.57136  |                           0.004 |                              0.8      |
| all_ever_exposed       | urban_village_embedding_score  |          957 |            487 |           470 |                               0.140758  |         0.0231253  |           0.258349  |   0.51658  |                           0.015 |                              0.571429 |
| first_exposure_2018    | service_thinness_score         |          928 |            603 |           325 |                               0.204304  |         0.0872969  |           0.322507  |   0.575579 |                           0.003 |                              0.6      |
| first_exposure_2018    | urban_village_embedding_score  |          716 |            444 |           272 |                               0.128386  |        -0.0108229  |           0.260267  |   0.506397 |                           0.085 |                              0.692308 |
| first_exposure_2018    | combined_external_stress_score |          559 |            379 |           180 |                               0.0717067 |        -0.0463167  |           0.188296  |   0.531325 |                           0.252 |                              0.8      |
| first_exposure_2019    | service_thinness_score         |           99 |             39 |            60 |                              -0.127547  |        -0.526196   |           0.264386  |   0.44594  |                           0.558 |                              0.25     |
| first_exposure_2019    | combined_external_stress_score |           67 |             27 |            40 |                               0.10895   |        -0.266767   |           0.502542  |   0.534259 |                           0.514 |                              0.5      |
| first_exposure_2019    | urban_village_embedding_score  |           80 |             33 |            47 |                               0.104179  |        -0.301155   |           0.540729  |   0.531915 |                           0.588 |                              0.666667 |
| first_exposure_2020    | service_thinness_score         |           89 |             12 |            77 |                              -0.602092  |        -1.1179     |          -0.0332408 |   0.332251 |                           0.117 |                              0.4      |
| first_exposure_2020    | combined_external_stress_score |           54 |              7 |            47 |                              -0.438609  |        -0.689556   |          -0.184322  |   0.218845 |                           0.089 |                              0.333333 |
| first_exposure_2020    | urban_village_embedding_score  |           63 |             10 |            53 |                              -0.287391  |        -0.712668   |           0.277218  |   0.471698 |                           0.393 |                              0.25     |
| immediate_repeat_only  | service_thinness_score         |          712 |            613 |            99 |                               0.283797  |         0.0996701  |           0.470726  |   0.594048 |                           0.008 |                              0.777778 |
| immediate_repeat_only  | combined_external_stress_score |          438 |            387 |            51 |                               0.0839741 |        -0.0990242  |           0.276356  |   0.533592 |                           0.352 |                              0.428571 |
| immediate_repeat_only  | urban_village_embedding_score  |          533 |            461 |            72 |                               0.0130913 |        -0.230829   |           0.243141  |   0.486548 |                           0.912 |                              0.545455 |
| reentry_after_gap_only | urban_village_embedding_score  |          131 |             78 |            53 |                               0.311821  |        -0.0123409  |           0.623287  |   0.604257 |                           0.072 |                              0.7      |
| reentry_after_gap_only | combined_external_stress_score |          102 |             62 |            40 |                               0.294413  |         0.00117479 |           0.600533  |   0.628629 |                           0.042 |                              0.666667 |
| reentry_after_gap_only | service_thinness_score         |          177 |            106 |            71 |                               0.281944  |         0.00839259 |           0.553603  |   0.563181 |                           0.053 |                              0.7      |
| repeat_exposed_only    | service_thinness_score         |          824 |            654 |           170 |                               0.231816  |         0.0614552  |           0.391736  |   0.565066 |                           0.003 |                              0.7      |
| repeat_exposed_only    | combined_external_stress_score |          504 |            413 |            91 |                               0.11026   |        -0.0499119  |           0.265987  |   0.545952 |                           0.172 |                              0.4      |
| repeat_exposed_only    | urban_village_embedding_score  |          612 |            487 |           125 |                               0.0929194 |        -0.0996031  |           0.287776  |   0.507704 |                           0.391 |                              0.428571 |

## Residual association after city and pathway-stage controls

| score                          | status   |   complete_n | controls                                                                                                                 |   residual_corr_after_city_and_path_controls |   residual_auc_proxy |   partial_r2_proxy | claim_boundary                                                               |
|:-------------------------------|:---------|-------------:|:-------------------------------------------------------------------------------------------------------------------------|---------------------------------------------:|---------------------:|-------------------:|:-----------------------------------------------------------------------------|
| urban_village_embedding_score  | screened |          957 | 城市,first_exposure_year,available_years_after_first,immediate_repeat_after_first,any_repeat_after_first,reentry_after_gap |                                  -0.00923859 |             0.438333 |        8.53516e-05 | residual association after pathway-stage controls, not causal identification |
| service_thinness_score         | screened |         1260 | 城市,first_exposure_year,available_years_after_first,immediate_repeat_after_first,any_repeat_after_first,reentry_after_gap |                                   0.0551939  |             0.51669  |        0.00304636  | residual association after pathway-stage controls, not causal identification |
| combined_external_stress_score | screened |          748 | 城市,first_exposure_year,available_years_after_first,immediate_repeat_after_first,any_repeat_after_first,reentry_after_gap |                                   0.0118586  |             0.507911 |        0.000140626 | residual association after pathway-stage controls, not causal identification |
| built_form_stress_score        | screened |          185 | 城市,first_exposure_year,available_years_after_first,immediate_repeat_after_first,any_repeat_after_first,reentry_after_gap |                                  -0.105302   |             0.521673 |        0.0110886   | residual association after pathway-stage controls, not causal identification |

## Combined external stress gradient

| subset                | stress_tertile   |   n |   persistent_n |   persistent_rate |   mean_score |   cities |
|:----------------------|:-----------------|----:|---------------:|------------------:|-------------:|---------:|
| all_ever_exposed      | high             | 251 |            158 |          0.629482 |   0.836032   |       10 |
| all_ever_exposed      | low              | 248 |            120 |          0.483871 |  -0.719597   |       10 |
| all_ever_exposed      | middle           | 249 |            135 |          0.542169 |  -0.00386662 |       10 |
| repeat_exposed_only   | high             | 186 |            158 |          0.849462 |   0.837758   |       10 |
| repeat_exposed_only   | low              | 149 |            120 |          0.805369 |  -0.691638   |        9 |
| repeat_exposed_only   | middle           | 169 |            135 |          0.798817 |  -0.0133637  |       10 |
| immediate_repeat_only | high             | 167 |            149 |          0.892216 |   0.838714   |        9 |
| immediate_repeat_only | low              | 128 |            115 |          0.898438 |  -0.679378   |        8 |
| immediate_repeat_only | middle           | 143 |            123 |          0.86014  |  -0.0241212  |        9 |

Persistent-rate pivot:

| subset                |     high |      low |   middle |
|:----------------------|---------:|---------:|---------:|
| all_ever_exposed      | 0.629482 | 0.483871 | 0.542169 |
| immediate_repeat_only | 0.892216 | 0.898438 | 0.86014  |
| repeat_exposed_only   | 0.849462 | 0.805369 | 0.798817 |

## Mechanism interpretation

1. **Service thinness** is the strongest single separator: persistent communities
   are more often embedded in districts with weaker commercial/service mix,
   lower essential-service share and stronger residential monofunction. This
   pattern survives repeat-exposed and immediate-repeat strata.
2. **Urban-village embedding** supplies the strongest community-level spatial
   mechanism: persistent communities are closer to, or more exposed to, urban-
   village roof/population density. The effect is moderate and strongest as an
   overall/reentry-context screen.
3. **Combined stress** is the most suitable figure object because it captures the
   conjunction of local informal/built-environment embedding and broader
   service-access thinness. It should be used to show where lock-in contexts
   concentrate, not to claim that the combined score independently predicts
   persistence after the pathway itself is known.
4. **Built-form stress** is not strong enough for the main mechanism figure. It
   has lower complete-case support and weaker conditional evidence; use it only
   as Supplementary sensitivity.

## Figure 4 recommendation

Panel A: keep the non-overlap monitoring response curve.

Panel B: show a forest plot of persistent-minus-recovered differences for
urban-village embedding, service thinness, combined external stress and built-form
stress.

Panel C: show a stress-gradient surface or tertile ladder: low/middle/high
combined external stress crossed with repeat-stage strata.

Panel D: show residual added-signal after city and pathway-stage controls.

Caption boundary: these panels identify external-factor association patterns for
lock-in versus recovery; they do not identify causal supply, policy or investment
effects.
