from pathlib import Path
from django.urls import reverse_lazy
from django.templatetags.static import static

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "django-insecure-x&)c3qnk3xj1pbm6qvn6jqt#4r4qk_lr3@e!%gb9%-i77xe+)m"

DEBUG = True

ALLOWED_HOSTS = []

SHARED_APPS = [
    "django_tenants",
    "tenants",
    "unfold",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
]

TENANT_APPS = [
    "main",
    "registration",
    "measurements",
    "workout_setup",
    "attendance",
    "memberships",
]

INSTALLED_APPS = SHARED_APPS + TENANT_APPS

MIDDLEWARE = [
    "django_tenants.middleware.main.TenantMainMiddleware",  # Must be first
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "gms_project.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "gms_project.wsgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django_tenants.postgresql_backend",
        "NAME": "gms_db",
        "USER": "otabek-abdiraimov",
        "PASSWORD": "1212",
        "HOST": "localhost",
        "PORT": "5432",
    }
}

DATABASE_ROUTERS = ("django_tenants.routers.TenantSyncRouter",)

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

LANGUAGE_CODE = "en-us"

TIME_ZONE = "Asia/Tashkent"

USE_I18N = True

USE_TZ = True

STATIC_URL = "/static/"
STATICFILES_DIRS = [
    BASE_DIR / "static",
]

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Multi-tenancy Configuration
TENANT_MODEL = "tenants.GymTenant"
TENANT_DOMAIN_MODEL = "tenants.GymDomain"

LOGOUT_REDIRECT_URL = "/"

# Django Unfold Configuration
UNFOLD = {
    "SITE_TITLE": "Gym Management System",
    "SITE_HEADER": "GMS Admin",
    "SITE_URL": "/",
    "SITE_ICON": {
        "light": lambda request: static("images/gms_logo.png"),
        "dark": lambda request: static("images/gms_logo.png"),
    },
    "SITE_LOGO": {
        "light": lambda request: static("images/gms_logo.png"),
        "dark": lambda request: static("images/gms_logo.png"),
    },
    "SITE_SYMBOL": "🏋️",
    "SHOW_HISTORY": True,
    "SHOW_VIEW_ON_SITE": True,
    "ENVIRONMENT": "Gym Management System",
    # "DASHBOARD_CALLBACK": "unfold.dashboard.dashboard_callback",
    "LOGIN": {
        "image": lambda request: static("images/gms_logo.png"),
        "redirect_after": lambda request: reverse_lazy("admin:index"),
    },
    "STYLES": [
        lambda request: static("css/unfold-custom.css"),
    ],
    "SCRIPTS": [
        lambda request: static("js/unfold-custom.js"),
    ],
    "COLORS": {
        "primary": {
            "50": "250 245 255",
            "100": "243 232 255",
            "200": "233 213 255",
            "300": "216 180 254",
            "400": "196 181 253",
            "500": "168 85 247",
            "600": "147 51 234",
            "700": "126 34 206",
            "800": "107 33 168",
            "900": "88 28 135",
            "950": "59 7 100",
        },
    },
    "EXTENSIONS": {
        "modeltranslation": {
            "flags": {
                "en": "🇺🇸",
                "uz": "🇺🇿",
                "ru": "🇷🇺",
            },
        },
    },
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": True,
        "navigation": [
            {
                "title": "Members",
                "separator": True,
                "items": [
                    {
                        "title": "All Members",
                        "icon": "person",
                        "link": lambda request: reverse_lazy(
                            "admin:registration_registers_changelist"
                        ),
                    },
                    {
                        "title": "Trainers",
                        "icon": "fitness_center",
                        "link": lambda request: reverse_lazy(
                            "admin:registration_trainers_changelist"
                        ),
                    },
                ],
            },
            {
                "title": "Memberships",
                "separator": True,
                "items": [
                    {
                        "title": "Plans",
                        "icon": "card_membership",
                        "link": lambda request: reverse_lazy(
                            "admin:memberships_plan_changelist"
                        ),
                    },
                    {
                        "title": "Payments",
                        "icon": "payment",
                        "link": lambda request: reverse_lazy(
                            "admin:memberships_payment_changelist"
                        ),
                    },
                ],
            },
        ],
    },
    "TABS": [
        {
            "models": [
                "registration.registers",
                "registration.trainers",
            ],
            "items": [
                {
                    "title": "Members",
                    "link": lambda request: reverse_lazy(
                        "admin:registration_registers_changelist"
                    ),
                },
                {
                    "title": "Trainers",
                    "link": lambda request: reverse_lazy(
                        "admin:registration_trainers_changelist"
                    ),
                },
            ],
        },
        {
            "models": [
                "memberships.plan",
                "memberships.payment",
            ],
            "items": [
                {
                    "title": "Plans",
                    "link": lambda request: reverse_lazy(
                        "admin:memberships_plan_changelist"
                    ),
                },
                {
                    "title": "Payments",
                    "link": lambda request: reverse_lazy(
                        "admin:memberships_payment_changelist"
                    ),
                },
            ],
        },
    ],
}
