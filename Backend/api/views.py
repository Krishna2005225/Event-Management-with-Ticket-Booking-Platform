"""
Function-based REST API views for the Event Management Platform.
Modules: Users, Events, Venues, Bookings, Payments (CRUD each = 20 APIs).
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from bson import ObjectId
from datetime import datetime

from . import db


# ---------- helpers ----------

def _to_str_id(doc):
    """Convert Mongo _id to string for JSON-safe output."""
    if doc is None:
        return None
    doc = dict(doc)
    if "_id" in doc:
        doc["_id"] = str(doc["_id"])
    return doc


def _clean(doc):
    """Strip Mongo _id and return a plain dict."""
    if doc is None:
        return None
    doc = dict(doc)
    doc.pop("_id", None)
    return doc


def _find_by_id(collection, id_field, pk):
    try:
        pk_int = int(pk)
    except (TypeError, ValueError):
        return None
    return collection.find_one({id_field: pk_int})


# ====================================================================
# Module 1 - User Management
# ====================================================================

@api_view(["POST"])
def user_add(request):
    data = request.data
    required = ["full_name", "email", "phone", "city", "password"]
    if not all(k in data for k in required):
        return Response(
            {"error": "full_name, email, phone, city, password are required"},
            status=status.HTTP_400_BAD_REQUEST,
        )
    if db.users_col().find_one({"email": data["email"]}):
        return Response(
            {"error": "Email already registered"},
            status=status.HTTP_400_BAD_REQUEST,
        )
    doc = {
        "user_id": db.next_user_id(),
        "full_name": data["full_name"],
        "email": data["email"],
        "phone": data["phone"],
        "city": data["city"],
        "password": data["password"],
    }
    db.users_col().insert_one(doc)
    return Response(_clean(doc), status=status.HTTP_201_CREATED)


@api_view(["GET"])
def user_list(request):
    users = list(db.users_col().find())
    return Response([_clean(u) for u in users], status=status.HTTP_200_OK)


@api_view(["PUT"])
def user_update(request, pk):
    user = _find_by_id(db.users_col(), "user_id", pk)
    if not user:
        return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
    data = request.data
    update = {}
    for k in ["full_name", "email", "phone", "city", "password"]:
        if k in data:
            update[k] = data[k]
    if update:
        db.users_col().update_one({"user_id": user["user_id"]}, {"$set": update})
    updated = db.users_col().find_one({"user_id": user["user_id"]})
    return Response(_clean(updated), status=status.HTTP_200_OK)


@api_view(["DELETE"])
def user_delete(request, pk):
    user = _find_by_id(db.users_col(), "user_id", pk)
    if not user:
        return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
    db.users_col().delete_one({"user_id": user["user_id"]})
    return Response({"message": "User deleted"}, status=status.HTTP_200_OK)


@api_view(["POST"])
def user_login(request):
    data = request.data
    user = db.users_col().find_one({"email": data.get("email")})
    if not user or user.get("password") != data.get("password"):
        return Response(
            {"error": "Invalid email or password"},
            status=status.HTTP_401_UNAUTHORIZED,
        )
    return Response(_clean(user), status=status.HTTP_200_OK)


# ====================================================================
# Module 2 - Event Management
# ====================================================================

EVENT_CATEGORIES = [
    "Music Concert", "Workshop", "Conference", "Seminar",
    "Sports", "Cultural Event", "Comedy Show",
]


@api_view(["POST"])
def event_add(request):
    data = request.data
    required = ["event_name", "category", "organizer_name", "event_date",
               "event_time", "venue", "ticket_price", "available_tickets"]
    if not all(k in data for k in required):
        return Response(
            {"error": "Missing required event fields"},
            status=status.HTTP_400_BAD_REQUEST,
        )
    doc = {
        "event_id": db.next_event_id(),
        "event_name": data["event_name"],
        "category": data["category"],
        "organizer_name": data["organizer_name"],
        "event_date": data["event_date"],
        "event_time": data["event_time"],
        "venue": data["venue"],
        "ticket_price": int(data["ticket_price"]),
        "available_tickets": int(data["available_tickets"]),
        "description": data.get("description", ""),
        "image_url": data.get("image_url", ""),
    }
    db.events_col().insert_one(doc)
    return Response(_clean(doc), status=status.HTTP_201_CREATED)


@api_view(["GET"])
def event_list(request):
    category = request.GET.get("category")
    search = request.GET.get("search")
    query = {}
    if category and category != "All":
        query["category"] = category
    if search:
        query["event_name"] = {"$regex": search, "$options": "i"}
    events = list(db.events_col().find(query).sort("event_date", 1))
    return Response([_clean(e) for e in events], status=status.HTTP_200_OK)


@api_view(["GET"])
def event_detail(request, pk):
    event = _find_by_id(db.events_col(), "event_id", pk)
    if not event:
        return Response({"error": "Event not found"}, status=status.HTTP_404_NOT_FOUND)
    return Response(_clean(event), status=status.HTTP_200_OK)


@api_view(["PUT"])
def event_update(request, pk):
    event = _find_by_id(db.events_col(), "event_id", pk)
    if not event:
        return Response({"error": "Event not found"}, status=status.HTTP_404_NOT_FOUND)
    data = request.data
    update = {}
    for k in ["event_name", "category", "organizer_name", "event_date",
              "event_time", "venue", "ticket_price", "available_tickets",
              "description", "image_url"]:
        if k in data:
            update[k] = data[k]
    if update:
        db.events_col().update_one({"event_id": event["event_id"]}, {"$set": update})
    updated = db.events_col().find_one({"event_id": event["event_id"]})
    return Response(_clean(updated), status=status.HTTP_200_OK)


@api_view(["DELETE"])
def event_delete(request, pk):
    event = _find_by_id(db.events_col(), "event_id", pk)
    if not event:
        return Response({"error": "Event not found"}, status=status.HTTP_404_NOT_FOUND)
    db.events_col().delete_one({"event_id": event["event_id"]})
    return Response({"message": "Event deleted"}, status=status.HTTP_200_OK)


# ====================================================================
# Module 3 - Venue Management
# ====================================================================

@api_view(["POST"])
def venue_add(request):
    data = request.data
    required = ["venue_name", "location", "city", "capacity", "contact_person"]
    if not all(k in data for k in required):
        return Response(
            {"error": "Missing required venue fields"},
            status=status.HTTP_400_BAD_REQUEST,
        )
    doc = {
        "venue_id": db.next_venue_id(),
        "venue_name": data["venue_name"],
        "location": data["location"],
        "city": data["city"],
        "capacity": int(data["capacity"]),
        "contact_person": data["contact_person"],
    }
    db.venues_col().insert_one(doc)
    return Response(_clean(doc), status=status.HTTP_201_CREATED)


@api_view(["GET"])
def venue_list(request):
    venues = list(db.venues_col().find())
    return Response([_clean(v) for v in venues], status=status.HTTP_200_OK)


@api_view(["PUT"])
def venue_update(request, pk):
    venue = _find_by_id(db.venues_col(), "venue_id", pk)
    if not venue:
        return Response({"error": "Venue not found"}, status=status.HTTP_404_NOT_FOUND)
    data = request.data
    update = {}
    for k in ["venue_name", "location", "city", "capacity", "contact_person"]:
        if k in data:
            update[k] = data[k]
    if update:
        db.venues_col().update_one({"venue_id": venue["venue_id"]}, {"$set": update})
    updated = db.venues_col().find_one({"venue_id": venue["venue_id"]})
    return Response(_clean(updated), status=status.HTTP_200_OK)


@api_view(["DELETE"])
def venue_delete(request, pk):
    venue = _find_by_id(db.venues_col(), "venue_id", pk)
    if not venue:
        return Response({"error": "Venue not found"}, status=status.HTTP_404_NOT_FOUND)
    db.venues_col().delete_one({"venue_id": venue["venue_id"]})
    return Response({"message": "Venue deleted"}, status=status.HTTP_200_OK)


# ====================================================================
# Module 4 - Ticket Booking Management
# ====================================================================

@api_view(["POST"])
def booking_add(request):
    data = request.data
    required = ["user_name", "event_name", "number_of_tickets"]
    if not all(k in data for k in required):
        return Response(
            {"error": "user_name, event_name, number_of_tickets are required"},
            status=status.HTTP_400_BAD_REQUEST,
        )
    event = db.events_col().find_one({"event_name": data["event_name"]})
    if not event:
        return Response({"error": "Event not found"}, status=status.HTTP_404_NOT_FOUND)
    num = int(data["number_of_tickets"])
    if num > event.get("available_tickets", 0):
        return Response(
            {"error": "Not enough tickets available"},
            status=status.HTTP_400_BAD_REQUEST,
        )
    total = num * int(event.get("ticket_price", 0))
    doc = {
        "booking_id": db.next_booking_id(),
        "user_name": data["user_name"],
        "event_name": data["event_name"],
        "booking_date": data.get("booking_date", datetime.now().strftime("%Y-%m-%d")),
        "number_of_tickets": num,
        "total_amount": total,
        "booking_status": data.get("booking_status", "Confirmed"),
    }
    db.bookings_col().insert_one(doc)
    # decrement available tickets
    db.events_col().update_one(
        {"event_id": event["event_id"]},
        {"$inc": {"available_tickets": -num}},
    )
    return Response(_clean(doc), status=status.HTTP_201_CREATED)


@api_view(["GET"])
def booking_list(request):
    user = request.GET.get("user_name")
    query = {}
    if user:
        query["user_name"] = user
    bookings = list(db.bookings_col().find(query).sort("booking_date", -1))
    return Response([_clean(b) for b in bookings], status=status.HTTP_200_OK)


@api_view(["PUT"])
def booking_update(request, pk):
    booking = _find_by_id(db.bookings_col(), "booking_id", pk)
    if not booking:
        return Response({"error": "Booking not found"}, status=status.HTTP_404_NOT_FOUND)
    data = request.data
    update = {}
    for k in ["user_name", "event_name", "booking_date", "number_of_tickets",
              "total_amount", "booking_status"]:
        if k in data:
            update[k] = data[k]
    if update:
        db.bookings_col().update_one({"booking_id": booking["booking_id"]}, {"$set": update})
    updated = db.bookings_col().find_one({"booking_id": booking["booking_id"]})
    return Response(_clean(updated), status=status.HTTP_200_OK)


@api_view(["DELETE"])
def booking_delete(request, pk):
    booking = _find_by_id(db.bookings_col(), "booking_id", pk)
    if not booking:
        return Response({"error": "Booking not found"}, status=status.HTTP_404_NOT_FOUND)
    # restore tickets if cancelling a confirmed booking
    if booking.get("booking_status") == "Confirmed":
        db.events_col().update_one(
            {"event_name": booking.get("event_name")},
            {"$inc": {"available_tickets": int(booking.get("number_of_tickets", 0))}},
        )
    db.bookings_col().delete_one({"booking_id": booking["booking_id"]})
    return Response({"message": "Booking deleted"}, status=status.HTTP_200_OK)


# ====================================================================
# Module 5 - Payment Management
# ====================================================================

PAYMENT_METHODS = ["UPI", "Credit Card", "Debit Card", "Net Banking", "Wallet"]
PAYMENT_STATUSES = ["Success", "Pending", "Failed"]


@api_view(["POST"])
def payment_add(request):
    data = request.data
    required = ["booking_id", "user_name", "amount", "payment_method"]
    if not all(k in data for k in required):
        return Response(
            {"error": "booking_id, user_name, amount, payment_method are required"},
            status=status.HTTP_400_BAD_REQUEST,
        )
    import random
    doc = {
        "payment_id": db.next_payment_id(),
        "booking_id": int(data["booking_id"]),
        "user_name": data["user_name"],
        "amount": int(data["amount"]),
        "payment_method": data["payment_method"],
        "payment_status": data.get("payment_status", "Success"),
        "transaction_id": data.get(
            "transaction_id",
            "TXN" + str(random.randint(100000000, 999999999)),
        ),
        "payment_date": data.get("payment_date", datetime.now().strftime("%Y-%m-%d")),
    }
    db.payments_col().insert_one(doc)
    return Response(_clean(doc), status=status.HTTP_201_CREATED)


@api_view(["GET"])
def payment_list(request):
    user = request.GET.get("user_name")
    query = {}
    if user:
        query["user_name"] = user
    payments = list(db.payments_col().find(query).sort("payment_date", -1))
    return Response([_clean(p) for p in payments], status=status.HTTP_200_OK)


@api_view(["PUT"])
def payment_update(request, pk):
    payment = _find_by_id(db.payments_col(), "payment_id", pk)
    if not payment:
        return Response({"error": "Payment not found"}, status=status.HTTP_404_NOT_FOUND)
    data = request.data
    update = {}
    for k in ["booking_id", "user_name", "amount", "payment_method",
              "payment_status", "transaction_id", "payment_date"]:
        if k in data:
            update[k] = data[k]
    if update:
        db.payments_col().update_one({"payment_id": payment["payment_id"]}, {"$set": update})
    updated = db.payments_col().find_one({"payment_id": payment["payment_id"]})
    return Response(_clean(updated), status=status.HTTP_200_OK)


@api_view(["DELETE"])
def payment_delete(request, pk):
    payment = _find_by_id(db.payments_col(), "payment_id", pk)
    if not payment:
        return Response({"error": "Payment not found"}, status=status.HTTP_404_NOT_FOUND)
    db.payments_col().delete_one({"payment_id": payment["payment_id"]})
    return Response({"message": "Payment deleted"}, status=status.HTTP_200_OK)


# ====================================================================
# Dashboard aggregates
# ====================================================================

@api_view(["GET"])
def dashboard_user(request):
    user_name = request.GET.get("user_name")
    query = {"user_name": user_name} if user_name else {}
    bookings = list(db.bookings_col().find(query))
    payments = list(db.payments_col().find(query))
    today = datetime.now().strftime("%Y-%m-%d")
    upcoming = []
    for b in bookings:
        event = db.events_col().find_one({"event_name": b.get("event_name")})
        if event and event.get("event_date", "") >= today:
            upcoming.append(_clean(event))
    return Response(
        {
            "total_bookings": len(bookings),
            "upcoming_events": upcoming,
            "booking_history": [_clean(b) for b in bookings],
            "payment_history": [_clean(p) for p in payments],
        },
        status=status.HTTP_200_OK,
    )


@api_view(["GET"])
def dashboard_organizer(request):
    events = list(db.events_col().find())
    total_events = len(events)
    tickets_sold = 0
    revenue = 0
    for b in db.bookings_col().find({"booking_status": "Confirmed"}):
        tickets_sold += int(b.get("number_of_tickets", 0))
        revenue += int(b.get("total_amount", 0))
    today = datetime.now().strftime("%Y-%m-%d")
    upcoming = [_clean(e) for e in events if e.get("event_date", "") >= today]
    return Response(
        {
            "total_events": total_events,
            "tickets_sold": tickets_sold,
            "revenue": revenue,
            "upcoming_events": upcoming,
        },
        status=status.HTTP_200_OK,
    )


@api_view(["GET"])
def dashboard_admin(request):
    return Response(
        {
            "users": [_clean(u) for u in db.users_col().find()],
            "events": [_clean(e) for e in db.events_col().find()],
            "venues": [_clean(v) for v in db.venues_col().find()],
            "bookings": [_clean(b) for b in db.bookings_col().find()],
            "payments": [_clean(p) for p in db.payments_col().find()],
        },
        status=status.HTTP_200_OK,
    )


@api_view(["GET"])
def event_categories(request):
    return Response(EVENT_CATEGORIES, status=status.HTTP_200_OK)
