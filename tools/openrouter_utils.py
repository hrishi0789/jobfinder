import requests
from typing import List, Optional
import os
import json
import hashlib


# Cache file for selected model (workspace-relative)
_CACHE_PATH = ".openrouter_selected_model.json"


def list_openrouter_models(api_key: str, base_url: str = "https://api.openrouter.ai/v1") -> List[str]:
    """Return a list of model IDs accessible with the given OpenRouter API key."""
    if not api_key:
        return []

    # Try multiple known OpenRouter endpoints (some projects use different hosts/paths)
    endpoints = [
        f"{base_url}/models",
        f"{base_url}/models/list",
        "https://api.openrouter.ai/models",
        "https://api.openrouter.ai/v1/models",
        "https://openrouter.ai/api/v1/models",
        "https://openrouter.ai/models",
    ]
    headers = {"Authorization": f"Bearer {api_key}"}

    for url in endpoints:
        try:
            resp = requests.get(url, headers=headers, timeout=10)
        except Exception:
            continue

        if resp.status_code != 200:
            continue

        try:
            data = resp.json()
        except Exception:
            continue

        # Normalize different possible response shapes
        models = []
        if isinstance(data, dict):
            # common shapes: {"models": [...]}, {"data": [...]}
            for key in ("models", "data", "result", "available_models"):
                if key in data and isinstance(data[key], list):
                    items = data[key]
                    for it in items:
                        if isinstance(it, str):
                            models.append(it)
                        elif isinstance(it, dict):
                            for id_key in ("id", "model", "name"):
                                if id_key in it:
                                    models.append(it[id_key])
                                    break
                    if models:
                        return models

            # If the dict itself looks like a model map
            for k, v in data.items():
                if isinstance(v, dict) and ("id" in v or "model" in v):
                    models.append(k)
            if models:
                return models

        elif isinstance(data, list):
            for it in data:
                if isinstance(it, str):
                    models.append(it)
                elif isinstance(it, dict):
                    for id_key in ("id", "model", "name"):
                        if id_key in it:
                            models.append(it[id_key])
                            break
            if models:
                return models

    return []


def choose_openrouter_model(api_key: str, base_url: str = "https://api.openrouter.ai/v1") -> Optional[str]:
    """Pick a sensible model ID from the list of available OpenRouter models.

    Preference order is configurable inside the function; if none of the
    preferred models are available, returns the first available model.
    """
    # Check cache first (validate by API key hash)
    try:
        if os.path.exists(_CACHE_PATH) and api_key:
            with open(_CACHE_PATH, "r") as f:
                cached = json.load(f)
            key_hash = hashlib.sha256(api_key.encode()).hexdigest()
            if cached.get("key_hash") == key_hash and cached.get("model"):
                return cached.get("model")
    except Exception:
        pass

    available = list_openrouter_models(api_key, base_url=base_url)
    if not available:
        return None

    # Preferred candidates (in order): prioritize low-cost, efficient models first
    preferred = [
        "openai/gpt-4o-mini",           # extremely cheap, efficient variant
        "google/gemini-flash-1.5-8b",   # very cheap/free on openrouter
        "meta-llama/llama-3.1-8b-instruct:free", # free model
        "mistralai/mistral-7b-instruct:free",    # free model
        "openai/gpt-4o",                # high-quality
        "openrouter/auto-beta",         # router-managed automatic choice
    ]

    for p in preferred:
        if p in available:
            chosen = p
            break
    else:
        # Fall back to first available
        chosen = available[0]

    # Write cache
    try:
        key_hash = hashlib.sha256(api_key.encode()).hexdigest() if api_key else None
        with open(_CACHE_PATH, "w") as f:
            json.dump({"model": chosen, "key_hash": key_hash}, f)
    except Exception:
        pass

    return chosen
