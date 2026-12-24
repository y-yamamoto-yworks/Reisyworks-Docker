"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2026 Yasuhiro Yamamoto
"""

import sys
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/6.1/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-v^8z#m!p_@t)k^4q=y7c!x$z(2w%9j-b6n3k5e0d~f>g<a+1*'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = ['*']


# Application definition

INSTALLED_APPS = [
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.humanize',
    'rest_framework',
    'django_filters',
    'corsheaders',
    'company',
    'master',
    'prop_db',
    'property',
    'search',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'property_api.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates']
        ,
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'property_api.wsgi.application'


# Database
# https://docs.djangoproject.com/en/6.1/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': 'prop_db',
        'USER': 'yworks',
        'PASSWORD': 'sXP_Rxk4w$',
        'HOST': 'db',
        'PORT': '5432',
    }
}


# CSRF settings
CSRF_TRUSTED_ORIGINS = [
    # 公開用
    # 'https://reisyworks-api.yworks.net',
    # 'http://reisyworks-api.yworks.net',

    # 開発用
    'http://localhost:8082',
    'http://127.0.0.1:8082',
]


# CORS
CORS_ALLOW_CREDENTIALS = True
CORS_ALLOWED_ORIGINS = [
    # 本番用
    # 'https://reisyworks-api.yworks.net',
    # 'http://reisyworks-api.yworks.net',

    # 開発用
    'http://localhost:8082',
    'http://127.0.0.1:8082',
]
CORS_PREFLIGHT_MAX_AGE = 60 * 30  # 許可時間30分


# Password validation
# https://docs.djangoproject.com/en/6.1/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/6.1/topics/i18n/

LANGUAGE_CODE = 'ja'

TIME_ZONE = 'Asia/Tokyo'

USE_I18N = True

USE_L10N = True

USE_TZ = True


# Humanize
NUMBER_GROUPING = 3


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/6.1/howto/static-files/

STATIC_URL = 'static/'
STATICFILES_DIRS = [
    BASE_DIR.joinpath('static'),
]


# Media files
MEDIA_ROOT = BASE_DIR.joinpath('media')
MEDIA_URL = '/media/'


# Email
# https://docs.djangoproject.com/en/6.1/topics/email/#topic-email-configuration

MAILERS = {
    'default': {
        'BACKEND': 'django.core.mail.backends.console.EmailBackend',
    },
}


# REST Framework
REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'common.pagination.ListApiPagination',
    'PAGE_SIZE': 20,
    'DEFAULT_FILTER_BACKENDS': ('django_filters.rest_framework.DjangoFilterBackend',),
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '120/minute',
    },
}
# REST Framework テスト実行時
if 'test' in sys.argv:
    REST_FRAMEWORK['DEFAULT_THROTTLE_CLASSES'] = []
    REST_FRAMEWORK['DEFAULT_THROTTLE_RATES'] = {}


# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
#  DEFAULT_AUTO_FIELD = 'django.db.models.AutoField'


# Font settings
WINDOWS_FONT_PATH = r"C:\WINDOWS\Fonts\MSGOTHIC.ttc"    # Windows系OS用のフォントパス
MAC_FONT_PATH = "/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc"  # Mac系OS用のフォントパス
UNIX_FONT_PATH = "/usr/share/fonts/ipa-gothic/ipag.ttf"   # Unix系OS用のフォントパス


# Application settings
BASE_URL = 'http://127.0.0.1:8000/'    # APIのベースURL
COMPANY_ID = 1      # 会社ID（会社マスタ参照用）
CACHE_FILE_URL = '/static/cache/'       # キャッシュファイルのURL
CACHE_FILE_DIR = BASE_DIR.joinpath('static', 'cache')      # キャッシュファイルのディレクトリ
ORIGINAL_FILE_DIR = BASE_DIR.joinpath('media', 'public')       # オリジナルファイルのディレクトリ
WATER_MARK_FONT_SIZE = 32   # キャッシュ画像の透かしのフォントサイズ
WATER_MARK_OPACITY = 64     # キャッシュ画像の透かしの不透明度
THUMBNAIL_IMAGE_SIZE = 240      # サムネイルキャッシュ画像の最大サイズ
SMALL_IMAGE_SIZE = 320      # 小キャッシュ画像の最大サイズ
MEDIUM_IMAGE_SIZE = 640     # 中キャッシュ画像の最大サイズ
LARGE_IMAGE_SIZE = 1280     # 大キャッシュ画像の最大サイズ

