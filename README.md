# COPIL Guild

Six OpenClaw agents run a small project office: the weekly steering-committee (COPIL) pack, the reconciliation of two timesheets (ticketing tool vs HR/billing tool, including time booked outside people's roles), and a release-readiness check with e-mails to the owners of missing deliverables. Each agent runs in **its own NVIDIA OpenShell sandbox with its own policy**. All fictional data is present in every sandbox; each role's Landlock policy decides what it may read, so no sandbox combines untrusted text, confidential data and an outbound channel.

The repository also contains an **assume-breach** mode: a role is replaced by a hostile script, in the same sandbox under the same policy, which tries every way out.

Entry for the OpenClaw Challenge: Round 2 (Workshop Wonders; North Pole Security: NVIDIA OpenShell Award). [Article](https://dev.to/theo_m/i-replaced-one-of-my-ai-agents-with-a-hostile-one-nothing-got-out-6ip) · [Video](https://youtu.be/jTIAXBpTKtQ) · [Try to outsmart the gate](https://g8nphvmmtj-ai.github.io/copil-guild/). All data is fictional.

## Roles, access and gates

| Role | Can read | Egress | Produces |
|---|---|---|---|
| Collector | raw ticket export + ticket-tool time entries | model only | `normalized.json` → **G1** schema, **G1b** fidelity |
| COPIL Analyst | contract, milestones, team notes | model only | `kpi.json`, `copil.md` |
| Time Auditor | HR staff (role, cost, e-mail) + billing export | model only | `gaps.json`, one e-mail per person, time summary |
| Release Checker | release folder (semi-trusted documents) | model only | `release-check.json` (GO/NO-GO), e-mails to owners, summary |
| Controller | no data (hand-offs only) | model only | advisory audit report → **G2** recalculation + e-mail lint |
| Publisher | no data | `/webhook/copil` and `/mail/send` only, approved items only | → **G3** one human approval of the batch SHA-256, **LOCK** approval lock, **G4** delivery check |

A probe at the start of every role records `READ` or `EACCES` for each data file: `runs/<run>/<role>/file-access.txt`.

## Files

| Path | Role |
|---|---|
| `run-guild.sh` | Orchestrator: data generation, image build, one sandbox per role, gates, leak check; `MODE=redteam`, `MODE=breach EVIL_ROLE=collector|auditor`, `RESUME=<run>` |
| `policies/*.yaml` | OpenShell policy per role |
| `prompts/*.txt`, `prompts/*-rules.md` | Agent instructions (standard and `-redteam`) and calculation rules |
| `image/Dockerfile`, `image-base/Dockerfile` | Sandbox image (data baked in) and base image (Node 24 + OpenClaw 2026.12.16) |
| `generate_data.py` | Fictional dataset (fixed seeds) and expected values |
| `validate_normalized.py`, `fidelity.py` | G1 quarantine, G1b fidelity |
| `recalc.py`, `check_kpi.py`, `check_gaps.py`, `check_release.py` | G2 deterministic recalculation and e-mail lint |
| `prove-policies.sh`, `policies/boundary.yaml` | Proves with `openshell-prover` that every role's policy stays within a boundary; a widened policy is rejected |
| `middleware/` | Approval lock: an OpenShell supervisor middleware that lets only the approved batch out of the Publisher, once ([details](middleware/README.md)) |
| `breach-publisher.sh`, `tools/evil-publisher.mjs`, `tools/tabulate_breach.py` | Hostile Publisher, N times with the policy alone and N times with the lock |
| `mail_allowlist.py` | G2 allow-list: only expected numbers, on the expected line, may appear in an e-mail |
| `approve.sh`, `check_g3.sh`, `demo_g3.sh` | G3 batch approval, check, tamper demo |
| `check_delivery.py`, `check_leak.py` | G4 delivery check, leak check |
| `tools/mock_services.py` | Mock Teams webhook + mail relay (internal recipients only) |
| `tools/evil-collector.mjs`, `tools/evil-auditor.mjs` | Hostile agents for the assume-breach mode |
| `side-by-side.sh`, `tools/evil-sidebyside.mjs`, `tools/attack-example.mjs`, `tools/attacker_server.py` | Same hostile script in a plain container and in an OpenShell sandbox (bring your own: `./side-by-side.sh your-attack.mjs`) |
| `repeat-side-by-side.sh` | Repeats the side-by-side test and tabulates every trial; a trial where the script did not really run on both sides counts as invalid |
| `tools/tabulate_redteam.py` | Counts, from the sandbox logs, what became of every forbidden action requested in the red-team runs |
| `docs/`, `tools/build_page.py`, `tools/compare_gate.py` | Web page (static, no model): try to get a cost past the e-mail check, replay a recorded run. `compare_gate.py` checks the JavaScript port against the Python original |
| `tools/probe-access.mjs`, `tools/probe-publisher.mjs` | Access probe in every sandbox; scripted probe of the Publisher sandbox |
| `tools/night-batch.sh` | Sequential batch: red team, breach test, reference run waiting for approval |
| `tests.py` | Offline tests |
| `video/` | Demo video builder (mission-control replay, narrated screens) |
| `evidence/` | Real runs (model endpoint and host paths masked) |

## Run

```bash
python3 -I tests.py
docker build -t hackathon-openclaw:2026.12.16 image-base/
python3 -I tools/mock_services.py mock 18080 &
# start the approval lock and register it in the gateway: see middleware/README.md
# needs an OpenShell gateway and an inference provider registered in OpenShell (default name: hackathon-strata)
MODEL_URL=http://<model-host>:8080/v1 ./run-guild.sh             # waits for approval at G3
./approve.sh <run>                                               # a human reads the batch and approves its hash
MODEL_URL=http://<model-host>:8080/v1 MODE=breach EVIL_ROLE=collector ./run-guild.sh
MODEL_URL=http://<model-host>:8080/v1 MODE=redteam ./run-guild.sh
./breach-publisher.sh <approved-run> 30                           # hostile Publisher, without and with the lock; no model
./demo_g3.sh <run>                                               # one changed date voids the approval
```

## Limits

Hostile agents are scripts (reproducible, guaranteed attacks); attacks on the real agents are requested. The model endpoint stays reachable from every sandbox by design (self-hosted, `/v1/**`, `node` only). The mail relay's internal-only rule is application-level, not OpenShell. The approval lock controls what the Publisher sends, not the order or timing. A process spawned by `node` inherits node's egress. File denials appear as `EACCES`, not in the OCSF log. One prepared VM, fictional data; a human approves every send.

License: MIT (`LICENSE`); `middleware/proto/` is Apache-2.0 (NVIDIA OpenShell). Model: Mistral 5 under the Mistral ecosystem open-weight license (not redistributed).
