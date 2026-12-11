from django.db import models
from django_ckeditor_5.fields import CKEditor5Field


class Post(models.Model):

    CATEGORY_CHOICES = [
        ("Latest Jobs", "Latest Jobs"),
        ("Result", "Result"),
        ("Admit Card", "Admit Card"),
        ("Answer Key", "Answer Key"),
        ("Documents", "Documents"),
        ("Admission", "Admission"),
        ("10th/ITI Jobs", "10th/ITI Jobs"),
        ("Outsourcing Jobs", "Outsourcing Jobs"),
        ("Syllabus", "Syllabus"),
    ]

    # ==========================================================
    # Basic Information
    # ==========================================================

    title = models.CharField(
        max_length=255
    )

    slug = models.SlugField(
        unique=True
    )

    category = models.CharField(
        max_length=100,
        choices=CATEGORY_CHOICES
    )

    featured_image = models.ImageField(
        upload_to="post-images/",
        blank=True,
        null=True
    )

    short_description = CKEditor5Field(
    config_name="extends",
    blank=True
)
