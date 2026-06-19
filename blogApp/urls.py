from django.urls import path
from .views import *

urlpatterns = [
    path('', homePage, name='home'),

    # auth
    path('signup/', SignupPage, name='signup'),
    path('login/', loginPage, name='login'),
    path('logout/', logoutPage, name='logout'),

    # profile
    path('profile/', profilePage, name='profile'),
    path('profile/update/', updateProfile, name='update_profile'),

    # category
    path('category/', categoryPage, name='category'),
    path('category/add/', add_categoryPage, name='add_category'),
    path('category/edit/<int:id>/', edit_categoryPage, name='edit_category'),
    path('category/delete/<int:id>/', deletCaegoryPage, name='delete_category'),

    # blog
    path('post/<int:id>/', blogPage, name='post'),
    path('post/add/', add_blogPage, name='add_blog'),
    path('post/edit/<int:id>/', edit_blogPage, name='edit_blog'),
    path('post/delete/<int:id>/', deleteblogPage, name='delete_blog'),

    #comment
    path('add_comment/<int:id>/', addcommnet, name='addcomment'),
    path('edit_comment/<int:id>/', edit_commentPage, name='edit_comment'),
    path('delete_comment/<int:id>/', delete_commentPage, name='delete_comment'),
]
