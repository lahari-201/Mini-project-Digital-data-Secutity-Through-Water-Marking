from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView

from watermarking.views import login, registration, logout, search, postComment, likeOrDisLike, \
    addPost, getposts, deletepost, updateprofile, viewprofile, activate_account, getusers, deleteuser

urlpatterns = [

    path('admin/', admin.site.urls),

    path('',TemplateView.as_view(template_name = 'index.html'),name='login'),
    path('login/',TemplateView.as_view(template_name = 'index.html'),name='login'),
    path('loginaction/',login,name='loginaction'),

    path('registration/',TemplateView.as_view(template_name = 'registration.html'),name='registration'),
    path('regaction/',registration,name='regaction'),

    path('postaction/',addPost,name='post action'),
    path('postaction/',addPost,name='post action'),

    path('getposts/',getposts,name='posts'),
    path('search/',search,name='searchposts'),
    path('postcomment/',postComment,name='postcomment'),
    path('likedislike/',likeOrDisLike,name='likedislike'),
    path('deletepost/',deletepost,name='deletepost'),

    path('viewprofile/',viewprofile,name='transactions'),
    path('updateprofile/',updateprofile,name='transactions'),

    path('activate/',TemplateView.as_view(template_name = 'activate.html'),name='registration'),
    path('activateaction/',activate_account,name='regaction'),

    path('getusers/', getusers, name='regaction'),
    path('deleteuser/', deleteuser, name='regaction'),

    path('logout/',logout,name='logout'),
]
