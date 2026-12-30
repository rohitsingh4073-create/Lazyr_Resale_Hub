from django.db import models

# Create your models here.



class Member(models.Model):
    username = models.CharField(max_length=100)

    def __str__(self):
        return self.username

    

class Item(models.Model):

    class Status(models.TextChoices):
        SOLD = 'SOLD', 'Sold'
        NOT_SOLD = 'NOT_SOLD', 'Not Sold'

    item_name = models.CharField('Object Name',max_length=100)
    seller_name = models.CharField(max_length=100)
    buyer_name = models.CharField(max_length=100, blank=True, null=True)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.NOT_SOLD
    )
    price = models.DecimalField(max_digits = 10, decimal_places=2)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add = True)
    image = models.ImageField(upload_to='listings/',blank=True, null=True)
    member = models.ForeignKey(
        Member,
        on_delete=models.CASCADE,
        related_name = 'items',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.item_name



