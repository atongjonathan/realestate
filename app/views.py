from django.shortcuts import get_object_or_404, render
from django.db.models import Q
from app.models import Listing


menu_items = [
    {"name": "Home", "url_name": "index"},
    {"name": "About", "url_name": "about"},
    {"name": "Services", "url_name": "services"},
    {"name": "Properties", "url_name": "properties"},
    {"name": "Contact", "url_name": "contact"},
]


# Create your views here.
def index(request):
    listings = Listing.objects.prefetch_related("images").all()[:3]
    context = {
        "menu_items": menu_items,
        "page_title": "Discover Your Dream Home with Us",
        "page_subtitle": "Find the Perfect Property for Your Lifestyle",
        "hero_image": "https://websitedemos.net/real-estate-company-04/wp-content/uploads/sites/1484/2023/07/hero-bg.jpg",
        "title": "Home - Popote Listings",
        "listings": listings,
    }
    return render(request, "app/index.html", context)

def about(request):
    context = {
        "menu_items": menu_items,
        "page_title": "Discover Our Story and Expertise",
        "page_subtitle": "Learn more about our company and team",
        "hero_image": "https://websitedemos.net/real-estate-company-04/wp-content/uploads/sites/1484/2023/07/about-bg.jpg",
        "title": "About - Popote Listings"
    }
    return render(request, "app/about.html", context)

def services(request):

    context = {
        "menu_items": menu_items,
        "page_title": "Services",
        "page_subtitle": "We offer a wide Range of Services",
        "hero_image": "https://websitedemos.net/real-estate-company-04/wp-content/uploads/sites/1484/2023/07/services-bg.jpg",
        "title": "Services - Popote Listings"
    }
    return render(request, "app/services.html", context)

def properties(request):
    listings = Listing.objects.prefetch_related("images").all()
    context = {
        "menu_items": menu_items,
        "page_title": "Properties",
        "page_subtitle": "Looking to Buy, Sell, Rent, Invest or Manage?",
        "hero_image": "https://websitedemos.net/real-estate-company-04/wp-content/uploads/sites/1484/2023/07/properties-bg.jpg",
        "title": "Properties - Popote Listings",
        "listings": listings,
    }
    return render(request, "app/properties.html", context)

def contact(request):

    context = {
        "menu_items": menu_items,
        "page_title": "Contact Us",
        "page_subtitle": "We’re Just a Phone Call or Message Away",
        "hero_image": "https://websitedemos.net/real-estate-company-04/wp-content/uploads/sites/1484/2023/07/contact-us-bg.jpg",
        "title": "Contact - Popote Listings"
    }
    return render(request, "app/contact.html", context)


def find_properties(request):
 
    listings = Listing.objects.all()
    search = request.GET.get("search", "").strip()
    location = request.GET.get("location", "").strip()
    property_type = request.GET.get("property_type", "").strip()
    bedrooms = request.GET.get("bedrooms", "").strip()
    status = request.GET.get("status", "").strip()
    price_min = request.GET.get("price_min", "").strip()
    price_max = request.GET.get("price_max", "").strip()

    if search:
        listings = listings.filter(
            Q(title__icontains=search)
            | Q(location__icontains=search)
            | Q(preview_description__icontains=search)
            | Q(property_type__icontains=search)
        )

    if location:
        listings = listings.filter(location__icontains=location)

    if property_type:
        listings = listings.filter(property_type__iexact=property_type)

    if bedrooms:
        try:
            listings = listings.filter(bedrooms__gte=int(bedrooms))
        except ValueError:
            pass

    if status:
        status_filters = {
            "sale": "available_for_sale",
            "rent": "available_for_rent",
            "ready": "is_ready_unit",
            "offplan": "is_offplan",
        }

        field = status_filters.get(status)

        if field:
            listings = listings.filter(**{field: True})

    if price_min:
        try:
            listings = listings.filter(price__gte=float(price_min))
        except ValueError:
            pass

    if price_max:
        try:
            listings = listings.filter(price__lte=float(price_max))
        except ValueError:
            pass
    context = {
                "menu_items": menu_items,
                "page_title": "Find Your Property",
                "page_subtitle": "Search and Filter Through Our Listings",
                "hero_image": "https://websitedemos.net/real-estate-company-04/wp-content/uploads/sites/1484/2023/07/properties-bg.jpg",
                "title": "Find Properties - Popote Listings",
                "listings": listings,
            }  

    return render(request, "app/find_properties.html", context)


def listing_detail(request, pk):
    listing = get_object_or_404(
        Listing.objects.prefetch_related("images"),
        pk=pk,
    )

    gallery_images = []

    # Main image comes first
    if listing.main_image:
        gallery_images.append({
            "url": listing.main_image,
            "alt": listing.title,
        })

    # Then add the additional property images
    for image in listing.images.all()[1:]:
        if image.image:
            gallery_images.append({
                "url": image.image.url,
                "alt": image.caption or listing.title,
            })

    return render(
        request,
        "app/listing_detail.html",
        {
            "listing": listing,
            "gallery_images": gallery_images,
            "menu_items": menu_items,
            "title": f"{listing.title} - Popote Listings",
        },
    )