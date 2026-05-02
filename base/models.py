from django.db import models



class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True,verbose_name="yaratilgan vaqti")
    updated_at = models.DateTimeField(auto_now=True,verbose_name="yangilangan vaqti")
    
    class Meta:
        abstract = True