import json
import os
import re

def extract_demo(file_path, account_id):

    with open(file_path, "r") as f:
        text = f.read().lower()

    memo = {
        "account_id": account_id,
        "company_name": None,
        "business_hours": {},
        "office_address": None,
        "services_supported": [],
        "emergency_definition": [],
        "emergency_routing_rules": {},
        "non_emergency_routing_rules": {},
        "call_transfer_rules": {},
        "integration_constraints": [],
        "questions_or_unknowns": [],
        "notes": "generated from demo call"
    }

    if "fire alarm" in text:
        memo["services_supported"].append("fire alarm service")

    if "sprinkler" in text:
        memo["services_supported"].append("sprinkler repair")

    if "sprinkler leak" in text:
        memo["emergency_definition"].append("sprinkler leak")

    if "fire alarm activation" in text:
        memo["emergency_definition"].append("fire alarm activation")

    memo["call_transfer_rules"] = {
        "timeout_seconds": 60,
        "fallback": "notify dispatch"
    }

    out_dir = f"outputs/accounts/{account_id}/v1"
    os.makedirs(out_dir, exist_ok=True)

    with open(f"{out_dir}/memo.json","w") as f:
        json.dump(memo,f,indent=4)

    return memo