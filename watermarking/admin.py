from django.contrib import admin

# Register your models here.
from watermarking.models import RegistrationModel, PostModel, CommentModel, LikeOrDisLikeModel

admin.site.register(RegistrationModel)
admin.site.register(PostModel)
admin.site.register(CommentModel)
admin.site.register(LikeOrDisLikeModel)