from django.urls import path
from . import views

urlpatterns = [
    path('register_user/', views.register_user, name='register_user'),
    path('create_blog/', views.create_blog, name="create_blog"),
    path('blog_list', views.blog_list, name='blog_list'),
    path('update_blog/<int:pk>/', views.update_blog, name="update_blog"),
    path('delete_blog/<int:pk>/', views.delete_blog, name="delete_blog"),
    path('update_user/', views.update_user_profile, name="update_user"),
    path('blog/<slug:slug>/', views.blog_detail, name="blog_detail"),
    path('userInfo/<str:username>/', views.user_info, name="user_info"),
    path('getName', views.getName, name='getName'),
    path('word_scramble/', views.random_questions, name='word_scramble'),
    path('upd_data/<str:username>/', views.upd_data, name="upd_data")
]