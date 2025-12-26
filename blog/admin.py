from django.contrib import admin
from .models import Game, About, Product, Controller, Testimonial, Services
# Register your models here.
admin.site.register(Game)
admin.site.register(About)
admin.site.register(Product)
admin.site.register(Services)
admin.site.register(Controller)
admin.site.register(Testimonial)


@admin.registr(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'text')
    search_fields = ('name',)
    list_filter = ('name',)
    prepopulated_fields = {"bosh":('name','text','price')}
    ordering = ('name',)