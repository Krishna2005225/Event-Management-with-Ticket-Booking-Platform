"""
Database connection module for Event Management Platform.
Uses MongoDB Atlas via PyMongo. Collections are created lazily.
"""
import os
from pymongo import MongoClient
from django.conf import settings

try:
    from pymongo.server_api import ServerApi
except ImportError:  # older PyMongo versions
    ServerApi = None


_client = None
_db = None


def get_client():
    global _client
    if _client is None:
        client_kwargs = {"serverSelectionTimeoutMS": 30000}
        if ServerApi is not None:
            client_kwargs["server_api"] = ServerApi("1")

        _client = MongoClient(settings.MONGO_URI, **client_kwargs)
        try:
            _client.admin.command("ping")
        except Exception:
            # Allow the app to start even if the MongoDB server is temporarily unreachable.
            pass
    return _client


def get_db():
    """Return the configured MongoDB database handle."""
    global _db
    if _db is None:
        _db = get_client()[settings.MONGO_DB_NAME]
    return _db


# Collection helpers (one collection per module)
def users_col():
    return get_db()["users"]


def events_col():
    return get_db()["events"]


def venues_col():
    return get_db()["venues"]


def bookings_col():
    return get_db()["bookings"]


def payments_col():
    return get_db()["payments"]


def _next_id(collection, field):
    """Auto-increment helper. Returns the next integer id for `field`."""
    last = collection.find_one(sort=[(field, -1)])
    if last and field in last:
        return int(last[field]) + 1
    return 1


def next_user_id():
    return _next_id(users_col(), "user_id")


def next_event_id():
    return _next_id(events_col(), "event_id")


def next_venue_id():
    return _next_id(venues_col(), "venue_id")


def next_booking_id():
    return _next_id(bookings_col(), "booking_id")


def next_payment_id():
    return _next_id(payments_col(), "payment_id")


def seed_sample_data():
    """Insert the sample testing data if collections are empty."""
    if users_col().count_documents({}) == 0:
        users_col().insert_one(
            {
                "user_id": 101,
                "full_name": "Rahul Sharma",
                "email": "rahul@gmail.com",
                "phone": "9876543210",
                "city": "Hyderabad",
                "password": "rahul123",
            }
        )
    if venues_col().count_documents({}) == 0:
        venues_col().insert_one(
            {
                "venue_id": 301,
                "venue_name": "Bangalore International Convention Center",
                "location": "Whitefield",
                "city": "Bangalore",
                "capacity": 1000,
                "contact_person": "Anil Kumar",
            }
        )
    if events_col().count_documents({}) == 0:
        events_col().insert_one(
            {
                "event_id": 201,
                "event_name": "Tech Innovation Summit 2026",
                "category": "Conference",
                "organizer_name": "Tech Events Pvt Ltd",
                "event_date": "2026-09-15",
                "event_time": "10:00",
                "venue": "Bangalore International Convention Center",
                "ticket_price": 1500,
                "available_tickets": 500,
            }
        )
    if bookings_col().count_documents({}) == 0:
        bookings_col().insert_one(
            {
                "booking_id": 401,
                "user_name": "Rahul Sharma",
                "event_name": "Tech Innovation Summit 2026",
                "booking_date": "2026-08-20",
                "number_of_tickets": 2,
                "total_amount": 3000,
                "booking_status": "Confirmed",
            }
        )
    if payments_col().count_documents({}) == 0:
        payments_col().insert_one(
            {
                "payment_id": 501,
                "booking_id": 401,
                "user_name": "Rahul Sharma",
                "amount": 3000,
                "payment_method": "UPI",
                "payment_status": "Success",
                "transaction_id": "TXN987654321",
                "payment_date": "2026-08-20",
            }
        )
