from django.db import models

# Create your models here.
class Game(models.Model):
    name = models.CharField(max_length=200)
    img= models.ImageField(upload_to='games')
    text = models.TextField()

    def __str__(self):
        return self.name
class About(models.Model):
    name = models.CharField(max_length=200)
    img= models.ImageField(upload_to='about')
    text = models.TextField()

    def __str__(self):
        return self.name
class Product(models.Model):
    name = models.CharField(max_length=200)
    img= models.ImageField(upload_to='products/',null=True, blank=True)
    text = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name
class Controller(models.Model):
    name = models.CharField(max_length=200)
    img= models.ImageField(upload_to='controllers')
    text= models.TextField()

    def __str__(self):
        return self.name
class Testimonial(models.Model):
    name = models.CharField(max_length=200)
    text= models.TextField()
    comments= models.TextField()
    img= models.ImageField(upload_to='testimonials')

    def __str__(self):
        return self.name
class Services(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.IntegerField()
    massage = models.TextField()

    def __str__(self):
        return self.name