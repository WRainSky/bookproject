
from django.conf import settings   
from django.db import models
from .consts import MAX_RATE

RATE_CHOICES = [(x, str(x)) for x in range(0, MAX_RATE + 1)]

CATEGORY = (('business','ビジネス'),('life','生活'),('other','その他'))

class SampleModel(models.Model):
    title = models.CharField(max_length=100)
    number = models.IntegerField()

class Book(models.Model):
    title = models.CharField(max_length=100)
    text = models.TextField()
    thumbnail = models.ImageField(null=True, blank=True)
    category = models.CharField(
            max_length=100,
            choices = CATEGORY
            )
    #user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,      # ← まず許可
        blank=True      # フォームでも許可したいなら
    )

            
class Review(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    text = models.TextField()
    rate = models.IntegerField(choices=RATE_CHOICES)
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    
    def __str__(self):
        return self.title
            
   # class Meta:
    #    verbose_name = 'Book Data'
            
   # def __str__(self):
    #   return self.title

# class Book('model's.)

# Create your models here.
