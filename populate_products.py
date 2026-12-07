
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "techzone.settings")
django.setup()

from store.models import Product

products = [
    # Smartphones
    ("Samsung Galaxy S25", "Smartphones", "Samsung 5G Smartphone", 79999),
    ("iPhone 16", "Smartphones", "Apple Smartphone", 69999),
    ("OnePlus 13", "Smartphones", "OnePlus Android Smartphone", 59999),
    ("Google Pixel 9", "Smartphones", "Google 5G Smartphone", 64999),
    ("Redmi Note 14", "Smartphones", "Redmi Smartphone", 18999),

    # Laptops
    ("HP Pavilion 15", "Laptops", "HP Performance Laptop", 54999),
    ("Dell Inspiron 15", "Laptops", "Dell Business Laptop", 52999),
    ("MacBook Air M4", "Laptops", "Apple MacBook", 99999),
    ("Lenovo IdeaPad Slim 5", "Laptops", "Lenovo Laptop", 62999),
    ("ASUS Vivobook 15", "Laptops", "ASUS Laptop", 47999),

    # Headphones
    ("Sony WH-1000XM5", "Headphones", "Sony Wireless Headphones", 24999),
    ("JBL Tune 770NC", "Headphones", "JBL Noise Cancelling Headphones", 6999),
    ("Boat Rockerz 550", "Headphones", "Boat Bluetooth Headphones", 1999),
    ("Bose QuietComfort", "Headphones", "Bose Wireless Headphones", 29999),
    ("Sennheiser HD 450BT", "Headphones", "Sennheiser Headphones", 8999),

    # Smart Watches
    ("Apple Watch Series 10", "Smart Watches", "Apple Smart Watch", 45999),
    ("Samsung Galaxy Watch 7", "Smart Watches", "Samsung Smart Watch", 29999),
    ("Noise ColorFit Pro 5", "Smart Watches", "Noise Smart Watch", 3999),
    ("Fire-Boltt Phoenix", "Smart Watches", "Fire-Boltt Smart Watch", 1999),
    ("Amazfit GTR 4", "Smart Watches", "Amazfit Smart Watch", 10999),
]

images = {
    "Samsung Galaxy S25": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500",
    "iPhone 16": "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=500",
    "OnePlus 13": "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=500",
    "Google Pixel 9": "https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?w=500",
    "Redmi Note 14": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500",

    "HP Pavilion 15": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500",
    "Dell Inspiron 15": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500",
    "MacBook Air M4": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500",
    "Lenovo IdeaPad Slim 5": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=500",
    "ASUS Vivobook 15": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500",

    "Sony WH-1000XM5": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500",
    "JBL Tune 770NC": "https://images.unsplash.com/photo-1546435770-a3e426bf472b?w=500",
    "Boat Rockerz 550": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500",
    "Bose QuietComfort": "https://images.unsplash.com/photo-1546435770-a3e426bf472b?w=500",
    "Sennheiser HD 450BT": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500",

    "Apple Watch Series 10": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500",
    "Samsung Galaxy Watch 7": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=500",
    "Noise ColorFit Pro 5": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500",
    "Fire-Boltt Phoenix": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=500",
    "Amazfit GTR 4": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500",
}

for name, category, description, price in products:
    Product.objects.update_or_create(
        name=name,
        defaults={
            "category": category,
            "description": description,
            "price": price,
            "image": images[name],
        }
    )

print("20 products successfully added or updated!")
