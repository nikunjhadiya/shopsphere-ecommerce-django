from django.db import models
from product.models import ProductModel
from django.contrib.auth.models import User

# Create your models here.
class CartModel(models.Model):
    product =models.ForeignKey(ProductModel,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1) 
    host = models.ForeignKey(User,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    @property
    def total_price(self):
        return self.product.price * self.quantity
    
    class Meta:
        unique_together = ['host','product']
        
        
    