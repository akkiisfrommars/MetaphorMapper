import json
from typing import List
from .data_models import MetaphorPair

def save_dataset_to_json(dataset: List[MetaphorPair], filepath: str):
    """Saves a list of MetaphorPair objects to a JSON file."""
    data = [item.__dict__ for item in dataset]
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)

def load_config_from_json(filepath: str) -> dict:
    """Loads configuration from a JSON file."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)
