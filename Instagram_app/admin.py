from django.contrib import admin
from . models import *

# Register your models here.
admin.site.register(Login)
admin.site.register(User)
admin.site.register(Post)
admin.site.register(Friends)
admin.site.register(Likes)
admin.site.register(Coment)

