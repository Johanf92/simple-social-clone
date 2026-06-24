from django.contrib import admin
from . import models


class GroupMemberInline(admin.TabularInline):
    model = models.GroupMember
    extra = 0


@admin.register(models.Group)
class GroupAdmin(admin.ModelAdmin):
    inlines = [GroupMemberInline]
    list_display = ("name", "slug")


@admin.register(models.GroupMember)
class GroupMemberAdmin(admin.ModelAdmin):
    list_display = ("group", "user")
