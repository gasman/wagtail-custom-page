from django.db import models

from wagtail.models import AbstractPage

class CustomPage(AbstractPage):
    colour = models.CharField(max_length=100, blank=True)

    promote_panels = AbstractPage.promote_panels + ["colour"]
