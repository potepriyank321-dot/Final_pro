from django.contrib import admin
from django.urls import path,include


from .import views
urlpatterns = [
  path('',views.home),
  path('about',views.about),
  path('reg',views.register),
  path('formsave',views.formsave),
  path('viewdata',views.viewdata),
  path('delete/<int:id>',views.delete),
  path('edit/', views.edit),
  path('form_update/', views.form_update),
  path('login/', views.loginpage),
  path('logincheck/', views.logincheck),
  path('dashboard/',views.dashboard),
  path('logout',views.logout),
  path('add_cookie',views.add_cookie),
  path('view_cookie',views.view_cookie),
  path('file_upload/', views.file_upload, name='file_upload'),

  path('file_save/', views.file_save, name='file_save'),
  path('form/',views.form),
  path('chart/', views.chart, name='chart'),
  path('chart-data/', views.chart_data, name='chart_data'),
  path('test-gemini/', views.test_gemini, name='test_gemini'),
  path('image-analysis/', views.image_analysis, name='image_analysis'),
]   
