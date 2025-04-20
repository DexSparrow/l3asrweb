from django.urls import path,include, re_path
from home.views import home

urlpatterns = [
    path('', home.index,name="home"),
    path('blog/', home.insertBlog, name="blog"),
    re_path('deleteblog/(?P<bid>\d+)$', home.deleteBlog, name="deleteblog"),
    re_path('updateblog/(?P<bid>\d+)$', home.updateBlog, name="updateblog"),
]

