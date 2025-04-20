from django.db import models
from django.contrib.auth.models import User
class Blog(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    content = models.CharField(max_length=2000)

    @classmethod
    def insertBlog(cls, user, content):
        Blog.objects.create(content=content,user = user).save()

    @classmethod
    def deleteBlog(cls, blog):
        Blog.objects.get(id=blog).delete()

    @classmethod
    def updateBlog(cls, blog, content):
        Blog.objects.filter(id=blog).update(content=content)


    @classmethod
    def getAllBlogs(cls):
        return Blog.objects.all()
