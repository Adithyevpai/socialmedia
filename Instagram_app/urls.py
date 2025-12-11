from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.login,name='login'),
    path('signup',views.signup,name='signup'),
    path('home',views.home,name='home'),
    path('addpost',views.addpost,name='addpost'),
    path('mypost',views.mypost,name='mypost'),
    path('postedit/<int:id>/',views.postedit,name='postedit'),
    path('postdlt/<int:id>/',views.postdlt,name='postdlt'),
    path('postview',views.postview,name='postview'),
    path('follow/<int:id>/',views.follow,name='follow'),
    path('otherusers',views.otherusers,name='otherusers'),
    path('frndreq',views.frndreq,name='frndreq'),
    path('followback/<int:id>/',views.followback,name='followback'),
    path('rejectreq/<int:id>/',views.rejectreq,name='rejectreq'),
    path('myfriends',views.myfriends,name='myfriends'),
    path('like/<int:id>/',views.like,name='like'),
    path('coment/<int:id>/',views.coment,name='coment'),
    path('undo/<int:id>/', views.undo, name='undo'),
    path('chat/<int:id>/', views.chat_page, name='chat'),


    
    

    
    
    
]
    