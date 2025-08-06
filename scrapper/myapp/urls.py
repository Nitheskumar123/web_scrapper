from django.urls import path
from . import views
urlpatterns = [
    path('',views.scrap,name='scrap'),
    path('delete',views.delete,name='delete')
]
