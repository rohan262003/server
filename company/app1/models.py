from django.db import models

class company(models.Model):
    Name=models.CharField(max_length=50)
    CEO=models.CharField(max_length=50)
    Location=models.CharField(max_length=50)