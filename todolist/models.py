from django.db import models
from django.conf import settings


class Task(models.Model):

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tasks",
        null=True
    )

    task = models.CharField(max_length=100)

    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return self.task