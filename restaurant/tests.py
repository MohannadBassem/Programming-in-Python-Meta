from django.test import TestCase
from django.urls import reverse

from .models import Booking, Menu


class LittleLemonWebTests(TestCase):
    def setUp(self):
        self.item = Menu.objects.create(
            name='Greek salad',
            price=12,
            description='Fresh Mediterranean salad with olives and feta.',
        )

    def test_menu_str(self):
        self.assertEqual(str(self.item), 'Greek salad')

    def test_pages_render(self):
        for name in ('home', 'about', 'menu', 'book'):
            res = self.client.get(reverse(name))
            self.assertEqual(res.status_code, 200)

    def test_menu_item_404_when_missing(self):
        res = self.client.get(reverse('menu_item', args=[9999]))
        self.assertEqual(res.status_code, 404)

    def test_booking_validation_and_redirect(self):
        bad_res = self.client.post(
            reverse('book'),
            {'first_name': 'Sam', 'last_name': 'Lee', 'guest_number': 0, 'comment': ''},
        )
        self.assertEqual(bad_res.status_code, 200)
        self.assertEqual(Booking.objects.count(), 0)

        ok_res = self.client.post(
            reverse('book'),
            {'first_name': 'Sam', 'last_name': 'Lee', 'guest_number': 4, 'comment': 'Window seat'},
        )
        self.assertRedirects(ok_res, reverse('book'))
        self.assertEqual(Booking.objects.count(), 1)
