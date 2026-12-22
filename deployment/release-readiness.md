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

The Linux AMD64 container was built and verified on 2026-12-22 using Docker Desktop on the ARM Mac. Exact Python 3.12.10 and every existing package pin installed successfully. Both the build-time smoke test and the runtime smoke test as UID 10001 passed. The container remained healthy with `PORT=10000` and a 512 MiB memory limit with no swap.

Container AppTest reproduced all three reference predictions, checked the explanation reconstructions and download controls, rejected invalid and empty inputs, and retained warnings and explanation withholding for an out-of-range input. Its cgroup memory peak was 278,343,680 bytes (about 265 MiB). A live Chrome session confirmed the 519.75 MPa reference prediction, within-reference status, local explanation, frozen performance tab and input guide. The live server's recorded cgroup peak was 290,918,400 bytes (about 277 MiB). These are single-session checks under AMD64 emulation, not concurrency or Render CPU performance guarantees.

Image identity and detailed checks are recorded in [container-verification.json](container-verification.json). The reproducible revised-interface check is [verify_revised_ui.py](verify_revised_ui.py), run inside the Linux container with Python 3.12.10 after the original smoke test. The revised app is now deployed on Render Free in Singapore at https://steel-fatigue-reliability.onrender.com. Hosted verification is recorded below. Streamlit Community Cloud must supply the exact Python patch required by the predictor; selecting only Python 3.12 does not establish that condition.

To rerun the UI check against the verified image from the repository root, bind-mount the checker (it was added after the recorded image was built):

```bash
docker run --rm --platform linux/amd64 --memory=512m --memory-swap=512m --network none \
  --mount "type=bind,src=$(pwd)/deployment/verify_revised_ui.py,dst=/app/deployment/verify_revised_ui.py,readonly" \
  steel-fatigue-revised:verified python -B deployment/verify_revised_ui.py
```

## Hosting recommendation (checked 2026-12-22)

Use a **Render Docker Web Service** connected to the private GitHub repository, release branch `project-revision`, root `Dockerfile`, existing Docker command, and HTTP health path `/_stcore/health`. Docker preserves the exact Python patch. Render supports [Docker builds](https://render.com/docs/docker), [connected private repositories](https://render.com/docs/git-provider), and [WebSockets](https://render.com/docs/websocket). Connect GitHub with access to this repository and leave the root directory at the repository root. Use manual deployment initially; no disk, database or model retraining is needed.

- **Free demo:** 512 MB RAM and 0.1 CPU; idle services sleep after 15 minutes and normally take about a minute to wake. Workspaces share 750 free instance hours monthly. The local memory checks support trying this tier, but CPU throttling, concurrency and provider startup still require hosted verification. See [compute plans](https://render.com/docs/compute-plans) and [free limits](https://render.com/docs/free).
- **Low-cost presentation/demo without idle sleep:** the `0.5c-512mb` plan (formerly Starter) is currently US$7/month for 0.5 CPU and 512 MB, with no Hobby workspace subscription. Bandwidth/build usage beyond included allowances can add charges. See [pricing](https://render.com/pricing) and [hosting guidance](https://render.com/hosting/web-apps).

The repository remains private on either tier; a web service URL is public unless separate app access controls are added. The deployed smoke test validates all required runtime files without needing the two unrelated LFS research CSVs, which are excluded from the Docker build context and remain preserved in GitHub LFS.

Hugging Face Docker Spaces also allow a pinned Python base image, but current [Spaces documentation](https://huggingface.co/docs/hub/spaces-overview) requires a paid account plan to create Docker compute Spaces, even when CPU Basic has no hourly charge. It is not the preferred free route for this project. Community Cloud's Python selection does not document an exact patch guarantee; prefer the tested Docker configuration.

Streamlit emits deprecation notices for `use_container_width`; these do not prevent the revised interface from passing the local checks with its pinned Streamlit version. The original frozen runtime and scientific artifacts remain unchanged.

## Hosted Render verification (2026-12-22)

The deployment is live at **https://steel-fatigue-reliability.onrender.com**. It was built from commit `d6b7430d04b4c0d57622f29be3ac6625fb920b13` on `project-revision` using the existing Dockerfile. The frozen smoke test passed during the Render build and HTTPS `/_stcore/health` returned `ok`.

Live Chrome checks reproduced 519.75 MPa (TH + T), 1022.07 MPa (C + D + T) and 244.80 MPa (None of four). The minority-regime warnings, local explanations and frozen performance display were present. No research artifacts were modified. The detailed service/deploy identifiers are in [render-verification.json](render-verification.json).

[Render service dashboard](https://dashboard.render.com/web/srv-dckvovifngtc739itof0). Plan: Free; region: Singapore; health path: `/_stcore/health`; automatic redeployment: off. Later commits require a manual deployment to update the live app. This documentation record is committed after the deployed source revision, without redeploying the app.
