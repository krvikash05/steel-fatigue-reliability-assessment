# Revised application release readiness

Verified on 2026-12-22 in the local macOS environment using `.venv_app`, Python 3.12.10 and the existing pinned requirements. Revised interface baseline: `b898d01c06a7133e236728c3f5c8252217af2d79`.

## Repository and preservation

- Private destination: https://github.com/krvikash05/steel-fatigue-reliability-assessment
- Release/default branch: `project-revision`; `main` retains the upstream snapshot.
- Existing commits are preserved without rebasing, squashing or LFS migration.
- Git and LFS integrity checks passed. Both original LFS CSVs were uploaded (239 MB total).
- `data/`, `models/`, `results/`, `notebooks/`, `checkpoints/`, `src/` and original `app.py` have no tracked changes relative to original commit `c5d0f10`.
- Local `origin` is the private repository and the default push destination. The local `upstream` push URL is disabled; upstream remains available for fetching.

## Local verification

- `pip check`: no broken requirements.
- Original `deployment/smoke_test.py`: PASS, including frozen artifact fingerprints, three reference predictions, three explanation checks, input rejection and applicability warnings. Zero additional model fits or official holdout predictions.
- Streamlit AppTest of `app_revised.py`: startup without application exceptions; reference predictions 519.75, 1022.07 and 244.80 MPa. Both minority regimes retain warning status. Explanation execution completes without errors, and prediction downloads are rendered.
- Invalid numeric input is rejected without an application exception or numerical prediction.
- Empty inputs are rejected; an out-of-range carbon input produces a prediction with both distance and range flags.
- A temporary copy containing exactly the Dockerfile's selected project files also passes the original smoke test.

## Deployment handoff

Entrypoint: `app_revised.py`. Requirements: root `requirements.txt`. Container: root `Dockerfile`, Python 3.12.10, non-root user, build-time frozen smoke test, `PORT` support and `/_stcore/health` health check. See [the deployment guide](../DEPLOYMENT.md#8-optional-container-deployment).

Docker build and container runtime are unverified because the local Docker daemon is unavailable. No hosted service or public application URL has been created. Container image/package availability and provider-specific access, resource and port settings must be verified on the selected host. Streamlit Community Cloud must supply the exact Python patch required by the predictor; selecting only Python 3.12 does not establish that condition.

Streamlit emits deprecation notices for `use_container_width`; these do not prevent the revised interface from passing the local checks with its pinned Streamlit version. The original frozen runtime and scientific artifacts remain unchanged.
