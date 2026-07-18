# EventHub — Event Management with Ticket Booking Platform

A full-stack event management and ticket booking platform built with Django REST APIs, MongoDB Atlas (PyMongo), and vanilla HTML/CSS/JavaScript.

---

## Project Structure

```
EventManagementSystem/
├── Backend/
│   ├── api/
│   │   ├── __init__.py          # AppConfig + sample data seed
│   │   ├── apps.py              # ApiConfig (seeds DB on startup)
│   │   ├── db.py                # MongoDB Atlas connection & collection helpers
│   │   └── views.py             # 20 CRUD APIs (function-based views)
│   ├── event_project/
│   │   ├── settings.py          # Django settings + MongoDB URI
│   │   └── urls.py              # All 30 URL routes
│   └── manage.py
│
└── Frontend/
    ├── index.html               # Home page (hero, categories, featured events)
    ├── login.html               # User login
    ├── register.html            # User registration
    ├── events.html              # Events listing with search & category filters
    ├── event_details.html       # Event details + reviews & ratings
    ├── booking.html             # Seat selection + ticket booking
    ├── payment.html             # Payment page + QR e-ticket
    ├── booking_history.html     # Upcoming / past bookings + e-ticket viewer
    ├── user_dashboard.html      # User stats, upcoming events, payment history
    ├── organizer_dashboard.html # Event management, revenue, ticket sales
    ├── admin_dashboard.html     # Full CRUD management for all modules
    ├── style.css                # Premium design system (responsive)
    └── script.js                # Fetch API helpers, auth, toasts, QR generator
```

---

## Technology Stack

| Layer | Technology |
|-------|-----------|
| Frontend | HTML5, CSS3, JavaScript ES6, Fetch API |
| Backend | Django 6.x, Django REST Framework, Function-Based Views |
| Database | MongoDB Atlas (PyMongo) |
| CORS | django-cors-headers |

---

## Setup & Running

### Backend

```bash
cd Backend

# Install dependencies
pip3 install --break-system-packages django djangorestframework django-cors-headers pymongo dnspython

# Run migrations (SQLite for Django admin)
python3 manage.py migrate

# Start Django development server
python3 manage.py runserver 0.0.0.0:8000
```

The first request seeds sample data automatically into MongoDB Atlas.

### Frontend

```bash
cd Frontend

# Serve with Python HTTP server
python3 -m http.server 5173
```

Open http://localhost:5173 in your browser.

---

## API Reference — 20 CRUD Endpoints

### Module 1 — User Management
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/users/add/` | Register user |
| GET | `/users/` | List all users |
| PUT | `/users/update/<id>/` | Update user |
| DELETE | `/users/delete/<id>/` | Delete user |
| POST | `/users/login/` | Login (email + password) |

### Module 2 — Event Management
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/events/add/` | Create event |
| GET | `/events/` | List events (supports ?search=&category= filters) |
| GET | `/events/<id>/` | Get event by ID |
| PUT | `/events/update/<id>/` | Update event |
| DELETE | `/events/delete/<id>/` | Delete event |
| GET | `/events/categories/` | List all 7 categories |

### Module 3 — Venue Management
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/venues/add/` | Add venue |
| GET | `/venues/` | List venues |
| PUT | `/venues/update/<id>/` | Update venue |
| DELETE | `/venues/delete/<id>/` | Delete venue |

### Module 4 — Ticket Booking Management
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/bookings/add/` | Book tickets (auto-decrements available tickets) |
| GET | `/bookings/` | List bookings (supports ?user_name= filter) |
| PUT | `/bookings/update/<id>/` | Update booking |
| DELETE | `/bookings/delete/<id>/` | Delete booking (restores tickets if Confirmed) |

### Module 5 — Payment Management
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/payments/add/` | Record payment (auto-generates transaction ID) |
| GET | `/payments/` | List payments (supports ?user_name= filter) |
| PUT | `/payments/update/<id>/` | Update payment |
| DELETE | `/payments/delete/<id>/` | Delete payment |

### Dashboard APIs
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/dashboard/user/` | User stats, upcoming events, history |
| GET | `/dashboard/organizer/` | Events, tickets sold, revenue |
| GET | `/dashboard/admin/` | All modules data |

