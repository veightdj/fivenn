from django.core.management.base import BaseCommand
from catalog.models import Restaurant, Hall
from django.core.files.base import ContentFile
import requests
from io import BytesIO

class Command(BaseCommand):
    help = 'Populate Jurmala restaurants and cafes'

    def handle(self, *args, **options):
        jurmala_venues = [
            {
                'name': 'Balts Dzirnas',
                'address': 'Jomas iela 36, Jūrmala',
                'phone': '+371 22 334455',
                'description': 'Traditional Latvian restaurant with authentic cuisine and cozy atmosphere. Perfect for family gatherings and celebrations.',
            },
            {
                'name': 'Jūras Pērle',
                'address': 'Meridiana iela 7, Jūrmala',
                'phone': '+371 67 771001',
                'description': 'Upscale seafood restaurant overlooking the Baltic Sea. Specializes in fresh fish and premium cuisine with elegant ambiance.',
            },
            {
                'name': 'Dekorats Art Café',
                'address': 'Jomas iela 13, Jūrmala',
                'phone': '+371 67 772557',
                'description': 'Modern art café combining culinary excellence with creative design. Ideal for casual meetings and social events.',
            },
            {
                'name': 'Vēstis',
                'address': 'Mellužu iela 1, Jūrmala',
                'phone': '+371 67 773033',
                'description': 'Contemporary Latvian restaurant featuring seasonal dishes and traditional recipes. Elegant setting with attentive service.',
            },
            {
                'name': 'Aqua Luna',
                'address': 'Jūrmalas gatve 34, Jūrmala',
                'phone': '+371 67 775544',
                'description': 'Modern Mediterranean restaurant with beautiful terrace. Perfect for romantic dinners and special occasions by the sea.',
            },
            {
                'name': 'Kūleņi',
                'address': 'Jomas iela 23, Jūrmala',
                'phone': '+371 67 776655',
                'description': 'Casual café with warm atmosphere and homemade comfort food. Great for intimate gatherings and friends meetups.',
            },
            {
                'name': 'Lido Jūrmala',
                'address': 'Dubulti prospekts 2, Jūrmala',
                'phone': '+371 67 777788',
                'description': 'Family-friendly restaurant chain with diverse menu. Spacious interior perfect for corporate events and group bookings.',
            },
            {
                'name': 'Pūpolas Koks',
                'address': 'Pūpolu iela 2, Jūrmala',
                'phone': '+371 67 778899',
                'description': 'Charming garden restaurant with relaxed atmosphere. Ideal for outdoor celebrations and summer events.',
            },
        ]

        for venue_data in jurmala_venues:
            # Check if restaurant already exists
            if Restaurant.objects.filter(name=venue_data['name']).exists():
                self.stdout.write(f"Skipping {venue_data['name']} - already exists")
                continue

            # Create restaurant
            restaurant = Restaurant.objects.create(
                name=venue_data['name'],
                district='Jurmala',
                address=venue_data['address'],
                contact_phone=venue_data['phone'],
                description=venue_data['description'],
            )

            # Create halls for the restaurant
            halls_data = [
                {'title': 'Main Hall', 'capacity': 150, 'min_check': 50},
                {'title': 'Private Room', 'capacity': 50, 'min_check': 30},
                {'title': 'VIP Lounge', 'capacity': 20, 'min_check': 100},
            ]

            for hall in halls_data:
                Hall.objects.create(
                    restaurant=restaurant,
                    title=hall['title'],
                    capacity=hall['capacity'],
                    min_check=hall['min_check'],
                    is_available=True,
                )

            self.stdout.write(
                self.style.SUCCESS(f"Created {venue_data['name']} with halls")
            )

        self.stdout.write(
            self.style.SUCCESS("Successfully populated Jurmala restaurants!")
        )
