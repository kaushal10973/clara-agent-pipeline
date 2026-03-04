# Clara Agent Automation Pipeline

## Architecture

Demo Transcript
→ Extraction
→ Account Memo JSON
→ Retell Agent Spec

Onboarding Transcript
→ Update Memo
→ Generate v2 Agent
→ Create Changelog

## Run Instructions

1 Clone repo

2 Add transcripts into

dataset/demo_calls
dataset/onboarding_calls

3 Run

python scripts/run_pipeline.py

## Outputs

outputs/accounts/<account_id>/v1
outputs/accounts/<account_id>/v2