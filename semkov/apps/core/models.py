from django.db import models
from django.db.models import query


class EmailQuerySet(query.QuerySet):
    pass


class EmailManager(models.Manager):
    def get_queryset(self) -> EmailQuerySet:
        return EmailQuerySet(self.model, using=self._db)


class Email(models.Model):
    name = models.CharField(max_length=255, blank=True, null=True)  # noqa
    contact = models.CharField(max_length=255)
    subject = models.CharField(max_length=255)
    message = models.TextField()
    meta = models.TextField(blank=True, null=True)  # noqa
    is_sent = models.BooleanField(blank=True, default=False)
    created = models.DateTimeField(auto_now_add=True)

    objects = EmailManager()

    def __str__(self) -> str:
        return self.subject  # ty: ignore
