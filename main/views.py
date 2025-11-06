from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.views import View
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from main.models import Article


class RegisterView( View):
    def get(self, request):
        return render(request, 'register.html')

    def post(self, request):
        if request.POST.get('password') == request.POST.get('confirm_password'):
            users=User.objects.filter(username=request.POST.get('username'))
            if users.exists():
                return redirect('register')
            else:
                user=User.objects.create_user(
                    username=request.POST.get('username'),
                    password=request.POST.get('password')
                )
                login(request, user)
                return redirect('login')
        return redirect('register')

class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')

    def post(self, request):
        user = authenticate(
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )
        if user is not None:
            login(request, user)
            return redirect('articles')
        return redirect('login')

def Logout_view(request):
    logout(request)
    return redirect('login')

class IndexView( View):

    def get(self, request):
        articles=Article.objects.all()
        context={
            'articles':articles,
        }
        return render(request, 'index.html', context)

    def post(self, request):
        Article.objects.create(
            title=request.POST['title'],
            context=request.POST['context'],
            created_at=request.POST['created_at'],
            author = request.POST['author'],
            user=request.user
        )
        return redirect('articles')


class ArticlesdetailsView(View):
    def get(self, request, slug):
        articles=Article.objects.all()
        context={
            'articles':articles,

        }
        return render(request, 'detail-page.html', context)


class MyArticlesViews(LoginRequiredMixin,View):
    login_url ='login'
    def get(self, request):
        articles=Article.objects.filter(user=request.user)
        context={
            'articles':articles,

        }
        return  render(request, 'myarticles.html', context)
    def post(self, request):
        Article.objects.create(
            title=request.POST['title'],
            context=request.POST['context'],
            created_at=request.POST['created_at'],
            author=request.POST['author'],
            user=request.user
        )
        return redirect('myarticles')


class ArticleEditView(LoginRequiredMixin, View):
    login_url = 'login'
    def get(self, request, slug):
        article=get_object_or_404(Article, slug=slug,  user=request.user)
        context={
            'article':article,
        }
        return render(request, 'edit.html', context)
    def post(self, request, slug):
        article=get_object_or_404(Article, slug=slug, user=request.user)
        article.title=request.POST['title']
        article.author = request.POST['author']
        article.created_at = request.POST['created_at']
        article.context=request.POST['context']
        article.save()
        return redirect('home')

class ArticleDeleteView(LoginRequiredMixin, View):
    login_url = 'login'
    def get(self, request, slug):
        article= get_object_or_404(Article, slug=slug, user=request.user)
        context={
            'article':article,
        }
        return render(request, 'myarticles.html', context)

