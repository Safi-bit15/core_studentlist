from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.users'


class StudentAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'student_app'

    def ready(self):
        import users.signals
