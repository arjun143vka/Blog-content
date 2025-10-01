from django.shortcuts import render
from django.http import HttpResponse
from .models import Post
from django.http import Http404
from django.core.paginator import Paginator


def index(request):
    blog_title="Latest Post"
    #getting from data model
    all_posts=Post.objects.all()

    #paginate
    paginator=Paginator(all_posts,5)
    page_number=request.GET.get('page')
    page_obj=paginator.get_page(page_number)
    return render(request ,'index.html',{'blog_title':blog_title ,'page_obj':page_obj})

def detail(request,slug):
    #getting static data
    #post= next((item for item in posts  if item['id']==post_id),None)
    #getting dtat from model by post id

    try:
        post=Post.objects.get(slug=slug)
        related_posts =Post.objects.filter(category=post.category ).exclude(pk=post.id)
        

    except Post.DoesNotExist:
        raise Http404('Post Does not Exist!')
    return render(request,'detail.html',{'post':post,'related_posts':related_posts})

def contact_view(request):
    return render(request,'/contact.html')