from django.db import models
from apps.catalog.models import Product
from apps.customers.models import Customer
from django.conf import settings
from django.core.validators import MinValueValidator


class Sample(models.Model):
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='samples', verbose_name='محصول')
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT, related_name='samples', verbose_name='مشتری')
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='samples',
                                   verbose_name='کاربر ایجاد کننده')
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1)], verbose_name='تعداد')
    send_date = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ارسال')

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(quantity__gte=1),
                name='sample_quantity_positive'
            )
        ]
