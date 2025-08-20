from django.db import models

class AppInfo(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    screenshots = models.ImageField(upload_to='screenshots/')
    download_link = models.URLField()

