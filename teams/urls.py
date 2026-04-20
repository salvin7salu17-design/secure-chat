"""teams URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views
from django.conf.urls import url
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.first),
    path('index',views.index),
    path('register/',views.register),
    path('register/addregister',views.addregister),
    path('login/',views.login),
    path('logout/',views.logout),
    path('login/addlogin',views.addlogin),
    path('addlogin',views.addlogin),

    path('member',views.member),
    path('addmember',views.addmember),
    path('viewmembers',views.viewmembers),
    path('remove_member/<int:id>',views.remove_member),
    path('t_profile',views.t_profile),
    path('updatepro_t',views.updatepro_t),
    path('addteam_update',views.addteam_update),






    path('conference',views.conference),
    path('addconference',views.addconference),
    path('viewconference',views.viewconference),
    path('member_chat',views.member_chat),
    path('addchat_member',views.addchat_member),
    path('view_chats',views.view_chats),
    path('chat_team',views.chat_team,name='chat_team'),
    path('addchat_team',views.addchat_team,name='addchat_team'),

    path('sent_file/<int:id>',views.sent_file),
    path('sent_file/addfile',views.addfile),

    path('viewdocs',views.viewdocs),



    path('viewteams',views.viewteams),
    path('remove_team/<int:id>',views.remove_team),

    path('viewmemadmin',views.viewmemadmin),
    path('remove_mem/<int:id>',views.remove_mem),

 
    path('private_key_input_team/generate_public_key',views.generate_public_key),
    path('chat_team/generate_public_key',views.generate_public_key,name='generate_public_key'),
    path('generate_public_key',views.generate_public_key,name='generate_public_key'),


    path('private_key_input_team/<int:id>',views.private_key_input_team),
    path('private_key_input_mem',views.private_key_input_mem),
    path('private_key_input_team/private_key_input_team_',views.private_key_input_team_),
    path('private_key_input_mem_',views.private_key_input_mem_),









    











]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
