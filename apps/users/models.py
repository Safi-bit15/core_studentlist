from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser, PermissionsMixin
from django.utils.translation import gettext_lazy as _

# Create your models here.


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name



class UserManager(BaseUserManager):

    def _create_user(self, username, password, full_name, **extra_fields):

        if not username:
            raise ValueError("Users must have an username")
        
        if not full_name:
            raise ValueError("Users must have an fullname")
        
        user = self.model(
            username=username, 
            full_name=full_name,
            **extra_fields
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_user(self, username, password=None, full_name=None, **extra_fields):
        extra_fields.setdefault('is_admin', False)
        extra_fields.setdefault("is_superuser", False)
        extra_fields.setdefault("is_active", False)
        return self._create_user(username, password, full_name, **extra_fields)
    
    def create_superuser(self, username=None, password=None, full_name=None, **extra_fields):
        extra_fields.setdefault('is_admin', True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        if extra_fields.get("is_admin") is not True:
            raise ValueError("Superuser must have is_admin=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")
        return self._create_user(username, password, full_name, **extra_fields)
    
class User(AbstractBaseUser, PermissionsMixin):

    username = models.CharField(
        _("username"),
        max_length=150,
        unique=True,
        db_index=True,
        error_messages={
            "unique": _("A user with that username already exists."),
        },
    )
    mobile = models.CharField(max_length=20, unique=True, null=True, blank=True)
    email = models.EmailField(
        verbose_name="email address",
        max_length=255,
        unique=True,
        null=True,
        blank=True,
        error_messages={
            "unique": _("A user with that email already exists."),
        },
    )

    full_name = models.CharField(max_length=255)
    is_superuser = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)
    is_verified = models.BooleanField(default=True)
    is_active = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True, auto_now=False, editable=False)
    updated_at = models.DateTimeField(auto_now_add=False, auto_now=True, editable=False)

    objects = UserManager()

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = ["full_name"]

    def __str__(self):
        return self.username
    
    class Meta:
        indexes = [
            models.Index(fields=['username']),
        ]

    def has_perm(self, perm, obj=None):
        "Does the user have a specific permission?"
        # Simplest possible answer: Yes, always
        return True

    def has_module_perms(self, app_label):
        "Does the user have permissions to view the app `app_label`?"
        # Simplest possible answer: Yes, always
        return True

    @property
    def is_staff(self):
        "Is the user a member of staff?"
        # Simplest possible answer: All admins are staff
        return self.is_admin




from django.db import models

class UserProfile(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    phone = models.CharField(max_length=15, null=True, blank=True) 
    dob = models.DateField()
    gender = models.CharField(max_length=6, choices=GENDER_CHOICES)
    address = models.TextField()
    course_choices = [
        ('bsc', 'B.Sc'),
        ('bcom', 'B.Com'),
        ('ba', 'B.A'),
        ('btech', 'B.Tech'),
        ('mba', 'MBA'),
    ]
    course = models.CharField(max_length=10, choices=course_choices)
    agree_terms = models.BooleanField()

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email})"

    