from django.contrib import admin
from blog.models import Post, Tag, Comment


#admin.site.register(Post)
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'text', 'image', 'published_at', 'author')
    raw_id_fields = ('author', 'likes', 'tags')
#admin.site.register(Tag)
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('title',)
#admin.site.register(Comment)
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author', 'post', 'text', 'published_at')
    raw_id_fields = ('author', 'post')
