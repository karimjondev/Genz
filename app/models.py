from django.db import models

# Create your models here.

class Articles(models.Model):
    image1 = models.ImageField(upload_to="images/")
    image2 = models.ImageField(upload_to="images/")
    title = models.CharField(max_length=50)
    name = models.CharField(max_length=50)
    time = models.DateField(auto_created="now")

    def __str__(self):
        return self.name
    


class Popular(models.Model):
    image = models.ImageField(upload_to="images/")
    title = models.CharField(max_length=50)

    def __str__(self):
        return self.title



class Project(models.Model):
    image = models.ImageField(upload_to="images/")
    title = models.CharField(max_length=50)
    descraption = models.CharField(max_length=250)

    def __str__(self):
        return self.title
    


class Testimonials(models.Model):
    image = models.ImageField(upload_to="images/")
    name = models.CharField(max_length=50)
    title = models.CharField(max_length=50)
    descraption = models.CharField(max_length=250)

    def __str__(self):
        return self.name
    


class Technology(models.Model):
    image1 = models.ImageField(upload_to="images/")
    title = models.CharField(max_length=100)
    descraption = models.CharField(max_length=250)
    image2 = models.ImageField(upload_to="images/")
    name = models.CharField(max_length=50)
    time = models.DateField(auto_created="now")



class MyProjects(models.Model):
    image = models.ImageField(upload_to="images/")
    title = models.CharField(max_length=100)
    descraption = models.CharField(max_length=250)