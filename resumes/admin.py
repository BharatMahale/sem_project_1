from django.contrib import admin
from .models import Resume, Experience, Education, Skill
class ExperienceInline(admin.TabularInline):
    model = Experience; extra = 0
class EducationInline(admin.TabularInline):
    model = Education; extra = 0
class SkillInline(admin.TabularInline):
    model = Skill; extra = 0
@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    inlines = [ExperienceInline, EducationInline, SkillInline]
