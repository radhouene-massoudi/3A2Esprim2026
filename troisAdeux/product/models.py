from django.db import models

# Create your models here.
class Product(models.Model):
   #ref=models.CharField(max_length=4,primary_key=True )
   desciption=models.CharField(max_length=6)
   createdAt=models.DateTimeField(auto_now_add=True,null=True)
   name=models.CharField(max_length=50,null=True)
   quantity=models.IntegerField(default=0)
   class Meta:
    db_table = 'product'
    managed = True
    verbose_name = 'p'
    verbose_name_plural = 'ps' 