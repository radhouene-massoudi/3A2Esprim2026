from django.urls import path
from . import views
urlpatterns = [
    path('',views.fetchProducts,name='p'),
    path('detail/<int:idofproduct>',views.detailsporduct,name='details')

]