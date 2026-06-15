from dataclasses import dataclass

@dataclass
class AppConfig:
    abstract_concepts: list[str] = None
    sensory_domains: list[str] = None
    metaphor_intensity_range: tuple[float, float] = (0.5, 1.0)
    metaphor_types: list[str] = None

def get_default_config() -> AppConfig:
    return AppConfig(
        abstract_concepts=[
            "love", "anger", "happiness", "sadness", "fear", "knowledge", "time", "justice"
        ],
        sensory_domains=[
            "warmth", "cold", "light", "darkness", "sweetness", "bitterness", "smoothness", "roughness", "loudness", "silence"
        ],
        metaphor_types=["direct", "implied", "personification", "synesthesia"]
    )
