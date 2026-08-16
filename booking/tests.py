from datetime import date

from django.test import TestCase
from django.contrib.auth.models import User
from booking.models import Booking, Room, RoomType

# Create your tests here.
class RoomTypeModelTest(TestCase):
    def setUp(self):
        self.room_type = RoomType.objects.create(
            name = 'RoomType1', description = 'RoomType1 description'
        )

    def test_room_type_creation(self):
        self.assertEqual(self.room_type.name, 'RoomType1')
        self.assertEqual(self.room_type.description, 'RoomType1 description')

    def test_room_type_str(self):
        self.assertEqual(str(self.room_type), 'RoomType1')

class RoomModelTest(TestCase):
    def setUp(self):
        self.room_type = RoomType.objects.create(
            name = 'RoomType1', description = 'RoomType1 description'
        )
        self.room = Room.objects.create(
            room_type = self.room_type,
            name = "Room1",
            description = "Room1 description",
            capacity = 3,
            price = 2000,
            is_available = True
        )

    def test_room_creation(self):
        self.assertEqual(self.room.name, "Room1")
        self.assertEqual(self.room.description, "Room1 description")
        self.assertEqual(self.room.capacity, 3)
        self.assertEqual(self.room.price, 2000)

    def test_room_relationship(self):
        self.assertEqual(self.room.room_type, self.room_type)
        self.assertIn(self.room, self.room_type.rooms.all())

    def test_room_str(self):
        self.assertEqual(str(self.room), 'Room1')

class BookingModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username = 'user1',
            password = 'qwerty',
        )

        self.room_type = RoomType.objects.create(
            name = 'RoomType1', description = 'RoomType1 description'
        )
        self.room = Room.objects.create(
            room_type = self.room_type,
            name = "Room1",
            description = "Room1 description",
            capacity = 3,
            price = 2000,
            is_available = True
        )

        self.booking = Booking.objects.create(
            room = self.room,
            user = self.user,
            start_date = date(2026, 8, 16),
            end_date = date(2026, 8, 23),
        )

    def test_booking_creation(self):
        self.assertEqual(self.booking.start_date, date(2026, 8, 16))
        self.assertEqual(self.booking.end_date, date(2026, 8, 23))

    def test_booking_relationship(self):
        self.assertEqual(self.booking.room, self.room)
        self.assertIn(self.booking, self.room.bookings.all())
        self.assertEqual(self.booking.user, self.user)
        self.assertIn(self.booking, self.user.bookings.all())