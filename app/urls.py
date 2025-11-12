from django.contrib import admin
from django.urls import path,include
from django.conf.urls.i18n import i18n_patterns
from .views import *

from django.urls import path
from . import views




app_name = 'app'

urlpatterns=[

    path('',Base),
    path('index/',Index),
    path('index1/',Index1),
    path('send1/',Send1),
    path('send2/',Send2),
    
]

