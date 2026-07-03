# Data sources used in the mechanism analysis

Generated: 2026-05-28

This note documents the derived data tables used in the mechanism-factor screen
and v31 mechanism figure. The export is for review of the mechanism analysis. It
does not include raw transaction archives, raw address-level files, raw POI
archives, raw urban-village shapefiles, credentials or large caches.

## Analysis question

Why do some communities that enter the lower-tail price state remain persistently
low-priced while others recover?

The mechanism analysis compares persistent versus recovered/nonpersistent
communities among ever-exposed Chinese communities. It then tests whether
external built-environment context distinguishes those groups.

## Main derived inputs

| Derived input | Analysis role | Key fields used | Used in outputs | Claim boundary |
|---|---|---|---|---|
| `community_level_pathway_transition_detail_table.csv` | Defines the outcome and pathway-stage strata | `城市`, `community_id`, `first_exposure_year`, `bottom_years_total`, `longest_bottom_streak`, `persistent_bottom_3plus`, `immediate_repeat_after_first`, `any_repeat_after_first`, `reentry_after_gap` | all mechanism screens; Figure 4 panels B-D | Defines price-pathway status; not an external mechanism factor |
| `urban_village_pop_exposure_panel_2026-04-23.csv` | Community-level urban-village exposure | `community_id`, `uv_distance_m`, `uv_within_1000m`, `uv_pop_sum_1000m`, `uv_pop_positive_cells_1000m` | `community_uv_factor_screen.csv`, `community_mechanism_composite_panel.csv` | Supports urban-village embedding association; not causal attribution |
| `urban_village_roof_density_panel_2026-04-23.csv` | Community-level urban-village roof-density exposure | `community_id`, `roof_count_1000m`, `roof_density_1000m_per_km2` | `community_uv_factor_screen.csv`, `community_mechanism_composite_panel.csv` | Spatial built-environment screen only |
| `sinobf1_*_housing_merge_2026-04-22.csv` | District-linked functional mix and built-form context | `城市_house`, `district_norm`, `residential_share`, `essential_service_share`, `commercial_service_mix`, `functional_entropy`, `residential_to_service_ratio`, `built_share_mean_2018_2022`, `lowrise_share_mean_2018_2022`, `highrise_share_mean_2018_2022` | `district_sinobf_factor_screen.csv`, `community_mechanism_composite_panel.csv` | District-linked association; clustered dependence risk; not property-level determinant |
| `city_role_mechanism_profile_2018_2022.csv` | City-level background and segmentation descriptors | persistent share, ever-bottom share, HHI concentration, price inequality, market role fields | `city_factor_screen.csv` | Contextual screen only because city N is small |
| `row_level_nonoverlap_score_table_for_cumulative_gain_concentration_curve.csv` | Non-overlap monitoring response source | `pathway_score`, `X_train`, `past_persistence`, `markov_score`, `future_repeat_share`, `future_n_units` | Figure 4 panel A | Monitoring / targeting implication; not property-level prediction |

## Derived analysis tables in this export

| File | Contents | How to read it |
|---|---|---|
| `data/schema_input_inventory.csv` | Input inventory with row and column counts | Start here for provenance and scale |
| `data/community_uv_factor_screen.csv` | Single-factor contrasts for urban-village variables | Positive persistent-minus-recovered values mean higher exposure among persistent communities |
| `data/district_sinobf_factor_screen.csv` | Single-factor contrasts for district functional mix and built form | `service_thinness` components are strongest here |
| `data/city_factor_screen.csv` | Cross-city contextual associations | Small-N context only; do not use as main causal evidence |
| `data/mechanism_factor_shortlist.csv` | Ranked candidate factors | Summarizes which factors are suitable for figures |
| `data/community_mechanism_composite_panel.csv` | Community-level derived panel with composite scores | Main table for reviewer inspection |
| `data/composite_mechanism_factor_audit.csv` | Composite score audit | Shows urban-village embedding, service thinness, built-form stress and combined stress |
| `data/conditional_mechanism_score_audit.csv` | Conditional contrasts by pathway stage | Most important table for mechanism sufficiency |
| `data/residual_added_signal_audit.csv` | Residual association after city and pathway-stage controls | Defines the claim boundary: residual signal is small |
| `data/combined_external_stress_tertile_gradient.csv` | Persistent-rate gradient by combined stress tertile | Useful for Figure 4 panel C or alternate ladder panel |

