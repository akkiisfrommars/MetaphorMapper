import argparse
import sys
from metaphor_generator.config import get_default_config, AppConfig
from metaphor_generator.generator import MetaphorGenerator
from metaphor_generator.utils import save_dataset_to_json, load_config_from_json

def main():
    parser = argparse.ArgumentParser(description="Metaphorical Mapping AI Dataset Generator")
    parser.add_argument("-o", "--output", type=str, default="metaphor_dataset.json",
                        help="Output file path for the generated dataset.")
    parser.add_argument("-n", "--num_samples", type=int, default=100,
                        help="Number of metaphorical sentence pairs to generate.")
    parser.add_argument("-c", "--config", type=str,
                        help="Path to a JSON configuration file.")

    args = parser.parse_args()

    config = get_default_config()
    if args.config:
        try:
            loaded_config_data = load_config_from_json(args.config)
            # Basic merging: overwrite defaults with loaded values
            config = AppConfig(**loaded_config_data)
            print(f"Loaded configuration from {args.config}")
        except FileNotFoundError:
            print(f"Error: Configuration file not found at {args.config}", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"Error loading configuration from {args.config}: {e}", file=sys.stderr)
            sys.exit(1)

    if not config.abstract_concepts or not config.sensory_domains or not config.metaphor_types:
        print("Error: Configuration is incomplete. Ensure abstract_concepts, sensory_domains, and metaphor_types are set.", file=sys.stderr)
        sys.exit(1)

    generator = MetaphorGenerator(config)
    dataset = generator.generate_dataset(args.num_samples)

    try:
        save_dataset_to_json(dataset, args.output)
        print(f"Successfully generated {len(dataset)} samples and saved to {args.output}")
    except IOError as e:
        print(f"Error saving dataset to {args.output}: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
