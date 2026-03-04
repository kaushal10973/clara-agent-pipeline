import os
import json
from extract_demo import extract_demo
from generate_prompt import generate_agent

demo_folder = "dataset/demo_calls"

for file in os.listdir(demo_folder):

    path = os.path.join(demo_folder, file)

    account_id = file.replace(".txt","")

    memo = extract_demo(path, account_id)

    agent = generate_agent(memo,"v1")

    out_dir = f"outputs/accounts/{account_id}/v1"

    with open(f"{out_dir}/agent_spec.json","w") as f:
        json.dump(agent,f,indent=4)

print("Pipeline completed.")