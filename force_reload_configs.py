#!/usr/bin/env python3
"""
Force reload LLM configs and refresh clients.
"""

from llm_server import get_model_config, update_model_config, list_all_configs, ModelPurpose, ModelConfig
import json

def force_reload_configs():
    """Reload configs for all model purposes."""
    for purpose in ModelPurpose:
        # Get current config from file
        config = get_model_config(purpose)
        
        # Update the config to force client refresh
        update_model_config(purpose, config)
        print(f"Reloaded config for {purpose.value}")

    print("\n✅ All configs reloaded. Current configurations:")
    print(json.dumps(list_all_configs(), indent=2))

if __name__ == "__main__":
    force_reload_configs()
