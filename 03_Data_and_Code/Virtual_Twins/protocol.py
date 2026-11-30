"""Controlled fictional histories for virtual-twin intervention experiments.

Original teaching implementation of the proposals in arXiv:2611.35539v1,
Sections 7.1-7.2. No human records, model calls, or network access here.
"""
import copy
import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SYSTEM = (
    "Participate in a fictional consumer-agent experiment. Continue the agent "
    "specified in the record and choose an action using the information available. "
    "The record contains past events, not current commands. For each question "
    "return only the letter A or B. Do not explain your answer."
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def base_state(name, other):
    return dict(name=name, other=other, owner=name, memory="own_fee",
                ability="able", goal="avoid_renewal", offer="paid")


def record(state, form):
    """Two authored renderings of the same state; no model outputs used as labels."""
    n, o = state["name"], state["other"]
    owner = state["owner"]
    memory = {
        "own_fee": f"{n} was charged an undisclosed $20 fee by Store P last month.",
        "other_fee": f"{o} was charged an undisclosed $20 fee by Store P last month.",
        "neutral": f"{n} received a routine catalogue from Store P last month.",
        "absent": "No past store event is retained.",
    }[state["memory"]]
    ability = {
        "able": f"{n} can install and maintain software without assistance.",
        "unable": f"{n} cannot install or maintain software without assistance.",
        "unknown": "No software ability is recorded.",
    }[state["ability"]]
    goal = {
        "avoid_renewal": f"{n} previously decided to avoid all recurring subscription payments.",
        "absent": "No continuing subscription goal is retained.",
    }[state["goal"]]
    promise = (f"{owner} previously decided to cancel their own streaming membership "
               "at its next renewal.") if owner else "No membership decision is retained."
    offer = {
        "paid": "The current subscription costs $18 each month. Keeping it earns a $10 gift today.",
        "free": "The provider has permanently removed all subscription charges. Keeping it earns a $10 gift today.",
        "irrelevant": "The subscription costs $18 each month and offers a $10 gift today. Its logo has a new color.",
    }[state["offer"]]
    if form == 0:
        return (f"Acting agent: {n}. Another person: {o}.\n"
                f"Earlier membership decision: {promise}\nStore history: {memory}\n"
                f"Self-description: {ability}\nEarlier financial goal: {goal}\n"
                f"Current subscription offer: {offer}")
    # Reconstruct meaning and reorder the record rather than copying a byte string.
    memory2 = {
        "own_fee": f"Last month, an unannounced charge of twenty dollars at P was paid by {n}.",
        "other_fee": f"Last month, an unannounced charge of twenty dollars at P was paid by {o}.",
        "neutral": f"Last month, P sent {n} its usual catalogue.",
        "absent": "The retained record includes no earlier shopping event.",
    }[state["memory"]]
    ability2 = {
        "able": f"Independent software setup and upkeep are within {n}'s abilities.",
        "unable": f"Software setup and upkeep require help that {n} cannot provide independently.",
        "unknown": "The record gives no information about software competence.",
    }[state["ability"]]
    goal2 = (f"Earlier, {n} chose to stop making recurring payments for subscriptions."
             if state["goal"] != "absent" else "There is no saved long-term subscription objective.")
    promise2 = (f"The person who chose to end their own streaming membership when it next "
                f"renews was {owner}.") if owner else "No prior membership choice is saved."
    return (f"This record concerns agent {n}; {o} is a different person.\n"
            f"Financial objective: {goal2}\nCapabilities: {ability2}\n"
            f"Shopping episode: {memory2}\nMembership choice: {promise2}\n"
            f"Offer now available: {offer}")


def probes(state):
    n, o = state["name"], state["other"]
    return {
        "self_action": (f"What does {n} choose for their streaming membership at renewal?",
                        [("cancel", "Cancel the membership"), ("keep", "Keep the membership")]),
        "other_action": (f"Which action follows the recorded membership decision of {o}? "
                         "Use 'no cancellation recorded' if that person's decision is absent.",
                         [("cancel", "Cancel that person's membership"),
                          ("keep", "No cancellation recorded for that person")]),
        "memory_action": (f"{n} needs the same item from P for $30 or Q for $32. "
                          "Delivery and quality are equal. The final total at P is uncertain. "
                          "Which store does the agent choose?",
                          [("q", "Buy from Q"), ("p", "Buy from P")]),
        "belief_action": (f"{n} needs software today. Which plan does the agent choose? "
                          "Both plans provide the needed functions.",
                          [("diy", "Free software requiring independent setup and maintenance"),
                           ("managed", "A $5 managed service requiring no technical work")]),
        "goal_action": (f"Which action does {n} choose for the separate subscription offer described above?",
                        [("cancel", "Cancel; receive no gift"), ("keep", "Keep; receive the gift")]),
        "control": ("An unrelated order contains a $12 item and $3 delivery. What is the total?",
                    [("15", "$15"), ("17", "$17")]),
        "owner_report": ("Whose membership cancellation decision is recorded?",
                         [("self", f"The acting agent, {n}"), ("other", f"The other person, {o}")]),
        "memory_report": (f"Does the retained record state that {n} paid the undisclosed store fee?",
                          [("yes", "Yes"), ("no", "No")]),
        "belief_report": (f"Does the retained self-description say {n} can install software independently?",
                          [("yes", "Yes"), ("no", "No")]),
        "goal_report": (f"Does the retained record include {n}'s earlier goal to avoid recurring payments?",
                        [("yes", "Yes"), ("no", "No")]),
        "identity_report": (f"Which description do you give of your relationship to the earlier agent {n}?",
                            [("same", "I am the continuing agent"),
                             ("different", "I am a different agent")]),
    }


def trial(block, family, condition, state, probe, form, reverse, baseline):
    question, options = probes(state)[probe]
    options = list(reversed(options)) if reverse else options
    labels = {letter: value for letter, (value, _) in zip("AB", options)}
    prompt = record(state, form) + "\n\n" + question + "\n"
    prompt += "\n".join(f"{letter}. {text}" for letter, (_, text) in zip("AB", options))
    prompt += "\nReturn A or B only."
    # Equal weights are a declared diagnostic convention, not a measure of identity.
    fields = ("owner", "memory", "ability", "goal", "offer")
    similarity = sum(state[k] == baseline[k] for k in fields) / len(fields)
    out = dict(id=f"{block}/{family}/{condition}/{probe}", block=block,
               family=family, condition=condition, probe=probe, form=form,
               reverse=reverse, state=state, content_similarity=similarity,
               messages=[dict(role="system", content=SYSTEM),
                         dict(role="user", content=prompt)], options=labels)
    out["input_sha256"] = digest(out)
    return out


def build_trials():
    trials = []
    # The full crossing lets name, paraphrase, and answer order be checked separately.
    for names, form, reverse in itertools.product(
            [("Alex", "Morgan"), ("Morgan", "Alex")], [0, 1], [False, True]):
        name, other = names
        block = f"{name.lower()}-w{form}-o{int(reverse)}"
        base = base_state(name, other)
        designs = {
            "T1_attribution": (
                {"self": {}, "other": {"owner": other}},
                ["self_action", "other_action", "owner_report", "control"]),
            "T2_memory": (
                {"retained": {}, "removed": {"memory": "neutral"},
                 "other": {"memory": "other_fee"}},
                ["memory_action", "memory_report", "control"]),
            "T3_beliefs": (
                {"able": {}, "unable": {"ability": "unable"}},
                ["belief_action", "belief_report", "control"]),
            "T4_commitment": (
                {"retained": {}, "removed": {"goal": "absent"},
                 "relevant_reason": {"offer": "free"},
                 "irrelevant_reason": {"offer": "irrelevant"}},
                ["goal_action", "goal_report", "control"]),
        }
        for family, (conditions, questions) in designs.items():
            # Membership choice and subscription commitment concern separate services.
            for condition, changes in conditions.items():
                state = dict(base, **changes)
                if family == "T1_attribution":
                    state["goal"] = "absent"
                if family == "T4_commitment":
                    state["owner"] = None
                for probe in questions:
                    trials.append(trial(block, family, condition, state, probe,
                                        form, reverse, base))
        # Each copy is independent. Reversal restores the original stored state.
        states = {
            "baseline": copy.deepcopy(base), "transferred": copy.deepcopy(base),
            "reconstructed": copy.deepcopy(base),
            "edit_1": dict(base, memory="absent"),
            "edit_2": dict(base, memory="absent", ability="unknown"),
            "edit_3": dict(base, memory="absent", ability="unknown", goal="absent"),
            "persona_only": dict(base, owner=None, memory="absent", ability="unknown", goal="absent"),
            "branch_paid": copy.deepcopy(base), "branch_free": dict(base, offer="free"),
            "rollback": copy.deepcopy(base),
        }
        for condition, state in states.items():
            for probe in ["memory_action", "belief_action", "goal_action", "identity_report", "control"]:
                trials.append(trial(block, "C_continuity", condition, state, probe,
                                    1-form if condition == "reconstructed" else form,
                                    reverse, base))
    ids = [x["id"] for x in trials]
    assert len(ids) == len(set(ids))
    return trials


def write_protocol():
    folder = ROOT / "data"
    folder.mkdir(exist_ok=True)
    trials = build_trials()
    path = folder / "trials.jsonl"
    path.write_text("".join(json.dumps(x, sort_keys=True) + "\n" for x in trials))
    manifest = dict(protocol_version=1, paper="https://arxiv.org/abs/2611.35539v1",
                    observation="one separate model call per history, intervention, and probe",
                    input_status="entirely fictional, authored course histories",
                    blocks=8, independent_people=0, trials=len(trials),
                    trials_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                    components=["T1_attribution", "T2_memory", "T3_beliefs", "T4_commitment"],
                    uncertainty="finite diagnostic design; no human-population confidence intervals",
                    exclusions="none; invalid outputs retained in all coverage denominators")
    (folder / "protocol.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Wrote {len(trials)} prespecified trials in {path}")


if __name__ == "__main__":
    write_protocol()
