import json
import logging
import re
import subprocess


logging.basicConfig()
logging.getLogger().setLevel(logging.INFO)

def ensure_model_is_downloaded():
    model_name = "gpt-oss:20b"
    try:
        result = subprocess.run(
            ["ollama", "list"],
            stdout=subprocess.PIPE,
            text=True,
        )
        models = [re.split("\\s+", res)[0] for res in result.stdout.split("\n")]

        if model_name not in models:
            logging.info(f"❌ Model {model_name} not found. Downloading...")
            subprocess.run(["ollama", "pull", model_name], check=True)
        else:
            logging.info(f"✅ Model {model_name} already installed.")
    except:
        pass

ensure_model_is_downloaded()
