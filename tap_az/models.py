from django.db import models
from django.contrib.auth.models import User


class SubCategory(models.Model):
    HOME_APPLIANCES_CATEGORY = [
        ("microwave",  "Microwave"),
        ("refrigerator",  "Refrigerator"),
        ("toaster",  "Toaster"),
        ("air_conditioner",  "Air Conditioner"),
        ("blender",  "Blender"),
        ("kettle",  "Kettle"),
        ("kitchen_stoves",  "Kitchen stoves"),
        ("dishwasher",  "Dishwasher"),
        ("fan",  "Fan"),
        ("vacuum_cleaner",  "Vacuum Cleaner")
    ]

    TABLEWARE_CATEGORY = [
        ("bread_and_butter",  "Bread and Butter"),
        ("cutlery",  "Cutlery"),
        ("dinner_plates",  "Dinner plates"),
        ("dessert_plates",  "Dessert Plates"),
        ("salad_plates",  "Salad Plates"),
        ("plates",  "Plates"),
        ("appetizer_plate",  "Appetizer Plate"),
        ("bowls",  "Bowls"),
        ("dessert_plate",  "Dessert Plate"),
        ("mug",  "Mug")
    ]

    COOKWARE_CATEGORY = [
        ("cast_iron_skillet",  "Cast iron skillet"),
        ("stock_pot",  "Stock Pot"),
        ("dutch_oven",  "Dutch Oven"),
        ("fry_pan",  "Fry Pan"),
        ("wok",  "Wok"),
        ("pressure_cooker",  "Pressure Cooker"),
        ("saute_pan",  "Saute Pan"),
        ("stainless_steel",  "Stainless steel"),
        ("aluminium_cookware",  "Aluminium Cookware"),
        ("pressure_cooker",  "Pressure Cooker")
    ]

    home_subcategory = models.CharField(max_length=50, choices=HOME_APPLIANCES_CATEGORY, default="microwave",  null=True, blank=True)
    tableware_subcategory = models.CharField(max_length=50, choices=TABLEWARE_CATEGORY, default="bread_and_butter",  null=True, blank=True)
    cookware_subcategory = models.CharField(max_length=50, choices=COOKWARE_CATEGORY, default="cast_iron_skillet",  null=True, blank=True)

    def __str__(self):
        return self.home_subcategory or self.tableware_subcategory or self.cookware_subcategory or "Ulnamed"

class Comment(models.Model):
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.comment 
    
class Location(models.Model):
    LOCATION = [
        ("agdam",  "Agdam"),
        ("astara",  "astara"),
        ("agdash",  "Agdash"),
        ("agsu",  "Agsu"),
        ("baku",  "Baku"),
        ("berde",  "Berde"),
        ("balaken",  "Balaken"),
        ("bilesuvar",  "Bilesuvar"),
        ("dashkesen",  "Dashkesen"),
        ("fuzuli",  "Fuzuli")
    ]

    location = models.CharField(max_length=30, choices=LOCATION, default="agsu",  null=True, blank=True)

    def __str__(self):
        return self.location
    
class Elan(models.Model):
    location = models.ForeignKey(Location, on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=100)
    description = models.TextField()
    is_active = models.BooleanField(default=False)
    is_vip = models.BooleanField(default=False)
    is_premium = models.BooleanField(default=False)
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE, null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE, null=True, blank=True)
    image = models.ImageField(upload_to="image",  null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    
