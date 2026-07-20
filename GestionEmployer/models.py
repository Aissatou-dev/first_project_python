from django.db import models
class Employer(models.Model):
    nomcomplet=models.CharField(max_length=100)
    adresse =models.TextField()
    email =models.EmailField()
    password = models.TextField()

    def __str__(self):
        return self.nomcomplet



# Create your models here.