## Figure-source crosswalk

| Figure panel | Source file | Variables used | Message |
|---|---|---|---|
| Figure 4A | `figure_source_data/panel_A_cumulative_gain_source.csv` | `cum_unit_share`, `cum_repeat_capture`, `score_label` | Pathway score concentrates future repeat lower-tail risk in a non-overlap design |
| Figure 4B | `figure_source_data/panel_BC_conditional_mechanism_score_audit.csv` | `score`, `difference_persistent_minus_recovered`, `bootstrap_ci_low`, `bootstrap_ci_high`, `complete_n` | External factors differ between persistent and recovered communities |
| Figure 4C | `figure_source_data/panel_BC_conditional_mechanism_score_audit.csv` | `subset`, `score`, `difference_persistent_minus_recovered`, `city_stratified_permutation_p` | Service thinness is stable across pathway-stage strata; combined stress is strongest overall and in reentry cases |
| Figure 4D | `figure_source_data/panel_D_residual_added_signal_audit.csv` | `score`, `residual_corr_after_city_and_path_controls`, `partial_r2_proxy` | Residual signal after pathway-stage controls is small, so the mechanism claim must remain bounded |

## Main factor definitions

### Service thinness / residential monofunction

Constructed from district-linked SinoBF fields:

- high `residential_share`
- low `commercial_service_mix`
- low `essential_service_share`
- low `functional_entropy`
- high `residential_to_service_ratio`

Interpretation: communities are more likely to remain locked in the lower tail
when they sit in residentially monofunctional districts with thinner service and
commercial mix.

### Urban-village embedding

Constructed from community-level urban-village fields:

- `uv_within_1000m`
- inverse `uv_distance_m`
- `roof_density_1000m_per_km2`
- `uv_pop_sum_1000m`
- `uv_pop_positive_cells_1000m`

Interpretation: persistent communities are more often embedded near urban-village
or informal built-environment structures. The effect is moderate but spatially
interpretable.

### Combined external stress

Mean of `service_thinness_score` and `urban_village_embedding_score` where both
are available.

Interpretation: a compact display object for contexts where low-price exposure
coincides with external built-environment stress. It should not be interpreted as
an independent causal driver after the pathway itself is known.

### Built-form stress

Constructed from available district-linked built-form fields:

- `built_share_mean_2018_2022`
- `lowrise_share_mean_2018_2022`
- inverse `highrise_share_mean_2018_2022`
- inverse `height_mean_built_mean_2018_2022`

Interpretation: lower-support sensitivity factor. It is not recommended as a
main mechanism factor.

## Main empirical readout

- `service_thinness_score` is the strongest separator: overall
  persistent-minus-recovered difference is `0.266`; city-stratified permutation
  `p=0.001`.
- `urban_village_embedding_score` is the strongest community-level spatial
  screen: overall difference is `0.141`; city-stratified permutation `p=0.015`.
- `combined_external_stress_score` is useful for display: overall difference is
  `0.177`; city-stratified permutation `p=0.004`; in reentry cases difference is
  `0.294`; city-stratified permutation `p=0.042`.
- After city and pathway-stage controls, residual signals are small; for example
  service thinness residual correlation is `0.055` and partial R² is about
  `0.003`.

## Allowed claim

Persistent lower-tail communities are more often embedded in service-thin,
residentially monofunctional and urban-village-adjacent built environments. These
factors define a lock-in context that helps distinguish persistent from recovered
communities.

## Blocked stronger claims

The current mechanism analysis does not support:

- causal claims about housing supply, policy or planning interventions;
- property-level appreciation forecasts;
- individual purchase guidance;
- investment advice;
- national universal mechanism-law claims;
- claims that external factors independently determine persistence after the
  pathway stage is fully known.
