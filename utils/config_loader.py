import yaml


REQUIRED_FIELDS = ["seed", "window", "version"]


def load_config(config_path):
    try:
        with open(config_path, "r") as file:
            config = yaml.safe_load(file)

        if not isinstance(config, dict):
            raise ValueError("Invalid config structure")

        for field in REQUIRED_FIELDS:
            if field not in config:
                raise ValueError(f"Missing config field: {field}")

        return config

    except yaml.YAMLError:
        raise ValueError("Invalid YAML format")

    except FileNotFoundError:
        raise FileNotFoundError(f"Config file not found: {config_path}")