from django.db import models


class Customer(models.Model):
    class Type(models.TextChoices):
        STORE = 'store', 'فروشگاه'
        AGENCY = 'agency', 'نمایندگی'

    name = models.CharField(max_length=255, verbose_name='نام')
    type = models.CharField(max_length=10, choices=Type.choices, verbose_name='نوع مشتری')
    register_date = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ثبت نام')
    update_date = models.DateTimeField(auto_now=True, verbose_name='تاریخ بروزرسانی')
    is_active = models.BooleanField(default=False, verbose_name='فعال/غیرفعال')
    parent = models.ForeignKey('self', on_delete=models.PROTECT, null=True, blank=True, related_name='children',
                               verbose_name='مشتری والد')
