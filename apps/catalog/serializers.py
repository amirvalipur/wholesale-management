from django.db import transaction
from rest_framework import serializers
from .models import Product, Category, ProductAttribute


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'parent']
        read_only_fields = ['id']


class ProductAttributeReadSerializer(serializers.ModelSerializer):
    attribute = serializers.CharField(source='attribute.name', read_only=True)

    class Meta:
        model = ProductAttribute
        fields = ['attribute', 'value']


class ProductAttributeWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductAttribute
        fields = ['attribute', 'value']


class ProductWriteSerializer(serializers.ModelSerializer):
    product_attributes = ProductAttributeWriteSerializer(
        many=True,
        required=False
    )

    class Meta:
        model = Product
        fields = [
            'id',
            'sku',
            'name',
            'image',
            'price',
            'min_order_quantity',
            'category',
            'product_attributes',
        ]
        read_only_fields = ['id']

    def validate_product_attributes(self, value):
        attribute_ids = [item['attribute'].pk for item in value]

        if len(attribute_ids) != len(set(attribute_ids)):
            raise serializers.ValidationError(
                'هر ویژگی فقط یک‌بار می‌تواند برای محصول ثبت شود.'
            )

        return value

    @transaction.atomic
    def create(self, validated_data):
        product_attributes = validated_data.pop(
            'product_attributes', []
        )

        product = Product.objects.create(**validated_data)

        for item in product_attributes:
            ProductAttribute.objects.create(
                product=product,
                **item
            )

        return product

    @transaction.atomic
    def update(self, instance, validated_data):
        product_attributes = validated_data.pop(
            'product_attributes', None
        )

        instance = super().update(instance, validated_data)

        if product_attributes is not None:
            instance.product_attributes.all().delete()

            for item in product_attributes:
                ProductAttribute.objects.create(
                    product=instance,
                    **item
                )

        return instance


class ProductReadSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    product_attributes = ProductAttributeReadSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = [
            'id', 'sku', 'name', 'image', 'price', 'min_order_quantity', 'category', 'product_attributes',
        ]
        read_only_fields = ['id']
