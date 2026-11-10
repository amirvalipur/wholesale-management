from django.db import models
from django.conf import settings
from apps.customers.models import Customer
from apps.catalog.models import Product
from django.core.validators import MinValueValidator


class Sale(models.Model):
    invoice_number = models.CharField(max_length=30, unique=True, verbose_name='شماره فاکتور')
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='sales',
                                   verbose_name='سازنده')
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT, related_name='sales', verbose_name='مشتری')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ فروش')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='تاریخ ویرایش')


class SaleItem(models.Model):
    sale = models.ForeignKey(Sale, on_delete=models.PROTECT, related_name='sale_items', verbose_name='فروش')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='sale_items', verbose_name='محصول')
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1)], verbose_name='تعداد')
    unit_price = models.DecimalField(max_digits=15, decimal_places=2, validators=[MinValueValidator(0)],
                                     verbose_name='قیمت واحد')

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(unit_price__gte=0),
                name='unit_price_non_negative'
            ),
            models.CheckConstraint(
                condition=models.Q(quantity__gte=1),
                name='sale_item_quantity_positive'
            )
        ]


class Return(models.Model):
    sale_item = models.ForeignKey(SaleItem, on_delete=models.PROTECT, related_name='returns',
                                  verbose_name='آیتم فروش')
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1)], verbose_name='تعداد')
    description = models.TextField(verbose_name='توضیحات')
    return_date = models.DateTimeField(verbose_name='تاریخ مرجوعی')

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(quantity__gte=1),
                name='return_quantity_positive'
            )
        ]
