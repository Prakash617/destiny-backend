from django.db import models

# Create your models here.

class NewsletterEmail(models.Model):
    topic = models.CharField(max_length=9999)
    content = models.TextField()

    def __st__(self):
        return self.topic

