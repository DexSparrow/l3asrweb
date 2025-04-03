from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# Create your views here.
import os
from dotenv import load_dotenv
load_dotenv('.myname')

@login_required
def index(request):
    servername = os.getenv('servername') or "Undefined"
    return render(request, "home.html", {'username': request.user.username, 'servername':servername,})
