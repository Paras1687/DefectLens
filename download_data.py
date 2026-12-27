from huggingface_hub import snapshot_download

snapshot_download(
    repo_id="foersben/mvtec-ad",
    repo_type="dataset",
    allow_patterns="bottle/**",
    local_dir="data/raw"
)

print("Dataset downloaded successfully!")