
from django.core.exceptions import ValidationError


def passwd(ip):

    if len(ip) < 8:
        raise ValidationError(
            "Password must contain at least 8 characters."
        )


def gmail(ip):

    if not ip.lower().endswith("@gmail.com"):
        raise ValidationError(
            "Please enter a valid Gmail address."
        )
