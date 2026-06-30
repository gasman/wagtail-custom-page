from django.db import models

from base.models import CustomPage


class HomePage(CustomPage):
    intro = models.TextField(blank=True)

    content_panels = CustomPage.content_panels + ["intro"]
