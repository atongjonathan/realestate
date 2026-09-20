from django.contrib import admin

from .models import User, Listing, ListingImage


admin.site.site_header = "Popote Listings Administration"
admin.site.site_title = "Popote Listings Admin"
admin.site.index_title = "Welcome to Popote Listings Administration"


admin.site.register(User)


class ListingImageInline(admin.TabularInline):
    model = ListingImage
    extra = 1
    fields = ("image", "caption", "order")


@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    inlines = [ListingImageInline]