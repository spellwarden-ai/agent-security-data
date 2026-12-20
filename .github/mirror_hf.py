"""Copy the released dataset to its Hugging Face mirror, spellwarden-ai/agent-security-data. The card is
huggingface/README.md (Hugging Face needs its own front matter); the data files go as they are. Runs in the release
workflow after the check, with the token in HF_TOKEN; without a token it does nothing and says so."""
import os
import sys
from pathlib import Path

from huggingface_hub import HfApi

REPO = "spellwarden-ai/agent-security-data"
root = Path(__file__).resolve().parent.parent
token = os.environ.get("HF_TOKEN", "")
if not token:
    print("mirror:skipped:no_token")
    sys.exit(0)
tag = os.environ.get("TAG", "")
api = HfApi(token=token)
api.create_repo(REPO, repo_type="dataset", exist_ok=True)
api.upload_folder(
    repo_id=REPO, repo_type="dataset", folder_path=str(root),
    allow_patterns=["agent-security-monthly.csv", "agent-security-monthly.json", "schema.json", "issues/*.json",
                    "LICENSE", "CITATION.cff"],
    commit_message=f"Issue {tag}" if tag else "Sync from GitHub")
api.upload_file(repo_id=REPO, repo_type="dataset", path_or_fileobj=str(root / "huggingface" / "README.md"),
                path_in_repo="README.md", commit_message=f"Card for issue {tag}" if tag else "Card")
print("mirror:ok")
