from django.http import HttpResponse, JsonResponse

from recipesapp.models import Recipe

from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import CreateAPIView
from rest_framework_simplejwt.views import TokenObtainPairView

from recipesapp.serializers import CustomTokenSerializer, RecipeSerializer, RegisterSerializer
import requests
from django.core.cache import cache
from django.conf import settings


def cache_data(url, params= None, headers= None, cache_key=None):
    if cache_key is None:
        cache_key = f"api_data:{url}:{params}:{headers}"
    data = cache.get(cache_key)
    if data:
        return data
    data = requests.get(url, params=params, headers=headers, timeout=10)
    cache.set(cache_key, data, timeout=600)
    return data

def comsumeapi(request, pk):
    url = 'http://api.openweathermap.org/geo/1.0/direct'
    params ={'q': pk, 'appid': settings.OWM_KEY}
    resp = cache_data(url, params=params)
    data = resp.json()
    url2 = 'https://api.openweathermap.org/data/2.5/weather'
    params2={'lat': data[0] ['lat'], 'lon': data[0]['lon'], 'units':'metric', 'appid': settings.OWM_KEY}
    resp2=cache_data(url2, params=params2)
    data2 = resp2.json()
    return JsonResponse(data2)

class RegisterView(CreateAPIView):
    serializer_class = RegisterSerializer

class LoginView(TokenObtainPairView):
    serializer_class = CustomTokenSerializer

class RecipeViewSet(ModelViewSet):
    queryset = Recipe.objects.all()
    serializer_class   = RecipeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Cada usuario solo ve sus propias recetas
        return Recipe.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        # Asigna automáticamente el usuario autenticado al crear
        serializer.save(user=self.request.user)
