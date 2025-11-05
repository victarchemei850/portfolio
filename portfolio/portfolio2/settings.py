# cyberport/settings.py (Partial updates)

INSTALLED_APPS = [
    # ... other default apps
    'core',  # 👈 Add your new application here
]

# ...

# Configure STATIC_URL and STATICFILES_DIRS to find your CSS and JS
import os # Ensure this is at the top of the file

STATIC_URL = '/static/'
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'core', 'static'), # This points to 'core/static/'
]

# Configure TEMPLATES to allow Django to find your HTML
TEMPLATES = [
    {
        # ...
        'APP_DIRS': True, # Keep this True
        # ...
    },
]