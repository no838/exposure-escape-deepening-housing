# Composite Mechanism-Factor Audit

Generated: 2026-05-28

## Direct verdict

The strongest actionable mechanism factor is not a single isolated variable.
The clearest explanation is a two-part lock-in screen: lower-tail communities are
more likely to remain persistent when urban-village / informal built-environment
embedding coincides with district-level service thinness or residential
monofunction. Built-form morphology is useful but currently lower-support in the
community-level join.

## Composite score audit

| label                                       | role                                      |   complete_n |   persistent_n |   recovered_n |   cities_with_both_classes |   difference_persistent_minus_recovered |   bootstrap_ci_low |   bootstrap_ci_high |   rank_auc |   mannwhitney_p |   city_stratified_permutation_p |   direction_consistency_across_cities |
|:--------------------------------------------|:------------------------------------------|-------------:|---------------:|--------------:|---------------------------:|----------------------------------------:|-------------------:|--------------------:|-----------:|----------------:|--------------------------------:|--------------------------------------:|
| Service thinness / residential monofunction | district-linked external structure        |         1260 |            654 |           606 |                         10 |                                0.266131 |          0.161861  |           0.366992  |   0.574281 |     4.96794e-06 |                           0.001 |                              0.6      |
| Combined UV + service stress                | combined association screen               |          748 |            413 |           335 |                         10 |                                0.177414 |          0.0788527 |           0.277118  |   0.57136  |     0.000780731 |                           0.002 |                              0.8      |
| Urban-village embedding                     | community-level external structure        |          957 |            487 |           470 |                         14 |                                0.140758 |          0.0275185 |           0.256738  |   0.51658  |     0.374721    |                           0.011 |                              0.571429 |
| Built-form stress                           | district-linked morphology; lower support |          185 |             97 |            88 |                          3 |                               -0.101998 |         -0.305122  |           0.0978578 |   0.462863 |     0.368289    |                           0.313 |                              0.333333 |

## Interpretation

1. `service_thinness_score` is the strongest single composite screen. Persistent
   communities sit in districts with less commercial/service mix, lower essential
   service share, lower functional entropy and higher residential-to-service
   imbalance.
2. `urban_village_embedding_score` is the best community-level external screen.
   The effect is moderate rather than dominant, but it uses community-level
   distance/roof/population exposure and therefore carries better spatial meaning.
3. `combined_external_stress_score` is the most publication-useful mechanism
   object: it asks whether persistence is most visible where pathway exposure and
   external built-environment stress coincide.
4. `built_form_stress_score` has limited complete cases and should be placed in
   Supplementary or used as a secondary sensitivity, not as the main panel.

## Figure decision

Ready for a revised Figure 4 mechanism panel as an association screen. The main
panel should use `combined_external_stress_score` or a two-axis surface using
`urban_village_embedding_score` and `service_thinness_score`. Do not claim causal
mechanism or national law.
