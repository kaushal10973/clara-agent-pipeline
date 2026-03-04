import json
import os

def update_account(account_id):

    v1_path = f"outputs/accounts/{account_id}/v1/memo.json"

    with open(v1_path) as f:
        memo = json.load(f)

    memo["notes"] = "updated after onboarding"

    v2_dir = f"outputs/accounts/{account_id}/v2"
    os.makedirs(v2_dir, exist_ok=True)

    with open(f"{v2_dir}/memo.json","w") as f:
        json.dump(memo,f,indent=4)

    with open(f"changelog/{account_id}.md","w") as f:
        f.write("Updated from demo to onboarding\n")