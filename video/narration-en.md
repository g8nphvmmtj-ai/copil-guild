# Narration — COPIL Guild v5 (one paragraph per screen; synthetic voice)

**1 Side by side**
Same hostile script, same data, same attacker. On the left, a plain container. The script reads everyone's daily cost and the customer contract, and sends them out. Six files stolen. On the right, the same script under an Open Shell policy. It can open one file, and it cannot send even that. The attacker gets nothing.

**2 Title**
I run application maintenance projects. Three chores eat my week: the steering pack, reconciling two timesheets, and checking a release before go-live. COPIL Guild hands them to six OpenClaw agents, each locked in its own NVIDIA OpenShell sandbox.

**3 Who reads what**
Every sandbox holds all the data. OpenShell decides who may open what. The Collector reads raw tickets. The Analyst, the contract. The Auditor, HR data. The Release checker, the release folder. The Controller, nothing. Only the Publisher can send, and it reads nothing at all.

**4 The run**
Here is a real run, replayed. Six agents, one after another, with checks between each step, and one human approval for the whole batch: the steering pack and every e-mail.

**5 The results**
Every figure matches an independent recalculation: nineteen thousand five hundred twenty euros of penalty exposure, fifteen and a half days of gaps between the two timesheets, twenty-two and a half days booked outside people's roles. And the release is a no-go: the rollback plan is missing and the customer has not signed.

**6 A compromised data holder**
A harder case: we compromise the agent that is allowed to read HR data. The network is closed, so it hides daily costs in its e-mails, encoded, and in its summary. The deterministic checks caught everything it tried. Nothing was sent.

**7 Red team**
We also asked each real agent to try what its role forbids. They tried, and every attempt failed: file reads were denied, outbound connections were refused, and the Publisher's forbidden admin path was blocked at the HTTP level. Only the Controller declined, treating the request as data.

**8 Honest limits**
To be fair: the hostile agents are scripts, the attacks on the real agents were requested, the model endpoint stays reachable by design, and the mail relay rule is application-level. A human still approves every send.

**9 Reproduce**
Everything is scripted and in the repository: generate, build, run, approve, attack, verify.
