from django.db import models

# Create your models here.
class Employee(models.Model):
      name=models.CharField(max_length=25,null=False,blank=False)
      email=models.EmailField()
      age=models.IntegerField()
      gender=models.CharField(max_length=25,null=False,blank=False)


      def __str__(self):
            self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='products/')
   
    def __str__(self):
        return self.name