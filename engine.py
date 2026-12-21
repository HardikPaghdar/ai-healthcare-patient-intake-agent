from common import *

TRAINING = {
    "appointment": ["book appointment schedule visit", "need appointment next week", "reserve clinic visit", "change appointment date"],
    "registration": ["new patient registration", "update contact information", "fill intake form", "register patient details"],
    "records": ["request medical records", "copy of visit summary", "retrieve my records", "request documents"]
}

def run(d):
    patient = required(d, "patient")
    department = choice(d, "department", ["General practice", "Dental", "Physiotherapy", "Unsure"])
    consent = choice(d, "consent", ["Permission granted", "Not granted"])
    reason = required(d, "reason")
    history = required(d, "history")
    preferred = choice(d, "preferred", ["Morning", "Afternoon", "Any"])
    if consent != "Permission granted":
        return result("Intake not submitted", "Permission not granted. No patient details are retained.", [["Status","Blocked"],["Consent","Not granted"],["Queue","None"]], [], ["Consent gate","Submission blocked"], "Blocked", [], {"label":"blocked","confidence":0.0})
    model = classify(reason, TRAINING)
    route = department if department != "Unsure" else "Reception review"
    return result("Intake review packet", "Administrative routing only. A staff member must confirm the department and appointment. This demo does not assess symptoms or urgency.",
        [["Review queue",route],["Preferred time",preferred],["Status","Staff review"]],
        [["Patient alias",patient],["Requested department",department],["Request",reason],["History note (synthetic)",history],["Preferred appointment",preferred]],
        ["Permission check","Administrative classification","Staff review"], "Staff review", ["Confirm receipt"], model)

def transition(r, action):
    if action != "Confirm receipt":
        raise ValueError("Unknown action")
    r["status"] = "Received by staff (simulated)"
    r["summary"] = "Staff receipt recorded; appointment is not confirmed and no medical advice is provided."
    r["actions"] = []
    return r
