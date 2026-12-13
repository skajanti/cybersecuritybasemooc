from django.urls import path

from . import views

urlpatterns = [
    path('', views.defaultView, name='default'),
    path('<str:username>', views.indexView, name='index'),
    path('<str:username>/add/', views.addView, name='add'),
    path('<str:username>/delete/', views.deleteView, name='delete'),
]

# urlpatterns = [
#     path('', views.indexView, name='index'),
#     path('add/', views.addView, name='add'),
#     path('delete/', views.deleteView, name='delete'),
# ]