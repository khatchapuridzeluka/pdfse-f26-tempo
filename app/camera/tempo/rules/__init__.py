"""Safety rules. To add a rule (e.g. vests): create a new file with a Rule subclass
and add an instance of it to default_rules() below."""
from .base import Rule
from .helmet import HelmetRule


def default_rules():
    return [HelmetRule()]


__all__ = ["Rule", "HelmetRule", "default_rules"]
