from django.urls import path
from myapp.views import index, IndexItem, add_item, update_item, delete_item

app_name = 'myapp'

urlpatterns = [
    path('', index, name='index'),
    path('hello/<int:my_id>/', IndexItem, name='detail'),
    path('additem/', add_item, name='add_item'),
    path('updateitem/<int:my_id>/', update_item, name='update_item'),
    path('deleteitem/<int:my_id>/', delete_item, name='delete_item'),
]
