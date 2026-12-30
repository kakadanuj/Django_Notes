from django.db import models

# Day 13: a model with an ImageField (needs the Pillow library)


class Products(models.Model):
    image = models.ImageField(upload_to='products/', blank=True)
    product_name = models.CharField(max_length=100)
    price = models.IntegerField()
    quantity = models.IntegerField()

    def __str__(self):
        return self.product_name

    class Meta:
        db_table = 'Products'
        verbose_name_plural = 'Products'
