from django.contrib import admin
from .models import Post, Comment
from .models import Story,ReaderStory

@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at')
    search_fields = ('title', 'author__username')
    list_filter = ('created_at',)

@admin.register(ReaderStory)
class ReaderStoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'image','created_at')  # adjust fields to match your model
    search_fields = ('title', 'user__username')
    list_filter = ('created_at',)


admin.site.register(Post)
admin.site.register(Comment)

# Register your models here.
