import yaml
from lxml import etree


def parse_yaml(data):
    return yaml.full_load(data)


def load_settings(data):
    return yaml.load(data, Loader=yaml.Loader)


def parse_xml(data):
    root = etree.fromstring(data, etree.XMLParser(resolve_entities=True))
    return {child.tag: child.text for child in root}
