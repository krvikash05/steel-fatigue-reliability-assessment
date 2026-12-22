# Report scope and revision record

**Project title:** Prediction and Reliability Assessment of Steel Fatigue Strength Using Machine Learning and Physics-Guided Feature Analysis

**Project type:** B.Tech minor project in Production and Industrial Engineering; computational materials-informatics investigation using published experimental data.

## Problem statement and aim

Repeated cyclic loading may initiate and propagate cracks in steels even when the applied stresses are below their static strength. Composition and heat treatment affect the resulting microstructure and mechanical response, so their relationship with fatigue strength is generally complex. Fatigue testing remains necessary for engineering qualification but requires experimental time and resources. The aim of this project is to estimate the recorded rotating-bending fatigue strength at 10⁷ loading cycles (MPa) using the available composition and processing variables, investigate the value of empirical metallurgical descriptors, and assess the limitations of the resulting predictions.

## Research objectives

1. Audit the selected NIMS-derived 437-observation dataset and preserve its original numerical records, including non-applicable treatment encodings.
2. Compare six regression algorithms with composition-group-separated evaluation and training-only fitted preprocessing.
3. Determine whether four physics-guided descriptors (CET, Hollomon–Jaffe parameter, estimated martensite-start temperature, and total recorded alloying content) improve predictive performance when added to the original inputs.
4. Select and freeze a regression configuration considering overall error, composition-group-balanced error, regime-specific performance, fold stability and input complexity.
5. Evaluate the frozen model on the revised internal holdout, reporting treatment-specific limitations, model applicability and aggregate uncertainty.
6. Investigate model behaviour using feature attribution and sensitivity analysis and provide a research prediction interface that communicates its limitations.

## Literature context and contribution

