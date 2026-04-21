from django.urls import include, path

from recipesapp import views

from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

router = DefaultRouter(trailing_slash=False)
router.register("recipes", views.RecipeViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/register', views.RegisterView.as_view(), name='register'),
    path('api/login', views.LoginView.as_view(), name='login'),
    path('api/refresh', TokenRefreshView.as_view(), name='refresh'),
    path('pokemon/<str:pk>', views.comsumeapi, name="pokemon")

]