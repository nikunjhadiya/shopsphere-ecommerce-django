from django.db import models
# Create your models here.

class CategoryModel(models.Model):
    cname = models.CharField(max_length=50)
    cimage = models.ImageField(upload_to="category/",blank=True,null=True)
    is_delete = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
class ProductModel(models.Model):
    category = models.ForeignKey(CategoryModel,on_delete=models.CASCADE)
    pname = models.CharField(max_length=100)
    pdesc = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    is_available = models.BooleanField(default=0)
    pimage = models.ImageField(upload_to="products/",default="products/defaultshoping.jpg")
    is_delete = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