| Study | Relevance to this project |
| --- | --- |
| Agrawal et al. (2014), [DOI: 10.1186/2193-9772-3-8](https://doi.org/10.1186/2193-9772-3-8) | Early data-driven fatigue-strength modelling from steel composition and processing information; supports the dataset provenance and comparison of predictor variables. |
| Agrawal and Choudhary (2018), [DOI: 10.1016/j.ijfatigue.2018.04.017](https://doi.org/10.1016/j.ijfatigue.2018.04.017) | Investigated ensemble prediction models and provided an online fatigue-strength predictor. Accordingly, an app alone is not a novel research contribution. |
| He, Ouyang and Qian (2021), [DOI: 10.1063/5.0045561](https://doi.org/10.1063/5.0045561) | Investigated interpretable fatigue-strength descriptors; the associated dataset repository supplies the selected numerical data. The unit conventions reported in related sources require care. |
| Kookalani et al. (2026), [DOI: 10.1016/j.ijfatigue.2026.110101](https://doi.org/10.1016/j.ijfatigue.2026.110101) | The publisher's abstract/highlights describe nested ML validation on NIMS data, multiple feature-explanation methods, and uncertainty-aware design. Related reliability-aware and interpretable approaches therefore already exist. A full-text comparison of validation protocols remains future literature-review work. |

The contribution of this minor project is a documented comparative investigation: retention of the complete selected observation set, exact-composition grouping, systematic testing of four empirical descriptors across all 16 subsets and six algorithms, multi-criterion model selection, transparent regime-specific and applicability diagnostics, and a forward-prediction interface. It is not claimed to be the first such study or to introduce a novel ML algorithm. Metrics from different publications should not be treated as directly comparable without reconciling feature sets, data splits, preprocessing, model-selection protocols and evaluation scopes.

## Evidence to use in the first report draft

| Finding | Recorded evidence |
| --- | --- |
| Input and target | Nine chemical-composition and twelve processing variables; one target: rotating-bending fatigue strength at 10⁷ loading cycles, MPa. All 437 rows of the selected dataset are retained; some features in earlier larger NIMS compilations are absent. |
| Partition | 350 development rows/124 exact-composition groups; 87 revised internal holdout rows/31 groups. No exact-composition overlap is reported. Twelve holdout rows in three groups were previously examined in training EDA. |
| Final model | FC014, RBF-SVR, 21 recorded features and zero derived descriptors. C=10.0, gamma=0.01, epsilon=0.025 in standardized target units. |
| Descriptor comparison | 21-input SVR development OOF MAE = 23.7897 MPa; SVR with HJP = 23.7678 MPa. Difference = 0.0219 MPa; no practically meaningful improvement established on this evidence. |
| Complete revised holdout | MAE 25.75 MPa, RMSE 41.27 MPa, R² 0.9505; maximum absolute error 231.78 MPa. |
| Retained original subset | 75 rows, MAE 16.24 MPa, RMSE 20.23 MPa, R² 0.9480. |
| Previously EDA-exposed C + D + T subset | 12 rows / 3 groups, MAE 85.16 MPa, RMSE 98.93 MPa, R² 0.0342. |
| Reliability | 65 within-reference rows: MAE 17.46 MPa; 5 distance-only flagged rows: 20.16 MPa; 17 range-only flagged rows: 59.07 MPa. Empirical diagnostics do not establish engineering safety or individual prediction confidence. |

Sources in the full repository: [research guide](RESEARCH.md), [data dictionary](documentation/data_dictionary.md), [split methodology](documentation/split_methodology.md), [official metrics](results/final_model_selection/holdout_primary_performance.csv), [regime results](results/final_model_selection/holdout_regime_performance.csv), [domain results](results/final_model_selection/holdout_domain_performance.csv), and [saved row predictions](results/final_model_selection/holdout_holdout_predictions.csv).

## Scientific claim boundaries

- **Fatigue strength, not fatigue life.** The model predicts a stress property at a fixed cycle count, not a full S–N curve, a service-life estimate, or a general-purpose fatigue limit.
- **Working units, not independently resolved units.** Composition is interpreted as wt.%, treatment duration as minutes, and cooling rate as °C/min; temperatures are in °C. Published descriptions conflict. No unsupported conversion or replacement of zero durations was made. Original test records are needed to settle unresolved unit discrepancies.
- **Exact composition, not verified grade or heat.** Grouping controls reuse of precisely equal nine-element compositions but does not establish separation of near-identical alloys, metallurgical grades or batches.
- **Internal holdout, not external validation.** Separate the full revised holdout and the retained 75-row subset. The worse C + D + T error and EDA exposure coincide; the difference cannot be causally attributed to either one alone.
- **Physics-guided feature investigation, not a physics-constrained predictor.** Descriptors are empirical transformations of the recorded inputs. CET applicability is limited; HJP depends on the assumed duration unit and empirical constant; estimated martensite-start temperature is not measured transformation. The final model uses only the original 21 inputs.
- **Statistical assessment, not certification.** R² is not an accuracy percentage. A bootstrap confidence interval for aggregate MAE is not a calibrated prediction interval for a new steel. Domain flags and feature contributions are not physical feasibility checks or causal proof.
- **Forward prediction, not inverse design.** Hyperparameter optimization selects model settings; material composition/process optimization requires a separate objective, physical constraints and validation. It remains future scope.

## Research preservation and further work

The upstream repository and original research history are credited in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Preserve the previously frozen model, dataset, split assignments, notebook outputs, configurations, original inference module and original app. Do not silently rewrite historical stage-specific documents (some describe research that was pending at the time). Use [RESEARCH.md](RESEARCH.md) and this document for current status instead. Keep original screenshots and research brief as archival evidence, not newly produced application screenshots.

Remaining work: resolve original units using primary experimental records; investigate minority-regime error without discarding valid samples; compare stricter group definitions and external test data; develop calibrated individual uncertainty only with a justified protocol; complete the full literature review and metallurgical discussion; and evaluate future inverse-design constraints. Do not claim these are completed.

## Revision 1 — project presentation and report preparation

- Based on upstream documentation commit `99337525d6561f834e56bf276d95aad9a1ea2040`; original research snapshot `c5d0f105871224cf63d5ad99cf0b0922084e7aab`.
- Revised README, research and deployment guides and attribution notices; added this report scope and a presentation-only Streamlit entrypoint (`app_revised.py`). The old `app.py` remains byte-for-byte unchanged, preserving its recorded SHA-256.
- No new experimental data, training, split modifications, model fitting, descriptor computations, threshold adaptation, metric recomputation, or inference-code changes were performed in this revision.
- This source-only revision was checked for Python syntax and the unchanged present original inference/source artifacts. The complete model and runtime data were not included in the editing archive, so the original deployment smoke test and revised UI runtime tests remain pending on the full local clone. Original test counts must not be represented as newly rerun checks.
- Before publication: verify contributor authorization and third-party redistribution/hosting terms, run the original smoke test and exercise the revised app on the frozen environment, then record the revised Git commit and actual deployment verification. See [DEPLOYMENT.md](DEPLOYMENT.md).
