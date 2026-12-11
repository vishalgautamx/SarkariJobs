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
    content = CKEditor5Field(
    "Post Content",
    config_name="extends",
    blank=False,
    null=False
)

    # ==========================================================
    # Automation
    # ==========================================================

    source_name = models.CharField(
        max_length=100,
        blank=True
    )

    source_url = models.URLField(
        blank=True
    )

    is_automated = models.BooleanField(
        default=False
    )

    is_published = models.BooleanField(
        default=True
    )

    last_checked = models.DateTimeField(
        null=True,
        blank=True
    )

    # ==========================================================
    # System Dates
    # ==========================================================

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    # ==========================================================
    # String Representation
    # ==========================================================

    def __str__(self):
        return self.title


class DiscoverItem(models.Model):

    title = models.CharField(
        max_length=100
    )

    link = models.URLField(
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    order = models.PositiveIntegerField(
        default=0
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title

    class Meta:
        ordering = [
            "order",
            "-created_at"
        ]

        verbose_name = "Discover Item"

        verbose_name_plural = "Discover Items"
class PostFAQ(models.Model):
    post = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="faqs"
    )

    question = models.CharField(max_length=500)

    answer = CKEditor5Field(
        "Answer",
        config_name="extends",
        blank=True
    )

    order = models.PositiveIntegerField(default=0)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "-created_at"]
        verbose_name = "Post FAQ"
        verbose_name_plural = "Post FAQs"

    def __str__(self):
        return f"{self.post.title} - {self.question}"