from django.urls import path
from .views import home_page, category_list, detail_page

urlpatterns = [
    path('', home_page, name='home'),
    path('category/<int:pk>/', category_list, name='category'),
    path('product/<int:pk>/', detail_page, name='detail'),
]
