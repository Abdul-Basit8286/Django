
from django.urls import path
from emp_crud import views
urlpatterns = [
      path('',views.index,name='index'),
      path('about',views.about,name='about'),
      path('insert',views.insertData,name='insertData'),
      path('view',views.viewData,name='viewData'),
      path('update/<id>',views.updateData,name='updateData'),
      path('delete/<id>',views.deleteData,name='deleteData'),
      path('products/', views.products_page, name='products'),
]