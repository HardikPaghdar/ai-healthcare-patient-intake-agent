# Case study: AI Healthcare Patient Intake Agent

## Business scenario

A clinic receptionist receives registration forms, department requests and scheduling preferences. The workflow produces an administrative review packet.

## Implementation

The department is explicitly selected by the user, not inferred from symptoms. The text model categorizes appointment, records or registration requests. No clinical urgency assessment, triage, diagnosis, treatment advice, appointment confirmation, healthcare system connection or compliance claim is made. Use only synthetic information; the local demo stores results unencrypted and is not suitable for real patient data.

## Evaluation plan

- Run the positive sample locally, verify the expected result: **Staff review**.
- Perform the explicit next action: **Confirm receipt**. Verify the stored state becomes **Received by staff (simulated)**.
- Exercise the negative case and replay an already-completed action. The API must reject unauthorized or duplicate state changes.
- Review false-positive and false-negative intent classifications before considering a real deployment.

## Measurable outcomes to evaluate in a pilot (not measured here)

Compare time per request, manual correction rate, task completion rate and operator review rate against a human baseline. No real customer outcomes, savings, compliance certifications or production reliability are asserted.

## Production checklist

Add authentication, authorization, encrypted persistence, a retention policy, audit infrastructure, monitoring, input and API rate limits, and a reviewed integration with the actual system of record. Replace the tiny sample model with a validated model and domain evaluation dataset. Do not expose the demo server to the public internet as-is.