---

## MongoDB Atlas — Database Design

**Database:** `event_management_db`

**Collections:**
- `users` — user_id, full_name, email, phone, city, password
- `events` — event_id, event_name, category, organizer_name, event_date, event_time, venue, ticket_price, available_tickets, description, image_url
- `venues` — venue_id, venue_name, location, city, capacity, contact_person
- `bookings` — booking_id, user_name, event_name, booking_date, number_of_tickets, total_amount, booking_status
- `payments` — payment_id, booking_id, user_name, amount, payment_method, payment_status, transaction_id, payment_date

---

## Sample Test Data

### User
```json
{"user_id": 101, "full_name": "Rahul Sharma", "email": "rahul@gmail.com", "phone": "9876543210", "city": "Hyderabad", "password": "rahul123"}
```

### Event
```json
{"event_id": 201, "event_name": "Tech Innovation Summit 2026", "category": "Conference", "organizer_name": "Tech Events Pvt Ltd", "event_date": "2026-09-15", "event_time": "10:00", "venue": "Bangalore International Convention Center", "ticket_price": 1500, "available_tickets": 500}
```

### Venue
```json
{"venue_id": 301, "venue_name": "Bangalore International Convention Center", "location": "Whitefield", "city": "Bangalore", "capacity": 1000, "contact_person": "Anil Kumar"}
```

### Booking
```json
{"booking_id": 401, "user_name": "Rahul Sharma", "event_name": "Tech Innovation Summit 2026", "booking_date": "2026-08-20", "number_of_tickets": 2, "total_amount": 3000, "booking_status": "Confirmed"}
```

### Payment
```json
{"payment_id": 501, "booking_id": 401, "user_name": "Rahul Sharma", "amount": 3000, "payment_method": "UPI", "payment_status": "Success", "transaction_id": "TXN987654321", "payment_date": "2026-08-20"}
```

---

## Frontend Pages

| Page | File | Features |
|------|------|----------|
| Home | index.html | Hero, search bar, category pills, featured events, how-it-works |
| Events | events.html | Grid layout, real-time search, category filter, event cards |
| Event Details | event_details.html | Full details, organizer info, venue, reviews & ratings (bonus) |
| Book Tickets | booking.html | Visual seat map, quantity selector, booking summary |
| Payment | payment.html | 5 payment methods, QR e-ticket generation (bonus) |
| Booking History | booking_history.html | Upcoming/past tabs, e-ticket viewer, cancel/delete |
| User Dashboard | user_dashboard.html | Stats, upcoming events grid, booking & payment tables |
| Organizer Dashboard | organizer_dashboard.html | Revenue stats, create/edit/delete events |
| Admin Dashboard | admin_dashboard.html | Full CRUD on all 5 modules |
| Login | login.html | Auth form with demo credentials |
| Register | register.html | Registration form |

---

## Bonus Features Implemented

| Feature | Implementation |
|---------|---------------|
| Event Search & Category Filters | Live text search + category pill filter on events page |
| Seat Selection Layout | Visual grid seat map (8 rows x 12 cols + aisle) with toggle selection |
| QR Code Ticket Generation | SVG-based QR with booking details embedded in e-ticket |
| Event Reviews & Ratings | Star rating input + stored reviews with average score display |

---

## Design Highlights

- Premium design system with 6 color ramps (primary, accent, success, warning, error, neutral)
- 8px consistent spacing system
- Responsive breakpoints at 960px, 720px, 480px
- Smooth hover transitions and micro-interactions on all cards
- Sticky navbar with blur backdrop on scroll
- Toast notifications for all user actions
- Skeleton loaders while fetching data
- Inter + Poppins Google Fonts

---

## Demo Credentials

```
Email: rahul@gmail.com
Password: rahul123
```
