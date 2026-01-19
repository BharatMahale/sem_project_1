from django.urls import path
from . import views
urlpatterns = [path('', views.create_resume, name='create_resume'), 
               path('preview/<int:pk>/', views.preview, name='preview'), 
               path('ai/suggest/', views.ai_suggest, name='ai_suggest'), 
               path('ai/rewrite/', views.ai_rewrite, name='ai_rewrite'),
]
