from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken import views as drf_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('blog.urls')),  # Blog API routes
    path('api-auth/', include('rest_framework.urls')),  # DRF login/logout
    path('api/token-auth/', drf_views.obtain_auth_token),  # Token auth endpoint
]
