from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer
from django.db.models import Q, Case, When, IntegerField


@api_view(['GET'])
def search_products(request):
    query = request.GET.get('q', '')
    category = request.GET.get('category')
    min_price = request.GET.get('min')
    max_price = request.GET.get('max')
    page = int(request.GET.get('page', 1))  # 🔥 pagination

    # base queryset
    products = Product.objects.filter(is_available=True, stock__gt=0)

    # 🔍 SEARCH
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(category__icontains=query) |
            Q(brand__icontains=query)
        ).annotate(
            priority=Case(
                When(name__icontains=query, then=4),
                When(brand__icontains=query, then=3),
                When(category__icontains=query, then=2),
                When(description__icontains=query, then=1),
                default=0,
                output_field=IntegerField()
            )
        ).order_by('-priority', '-rating')

    # 🎯 CATEGORY FILTER
    if category:
        products = products.filter(category__iexact=category)

    # 💰 PRICE FILTER
    if min_price and max_price:
        products = products.filter(price__gte=min_price, price__lte=max_price)

    # 📄 PAGINATION LOGIC
    limit = 5   # number of items per page
    start = (page - 1) * limit
    end = start + limit

    total = products.count()  # total count (optional)

    products = products[start:end]

    serializer = ProductSerializer(products, many=True)

    return Response({
        "data": serializer.data,
        "total": total,
        "page": page,
        "has_more": end < total
    })