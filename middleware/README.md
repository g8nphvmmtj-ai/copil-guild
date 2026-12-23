# Approval lock

An OpenShell [supervisor middleware](https://docs.nvidia.com/openshell/v0.1.9/extensibility/supervisor-middleware/overview) with no AI in it. OpenShell asks it about every HTTP request the Publisher sends, before the request leaves the sandbox boundary.

- The request goes through only if it is one item of the batch a human approved, for this sandbox, not sent yet.
- What leaves is the approved copy of the body, not the agent's. Other headers are removed, a query string is refused.
- Not approved, changed, sent twice, lock service down: `403`, nothing leaves (`on_error: fail_closed`).

`arm_lock.py` fills the lock after gate G3. It recomputes the batch hash and refuses to arm if it is not the approved one. Every decision goes to `lock/decisions.jsonl`; the service reads it back at start, so a restart does not reopen a sent item.

## Setup

```bash
docker build -t copil-approval-lock middleware/
mkdir -p lock
docker run -d --name copil-approval-lock --network host --read-only --cap-drop ALL --user "$(id -u):$(id -g)" -v "$PWD/lock:/state" copil-approval-lock
```

Then merge `gateway.toml.example` into the gateway configuration and restart the gateway. With the snap, the file is `~/snap/openshell/common/.config/openshell/gateway.toml` and the service `snap.openshell.user-gateway`. The gateway does not start if the lock service is down.

`policies/publisher.yaml` attaches the lock. `policies/compare/publisher-policy-only.yaml` is the same policy without it, used by `breach-publisher.sh`.

## Limits

- "Once" means once per sandbox. Resuming a run creates a new sandbox and arms it again.
- The order and timing of approved messages stay under the Publisher's control.
- The gRPC link is plain text on the loopback interface of one machine. Use TLS anywhere else.
- `openshell-prover` 0.1.9 does not analyse middleware. `prove-policies.sh` proves the network and file reach without that section, and only checks that the lock is attached.

`proto/` contains the OpenShell 0.1.9 protocol files, unchanged (Apache-2.0, NVIDIA).
