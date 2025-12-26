from django.shortcuts import render
from blog.models import Game, About, Product, Controller, Testimonial
# Create your views here.
def index(request):
    title='home'
    game=Game.objects.all()
    about=About.objects.all().first()
    product=Product.objects.all()
    controller=Controller.objects.all().first()
    testimonial=Testimonial.objects.all().first()
    malumotlar={
        'title':title,
        'game':game,
        'about':about,
        'product':product,
        'controller':controller,
        'testimonial':testimonial
    }
    return render(request, 'index.html',context=malumotlar)
def about(request):
    title='about'
    about=About.objects.all().first()
    malumotlar={
        'title':title,
        'about':about
    }
    return render(request, 'about.html',context=malumotlar)
def contact(request):
    title='contact'
    product = Product.objects.all()
    malumotlar={
        'title':title,
        'product':product
    }
    return render(request, 'contact.html',context=malumotlar)
def product(request):
    title='product'
    product = Product.objects.all()
    malumotlar={
        'title':title,
        'product':product
    }
    return render(request, 'product.html',context=malumotlar)
def remot(request):
    title='remot'
    testimonial = Testimonial.objects.all().first()
    malumotlar={
        'title':title,
        'testimonial':testimonial
    }
    return render(request, 'remot.html',context=malumotlar)
def video(request):
    title='video'
    controller = Controller.objects.all().first()
    malumotlar = {
        'title': title,
        'controller': controller
    }
    return render(request, 'video.html',context=malumotlar)

def detail(request,id):
    title='detail'
    controller = Controller.objects.get(id=id)
    return render(request,'detail.html', context={'title':title,'c':controller})
