from django.shortcuts import render,HttpResponse,redirect
from django.contrib.auth.decorators import login_required

# Create your views here.
import os
from dotenv import load_dotenv
from home.models import Blog
load_dotenv('.myname')
servername = os.getenv('servername') or "Undefined"

@login_required
def index(request):
    allBlog = Blog.objects.filter(user=request.user)
    return render(request, "blog.html", {'username': request.user.username, 'servername':servername, 'allBlog': allBlog})

@login_required
def insertBlog(request):
    data = request.POST
    content = data.get('blogtext')
    Blog.insertBlog(user=request.user, content=content)
    return redirect('home')

@login_required
def deleteBlog(request, bid):
    Blog.deleteBlog(bid)
    return redirect('home')


@login_required
def updateBlog(request, bid):
    data = request.POST
    content = data.get(f'blogvalue{bid}')
    Blog.updateBlog(blog=bid, content=content)
    return redirect('home')
