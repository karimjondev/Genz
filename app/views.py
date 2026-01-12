from django.shortcuts import render
from .import models 
# Create your views here.

def home(request):
    articles = models.Articles.objects.all()
    popular = models.Popular.objects.all()

    context = {
        "articles":articles,
        "popular":popular,
    }
    return render(request, "index.html", context=context)




def about(request):
    projects = models.MyProjects.objects.all()

    context = {
        "projects":projects
    }
    return render(request, "page-about.html", context=context)



def portfolio(request):
    project = models.Project.objects.all()
    testimonials = models.Testimonials.objects.all()

    context = {
        "project":project,
        "testimonials":testimonials,
    }

    return render(request, "page-portfolio-2.html", context=context)



def archive(request):
    technology = models.Technology.objects.all()

    context = {
        "technology":technology
    }
    return render(request, "blog-archive-4.html", context=context)



def sidebar(request, article_id):
    detail = models.Technology.objects.get(id=article_id)

    context = {
        "detail": detail
    }
    return render(request, "single-sidebar.html", context=context)



def contact(request):
    return render(request, "page-contact.html")

def login(request):
    return render(request, "page-login.html")

def signup(request):
    return render(request, "page-signup.html")


