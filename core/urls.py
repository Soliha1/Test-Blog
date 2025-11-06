"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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

from main.views import RegisterView, LoginView, Logout_view, IndexView, ArticlesdetailsView, MyArticlesViews, \
    ArticleEditView, ArticleDeleteView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', Logout_view, name='logout'),
    path('articles/', IndexView.as_view(), name='articles'),
    path('articles/<slug:slug>/', ArticlesdetailsView.as_view(), name='detail-page'),
    path('myarticles/', MyArticlesViews.as_view(), name='myarticles'),
    path('myarticles/<slug:slug>/edit/', ArticleEditView.as_view(), name='edit'),
    path('myarticles/<slug:slug>/delete/', ArticleDeleteView.as_view(), name='delete')



]
