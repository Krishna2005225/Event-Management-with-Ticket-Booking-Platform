from django.apps import AppConfig


class ApiConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "api"

    def ready(self):
        # Seed sample data on startup (best effort - DB may be unreachable)
        try:
            from . import db
            db.seed_sample_data()
        except Exception as e:  # noqa: BLE001
            print(f"[api] Seed skipped: {e}")
