from django.urls import path
from myapp.views import index, IndexItem, add_item

app_name = 'myapp'

urlpatterns = [
    path('', index),
    path('hello/<int:my_id>/', IndexItem, name='detail'),
    path('additem/', add_item, name='add_item'),
]
