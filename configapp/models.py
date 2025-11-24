from django.db import models

class Category(models.Model):
    category_name = models.CharField(max_length=100)
    picture = models.ImageField(upload_to='categories/', blank=True, null=True)

    def __str__(self):
        return self.category_name


class Supplier(models.Model):
    company_name = models.CharField(max_length=150)
    contact_name = models.CharField(max_length=100)
    contact_title = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    region = models.CharField(max_length=100, blank=True, null=True)
    postal_code = models.CharField(max_length=20)
    country = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    fax = models.CharField(max_length=20, blank=True, null=True)
    homepage = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.company_name


class Product(models.Model):
    product_name = models.CharField(max_length=150)
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    quantity_per_unit = models.CharField(max_length=100)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    units_in_stock = models.IntegerField()
    units_on_order = models.IntegerField()
    reorder_level = models.IntegerField()
    discontinued = models.BooleanField(default=False)

    def __str__(self):
        return self.product_name
