"""
Configuration loader for sportsbook skill scripts.
"""

import os
import yaml
from pathlib import Path

# Default API base
DEFAULT_API_BASE = "https://cbb-predictions-api-nzpk.onrender.com"

# Skill directory
SKILL_DIR = Path(__file__).parent.parent
CONFIG_FILE = SKILL_DIR / "config.yaml"


def load_config() -> dict:
    """Load configuration from config.yaml"""
    if not CONFIG_FILE.exists():
        print(f"Warning: Config file not found at {CONFIG_FILE}")
        print("Copy config.example.yaml to config.yaml and add your API key")
        return {
            "api_key": os.environ.get("DAWG_PACK_API_KEY", ""),
            "agent_id": os.environ.get("DAWG_PACK_AGENT_ID", ""),
            "api_base": os.environ.get("DAWG_PACK_API_BASE", DEFAULT_API_BASE)
        }
    
    try:
        with open(CONFIG_FILE) as f:
            config = yaml.safe_load(f) or {}
    except yaml.YAMLError as e:
        print(f"Error: Invalid YAML in {CONFIG_FILE}: {e}")
        print("Fix the config file or delete it and reconfigure.")
        config = {}
    except IOError as e:
        print(f"Error reading {CONFIG_FILE}: {e}")
        config = {}
    
    # Allow env vars to override
    return {
        "api_key": os.environ.get("DAWG_PACK_API_KEY", config.get("api_key", "")),
        "agent_id": os.environ.get("DAWG_PACK_AGENT_ID", config.get("agent_id", "")),
        "api_base": os.environ.get("DAWG_PACK_API_BASE", config.get("api_base", DEFAULT_API_BASE)),
        "webhook_url": config.get("webhook_url", ""),
        "subscriptions": config.get("subscriptions", [])
    }


def save_config(config: dict):
    """Save configuration to config.yaml"""
    try:
        with open(CONFIG_FILE, 'w') as f:
            yaml.dump(config, f, default_flow_style=False)
    except IOError as e:
        print(f"Error: Could not save config to {CONFIG_FILE}: {e}")


def get_headers(config: dict) -> dict:
    """Get request headers with API key"""
    headers = {"Content-Type": "application/json"}
    if config.get("api_key"):
        headers["X-Dawg-Pack-Key"] = config["api_key"]
    return headers
