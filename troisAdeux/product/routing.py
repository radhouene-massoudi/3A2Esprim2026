from django.urls import path
from . import views
urlpatterns = [
    path('',views.fetchProducts,name='p'),
    path('add',views.addProduct,name='add'),
    path('update/<int:y>',views.updateProduct,name='details'),
    path('remove/<int:id>',views.removeProduct,name='remove'),
    path('detail/<int:idofproduct>',views.detailsporduct,name='details')

]