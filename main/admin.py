from django.contrib import admin
from django.utils.safestring import mark_safe

from .models import Course, Student


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'duration')
    list_display_links = ('name', )




@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'address', 'course', 'image', 'phone', 'email', 'get_image')
    list_display_links = ('name',)
    list_filter = ('course', )
    list_editable = ('course',)
    search_fields = ('course__name', 'name')

    fieldsets = [
        (
            "Asosiy ma'lumotlar",
            {
                'fields': ['name', 'age', 'course', 'image']
            }
        ),
        (
            "Bog'lanish ma'lumotlar",
            {
                'fields': ['address', 'phone', 'email'],
                'classes': ['collapse']
            }
        )
    ]

    @admin.display(description='Rasmi')
    def get_image(self, student):
        if student.image:
            return mark_safe(f'<img src="{student.image.url}" width="100px" style="border-radius: 20px;">')
        else:
            return '-'
