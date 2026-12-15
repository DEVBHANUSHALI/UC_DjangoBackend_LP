import django_filters
from .models import Product

class ProductFilter(django_filters.FilterSet):
    #A FilterSet is a class that defines which filters are available and how they should work.

    min_price = django_filters.NumberFilter(
        #NumberFilter is used when we want to filter a field containing a numeric value.
        field_name = 'price',
        lookup_expr = 'gte'
    )

    max_price = django_filters.NumberFilter(
        field_name = 'price',
        lookup_expr = 'lte'
    )

    class Meta:
        model = Product
        fields = ['category', 'supplier', 'stock']