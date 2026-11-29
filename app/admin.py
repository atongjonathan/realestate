
from django.contrib import admin
from import_export import resources, fields
from import_export.admin import ImportExportModelAdmin

from .models import User, Listing, ListingImage


admin.site.site_header = "Popote Listings Administration"
admin.site.site_title = "Popote Listings Admin"
admin.site.index_title = "Welcome to Popote Listings Administration"


admin.site.register(User)


class ListingImageInline(admin.TabularInline):
    model = ListingImage
    extra = 1
    fields = ("image", "caption", "order")


class ListingResource(resources.ModelResource):
    price = fields.Field(attribute="price", column_name="price")
    deposit = fields.Field(attribute="deposit", column_name="deposit")
    estimated_roi_percent = fields.Field(
        attribute="estimated_roi_percent",
        column_name="estimated_roi_percent"
    )

    class Meta:
        model = Listing

        import_id_fields = ("title",)

        fields = (
            "title",
            "preview_description",
            "description",
            "location",
            "bedrooms",
            "bathrooms",
            "size_sqm",
            "property_type",
            "is_ready_unit",
            "is_offplan",
            "available_for_sale",
            "available_for_rent",
            "price",
            "deposit",
            "instalment_period_months",
            "estimated_roi_percent",
            "units",
            "towers",
            "amenities",
        )

        skip_unchanged = True
        report_skipped = True


@admin.register(Listing)
class ListingAdmin(ImportExportModelAdmin):
    resource_classes = [ListingResource]
    inlines = [ListingImageInline]
