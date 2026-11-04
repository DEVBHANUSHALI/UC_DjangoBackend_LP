"""
URL configuration for shelftrack project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from inventory.views import category_products,supplier_products,signup,login,logout,user_products
from rest_framework.routers import DefaultRouter
from inventory.views import ProductViewSet

router = DefaultRouter()
router.register(r'products',ProductViewSet)



urlpatterns = [
    path('admin/', admin.site.urls),
    path('categories/<int:id>/products/',category_products),
    path('suppliers/<int:id>/products/',supplier_products),
    path('auth/signup/',signup),
    path('auth/login/',login),
    path('auth/logout/',logout),
    path('users/<int:id>/products/',user_products),
    path('api/', include(router.urls)),
]


