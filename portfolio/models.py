from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Profile(models.Model):
    full_name = models.CharField('Naran kompletu', max_length=150)
    photo = models.ImageField('Fotografia perfil', upload_to='profile/', blank=True)
    title = models.CharField('Títulu / Profisaun', max_length=150)
    short_intro = models.CharField('Introdusaun badak', max_length=300)
    biography = models.TextField('Biografia')
    birth_date = models.DateField('Data moris', blank=True, null=True)
    birth_place = models.CharField('Fatin moris', max_length=100)
    email = models.EmailField('Email')
    phone = models.CharField('Telefone', max_length=30)
    about_me = models.TextField("Deskrisaun kona-ba an rasik")

    class Meta:
        verbose_name = 'Profile'
        verbose_name_plural = 'Profile'

    def __str__(self):
        return self.full_name


class Education(models.Model):
    institution = models.CharField('Naran instituisaun', max_length=150)
    level = models.CharField('Nivel edukasaun', max_length=100)
    start_year = models.PositiveIntegerField(
        'Tinan hahú',
        validators=[MinValueValidator(1950), MaxValueValidator(2100)])
    end_year = models.PositiveIntegerField(
        'Tinan remata', blank=True, null=True,
        validators=[MinValueValidator(1950), MaxValueValidator(2100)],
        help_text="Husik mamuk se sei estuda hela.")

    class Meta:
        ordering = ['-start_year']
        verbose_name = 'Education'
        verbose_name_plural = 'Education'

    def clean(self):
        if self.start_year and self.end_year and self.end_year < self.start_year:
            raise ValidationError("Tinan remata labele uluk liu tinan hahú.")

    def __str__(self):
        return f'{self.level} - {self.institution}'


class Skill(models.Model):
    name = models.CharField('Naran skill', max_length=60, unique=True)
    percentage = models.PositiveIntegerField(
        'Nivel (%)', default=50,
        validators=[MinValueValidator(0), MaxValueValidator(100)])

    class Meta:
        ordering = ['-percentage', 'name']

    def __str__(self):
        return self.name


class Project(models.Model):
    name = models.CharField('Naran projetu', max_length=150)
    description = models.TextField('Deskrisaun projetu')
    image = models.ImageField('Fotografia projetu', upload_to='projects/', blank=True)
    technologies = models.CharField(
        "Teknolojia ne'ebé uza", max_length=200,
        help_text='Ezemplu: Python, Django, MySQL')
    link = models.URLField('Link projetu', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def technology_list(self):
        return [t.strip() for t in self.technologies.split(',') if t.strip()]

    def __str__(self):
        return self.name


class Experience(models.Model):
    organization = models.CharField('Instituisaun / Empresa', max_length=150)
    position = models.CharField('Kargu servisu', max_length=120)
    start_date = models.DateField('Data hahú')
    end_date = models.DateField(
        'Data remata', blank=True, null=True,
        help_text="Husik mamuk se sei servisu hela.")
    description = models.TextField('Deskrisaun esperiénsia')

    class Meta:
        ordering = ['-start_date']
        verbose_name = 'Experience'
        verbose_name_plural = 'Experience'

    def clean(self):
        if self.start_date and self.end_date and self.end_date < self.start_date:
            raise ValidationError("Data remata labele uluk liu data hahú.")

    def __str__(self):
        return f'{self.position} - {self.organization}'


class ContactMessage(models.Model):
    name = models.CharField('Naran visitante', max_length=100)
    email = models.EmailField('Email visitante')
    subject = models.CharField('Assuntu', max_length=150)
    message = models.TextField('Mensajen', max_length=3000)
    is_read = models.BooleanField('Lee ona', default=False)
    created_at = models.DateTimeField('Data haruka', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact Message'
        verbose_name_plural = 'Contact Messages'

    def __str__(self):
        return f'{self.name}: {self.subject}'