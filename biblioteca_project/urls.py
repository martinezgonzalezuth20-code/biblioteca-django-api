from django.contrib import admin
from django.urls import path, include
from libros import web_views  # ← AGREGAR
from django.views.generic import TemplateView
from graphene_django.views import GraphQLView
from django.views.decorators.csrf import csrf_exempt


urlpatterns = [
    path('admin/', admin.site.urls),
    
    # URLs de la API
    path('api/', include('libros.api_urls')),
    
    # URLs de páginas web (para pruebas)
    path('', web_views.home, name='home'),
    path('oauth/login/', TemplateView.as_view(template_name='oauth_login.html'), name='oauth_login'),
    path('login/jwt/', web_views.jwt_login_page, name='jwt_login_page'),

    path('o/', include('oauth2_provider.urls', namespace='oauth2_provider')),

    path('graphql/', csrf_exempt(GraphQLView.as_view(graphiql=True))),
]