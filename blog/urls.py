from django.urls import path
from . import views
from .views import *

urlpatterns = [
    path('', views.home, name='home'),  # Home page with all posts
    path('post/<int:pk>/', views.post_detail, name='post_detail'),

    # Auth-related
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),

    # Like and comment system
    path('post/<int:pk>/like/', views.like_post, name='like_post'),
    path('comment/<int:pk>/edit/', views.update_comment, name='update_comment'),
    path('comment/<int:pk>/delete/', views.delete_comment, name='delete_comment'),

    # Readers' stories
    path('share-story/', views.share_story, name='share_story'),
    path('reader-stories/', views.reader_stories, name='reader_stories'),

    # About page
    path('about/', views.about, name='about'),

    #update story
    path('story/<int:pk>/update/', views.update_story, name='update_story'),
    path('story/<int:pk>/delete/', views.delete_story, name='delete_story'),



    path('posts/', views.all_posts, name='all_posts'),

]



# from django.urls import path
# from . import views


# urlpatterns = [
#     path('', views.home, name='home'),
#     path('post/<int:pk>/', views.post_detail, name='post_detail'),
#     path('like/<int:pk>/', views.like_post, name='like_post'),
    
#     path('register/', views.register_user, name='register'),
#     path('login/', views.login_user, name='login'),
#     path('logout/', views.logout_user, name='logout'),
    
#     path('comment/delete/<int:pk>/', views.delete_comment, name='delete_comment'),
#     path('comment/update/<int:pk>/', views.update_comment, name='update_comment'),
    
#     path('share-story/', views.share_story, name='share_story'),
#     path('reader-stories/', views.reader_stories, name='reader_stories'),
    
#     path('about/', views.about, name='about'),
#     path('share-story/', views.share_story,name='share_story'),
#     path('reader-stories/',views.reader_stories,name='reader_stories'),
# ]