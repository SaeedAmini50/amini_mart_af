from django.urls import path
from django.conf.urls import handler404
from aminimart.views import (index,
show_product,
base,indexAdmin,
errorpage,
edit_account_view,
not_find,
search_product)
  
app_name = 'aminimart'  


urlpatterns = [
    
    path('show_product/', show_product , name='show_product'),
      path('index', index , name='index'),
        path('base/', base , name='base'),
       path('search_product/', search_product , name='search_product'),
      path('errorpage/', errorpage , name='errorpage'),
       path('not_find/', not_find , name='not_find'),
         path('indexAdmin/', indexAdmin , name='indexAdmin'),
         
        

            path('<user_id>/profile/', edit_account_view , name='profile')

]

handler404 = 'aminimart.views.not_find'