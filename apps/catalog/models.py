from django.db import models
from django.core.validators import MinValueValidator


class Category(models.Model):
    name = models.CharField(max_length=50, verbose_name='دسته بندی')
    parent = models.ForeignKey('self', on_delete=models.PROTECT, null=True, blank=True, related_name='children',
                               verbose_name='دسته بندی والد')


class Product(models.Model):
    sku = models.CharField(max_length=30, unique=True, verbose_name='کد محصول')
    name = models.CharField(max_length=255, verbose_name='نام')
    image = models.ImageField(upload_to='products/', null=True, blank=True, verbose_name='تصویر')
    price = models.DecimalField(max_digits=15, decimal_places=2, validators=[MinValueValidator(0)], default=0,
                                verbose_name='قیمت')
    min_order_quantity = models.PositiveIntegerField(default=1, verbose_name='حداقل تعداد سفارش',
                                                     validators=[MinValueValidator(1)])
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='products', verbose_name='دسته بندی')

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gte=0),
                name='price_must_be_positive',
            ),
            models.CheckConstraint(
                condition=models.Q(min_order_quantity__gte=1),
                name='min_order_quantity_at_least',
            )
        ]


class Attribute(models.Model):
    name = models.CharField(max_length=255, unique=True, verbose_name='نام')


class ProductAttribute(models.Model):
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='product_attributes',
                                verbose_name='محصول')
    attribute = models.ForeignKey(Attribute, on_delete=models.PROTECT, related_name='product_attributes',
                                  verbose_name='ویژگی')
    value = models.CharField(max_length=255, verbose_name='مقدار')

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['product', 'attribute'],
                name='unique_attribute_per_product'
            )
        ]
