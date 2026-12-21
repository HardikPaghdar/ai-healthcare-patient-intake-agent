# AI Healthcare Patient Intake Agent

Collect fictional registration details, organize administrative requests, and route to a staff review queue.

**Interactive case study · Python / FastAPI · Local NLP model · SQLite · Browser UI**

![Actual Chromium browser screenshot — workflow result](docs/images/browser-workflow.png)

## Business use case

A clinic receptionist receives registration forms, department requests and scheduling preferences. The workflow produces an administrative review packet.

This repository is an independent, runnable **portfolio demonstration**, not a production service or a customer deployment. It uses fictional data and never triggers an external action.

## Demo walkthrough

| Stage | Behavior |
| --- | --- |
| Permission check | Confirm synthetic-data permission |
| Organize request | Classify administrative intent |
| Staff review | Review queue and receipt |

1. Launch the app and open [http://localhost:8000](http://localhost:8000).
2. Click **Load sample**, then **Run workflow**. Expected result: **Staff review**.
3. Choose **Confirm receipt**. The result changes to **Received by staff (simulated)**.
4. Export the result and inspect the persisted activity history.

![Actual Chromium browser screenshot — confirmed next action](docs/images/browser-confirmed.png)

[View mobile screenshot](docs/images/browser-mobile.png) · [Initial execution report](docs/images/workflow.png) · [Confirmed execution report](docs/images/confirmed.png)

## How it works

```mermaid
flowchart LR
    A[Browser / REST request] --> B[Validate inputs]
    B --> C[Local intent classifier]
    B --> D[Domain guardrails]
    C --> D
    D --> E[Explainable result]
    E --> F[SQLite run record]
    F --> G[Explicit human action]
    G --> H[Updated record / export]
```

The department is explicitly selected by the user, not inferred from symptoms. The text model categorizes appointment, records or registration requests. No clinical urgency assessment, triage, diagnosis, treatment advice, appointment confirmation, healthcare system connection or compliance claim is made. Use only synthetic information; the local demo stores results unencrypted and is not suitable for real patient data.

The model is a small multinomial Naive Bayes classifier trained at runtime on bundled example utterances. It runs offline without keys. Its score is **not calibrated** and should never be interpreted as a validated probability or proof of accuracy. The deterministically enforced business rules control actions.

## Run locally

Requires Python 3.11+.

```bash
git clone https://github.com/HardikPaghdar/ai-healthcare-patient-intake-agent.git
cd ai-healthcare-patient-intake-agent
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app:app --host 127.0.0.1 --port 8000
```

Open [the demo](http://localhost:8000) or [Swagger API docs](http://localhost:8000/docs). No API keys are needed. The default SQLite file is `demo.sqlite3`; set the optional `DEMO_DB` environment variable to another path. To reset local demo history, stop the server and delete the SQLite file.

```bash
docker build -t health-demo .
docker run --rm -p 127.0.0.1:8000:8000 health-demo
```

## REST API

| Method | Path | Purpose |
| --- | --- | --- |
| GET | /health | Readiness |
| GET | /api/config | Sample inputs and workflow |
| POST | /api/runs | Execute a workflow |
| GET | /api/runs | Latest 20 local results |
| POST | /api/runs/{id}/action | Perform a currently permitted action |
| GET | /api/runs/{id}/download | Export JSON |

```bash
curl -X POST http://localhost:8000/api/runs \
  -H 'Content-Type: application/json' \
  -d '{"patient": "Patient DEMO-042", "consent": "Permission granted", "department": "Dental", "preferred": "Morning", "reason": "Book an appointment and schedule a clinic visit next week.", "history": "Returning demo patient; requests an updated registration form."}'
```

Import the [Postman collection](docs/postman_collection.json) to exercise the complete flow.

## Verification

```bash
python -m unittest discover -s tests -v
```

The automated suite covers the positive workflow, allowed state transitions, duplicate-action protection, invalid and negative inputs, and domain-specific behavior. The embedded screenshots were captured from the actual running application using Chromium in GitHub Actions. Both backend tests and browser smoke tests passed in the [verified CI run](https://github.com/HardikPaghdar/ai-healthcare-patient-intake-agent/actions/runs/50772242483). The linked execution reports are drawn from real FastAPI responses.

### Capture real browser screenshots

```bash
pip install playwright
python -m playwright install chromium
python scripts/capture_browser.py
```

The script starts a fresh local server, runs the sample, confirms an action, downloads the export, checks persistence and mobile width, and saves browser screenshots in `browser-screenshots/`. The CI workflow runs the same browser smoke test and uploads the files as an artifact.

## Repository structure

```text
app.py              HTTP API and SQLite persistence
engine.py           Domain rules and intent examples
common.py           Local classifier and validation
demo.json           Synthetic sample and UI configuration
static/             Responsive workflow UI
tests/              API and domain tests
docs/               Case study, Postman and real screenshots
.github/workflows/  Automated CI
```

## Limitations and next steps

This local demo does not implement authentication, production security, external integrations or a validated ML model. Do not enter real personal or business-sensitive data. See the [case study and production checklist](docs/case-study.md).

Built as part of [Hardik Paghdar's AI engineering portfolio](https://github.com/HardikPaghdar).
