import random
from .config import AppConfig
from .data_models import MetaphorPair

class MetaphorGenerator:
    def __init__(self, config: AppConfig):
        self.config = config
        if not self.config.abstract_concepts:
            raise ValueError("Abstract concepts must be defined in config.")
        if not self.config.sensory_domains:
            raise ValueError("Sensory domains must be defined in config.")
        if not self.config.metaphor_types:
            raise ValueError("Metaphor types must be defined in config.")

    def generate_metaphor(self) -> MetaphorPair:
        concept = random.choice(self.config.abstract_concepts)
        domain = random.choice(self.config.sensory_domains)
        metaphor_type = random.choice(self.config.metaphor_types)
        intensity = random.uniform(*self.config.metaphor_intensity_range)

        sentence = self._create_sentence(concept, domain, metaphor_type, intensity)

        return MetaphorPair(
            abstract_concept=concept,
            sensory_experience=domain,
            metaphorical_sentence=sentence,
            metaphor_type=metaphor_type,
            intensity=intensity
        )

    def _create_sentence(self, concept: str, domain: str, metaphor_type: str, intensity: float) -> str:
        # This is a simplified sentence generation. In a real-world scenario,
        # this would involve more sophisticated NLP techniques.
        templates = {
            "direct": f"{{concept}} is {{domain}}.",
            "implied": f"A sense of {{domain}} surrounded {{concept}}.",
            "personification": f"{{concept}} felt {{domain}}.",
            "synesthesia": f"The {{concept}} had a {{domain}} quality."
        }

        template = templates.get(metaphor_type, templates["direct"])
        sentence = template.format(concept=concept, domain=domain)

        # Adjust sentence based on intensity (very basic)
        if intensity < 0.3:
            sentence = f"A faint {{domain}} of {{concept}}."
        elif intensity > 0.8:
            sentence = f"An overwhelming {{domain}} of {{concept}}."

        return sentence

    def generate_dataset(self, num_samples: int) -> list[MetaphorPair]:
        return [self.generate_metaphor() for _ in range(num_samples)]
