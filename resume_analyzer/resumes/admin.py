from django.contrib import admin
from .models import Member
from .models import Resume
from .models import ResumeResult

# Register your models here.

class MemberAdmin(admin.ModelAdmin):
    list_display = ('firstname', 'lastname')
admin.site.register(Member, MemberAdmin)
admin.site.register(Resume)
admin.site.register(ResumeResult)