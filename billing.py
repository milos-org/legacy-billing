import yaml


def load_rates(path):
    with open(path) as handle:
        return yaml.load(handle, Loader=yaml.Loader)
