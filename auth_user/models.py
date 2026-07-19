from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class userImage(models.Model):
    host = models.ForeignKey(User,on_delete=models.CASCADE)
    image=models.ImageField(upload_to='uploads/')
    uploaded_at=models.DateTimeField(auto_now_add=True) 

    def __str__(self):
        return self.host.username
    


