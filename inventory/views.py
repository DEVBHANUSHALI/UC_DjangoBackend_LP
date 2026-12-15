import json
from .models import Product,Category,Supplier
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from rest_framework import viewsets
from .serializers import ProductSerializer
from .permissions import ProductPermission
from rest_framework.authentication import TokenAuthentication
#TASK 5
from .filters import ProductFilter
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter
from rest_framework.decorators import action
from rest_framework.response import Response

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer #When handling Product API requests, use ProductSerializer to serialize and validate the data.
    permission_classes = [ProductPermission]
    authentication_classes = [TokenAuthentication]

    filterset_class = ProductFilter    
    #This tells DRF to use the filtering rules we created in filters.py.

    filter_backends = [DjangoFilterBackend, SearchFilter,OrderingFilter]
    search_fields = ['name', 'sku']
    ordering_fields = ['price', 'stock', 'name']
# - filter_backends: Tells DRF which filtering/searching tools to use.
# - DjangoFilterBackend: Handles our existing category, supplier and price filters.
# - SearchFilter: Handles text-based searching.
# - search_fields: Specifies which Product fields can be searched.
# - ordering_fields: Specifies which fields users are allowed to order by.


    @action(detail=False,methods =['get'],url_path='recently-added')
    def recently_added(self, request):
        products = Product.objects.all().order_by('-created_at')
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)


    @action(detail=False,methods=['get'],url_path = 'low-stock')
    def low_stock(self, request):
        products = Product.objects.filter(stock__lt=10)
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)






    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)    




















def category_products(request,id):
    products = Product.objects.filter(category_id=id)
    data = []
    for product in products:
        data.append({
            "id": product.id,
            "name": product.name,
            "price": product.price,
            "stock": product.stock
        })
    return JsonResponse(data, safe=False)


def supplier_products(request,id):
    products = Product.objects.filter(supplier_id=id)
    data = []
    for product in products:
        data.append({
            "id": product.id,
            "name": product.name,
            "price": product.price,
            "stock": product.stock
        })
    return JsonResponse(data, safe=False)


@csrf_exempt
def signup(request):

    if request.method != "POST":
        return JsonResponse({
            "message" : "Only POST method is allowed"
        },status = 405)

    try:
        body = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({
            "message" : "Invalid JSON"
        },status = 400)

    if "username" not in body or "password" not in body:
        return JsonResponse({
            "message" : "Username and Password is required"
        },status =400)
    
    username = body["username"]
    password = body["password"]

    if User.objects.filter(username = username).exists():
        return JsonResponse({
            "message" : "Username already exists"
        },status = 400)

    user = User.objects.create_user(
        username = username,
        password = password
    )

    token = Token.objects.create(user=user)

    return JsonResponse({
        "message": "User created successfully",
        "token" : token.key
    },status=201)

@csrf_exempt
def login(request):
    if request.method != "POST":
        return JsonResponse({
            "message" : "Only POST method is allowed"
        },status = 405)
    
    try:
        body = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({
            "message" : "Invalid JSON"
        },status = 400)
    
    if "username" not in body or "password" not in body:
        return JsonResponse({
            "message" : "Username and Password is required"
        },status =400)
        
    username = body["username"]
    password = body["password"]
    
    user = authenticate(
        username=username,
        password=password
    )

    if user is None:
        return JsonResponse({
            "message" : "Invalid username or password"
        },status = 401)

    token,created = Token.objects.get_or_create(user=user) #f this user already has a token, give me that token. Otherwise, create one."

    return JsonResponse({
        "message" : "Login successful",
        "token" : token.key
    })


@csrf_exempt
def logout(request):

    if request.method!="POST":
        return JsonResponse({
            "message" : "Only POST method is allowed"
        },status=405)

    auth_header = request.headers.get("Authorization")

    if not auth_header: #checks if auth_header is NULL 
        return JsonResponse({
            "message" : "Authorization Token is required"
        },status=401)

    if not auth_header.startswith("Token "):
        return JsonResponse({
            "message" : "Invalid authorization format"
        },status=401)

    token_key = auth_header.split(" ")[1] 
    #split(" ") gives ["Token", "xyzabc123"] 
    #split(" ")[1] gives "xyzabc123" so token_key = "xyzabc123"

    try:
        token = Token.objects.get(key=token_key)
    except Token.DoesNotExist:
        return JsonResponse({
            "message" : "Invalid Token"
        },status=401)

    token.delete()

    return JsonResponse({
        "message" : "Logout successful"
    })

def user_products(request, id):

    products = Product.objects.filter(created_by_id=id)

    data = []

    for product in products:
        data.append({
            "id": product.id,
            "name": product.name,
            "price": product.price,
            "stock": product.stock,
            "created_by": product.created_by.username
        })

    return JsonResponse(data, safe=False)