
from django.db import models
from .validators import passwd, gmail


class userinfo(models.Model):

    username = models.CharField(
        max_length=150,
        unique=True
    )

    email = models.EmailField(
        validators=[gmail],
        unique=True
    )

    password = models.CharField(
        max_length=128,
        validators=[passwd]
    )

    def __str__(self):
        return self.username
