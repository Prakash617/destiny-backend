from django.db import models

# Create your models here.

class Carousal(models.Model):
    title = models.CharField(max_length=9999,null=True,blank=True)
    link = models.URLField(null=True,blank=True)
    image = models.ImageField(upload_to='carousel_images/')
    link_text = models.CharField(max_length=999999,null=True,blank=True)

    def __str__(self):
        return self.title
    
class FaqsTopic(models.Model):
    title = models.CharField(max_length=99999)
    

    def __str__(self):
        return self.title

class Faqs(models.Model):
    topic = models.ForeignKey(FaqsTopic,on_delete=models.CASCADE,blank=True,null=True)
    question = models.CharField(max_length=99999)
    answer = models.TextField()

    def __str__(self):
        return self.question


class Menus(models.Model):
    name = models.CharField(max_length=9999)
    url = models.CharField(max_length=9999)

    def __str__(self):
        return self.name

class Careers(models.Model):
    title = models.CharField(max_length=9999)
    created_at = models.DateField(auto_now_add=True)
    description = models.TextField(null=True,blank=True)
    expire_at = models.DateTimeField(null=True,blank=True)
    image = models.ImageField(upload_to='careers_images/')
    quantity = models.IntegerField()

    def __str__(self):
        return self.title


class Newsletter(models.Model):
    email = models.EmailField()
    subscribed_at = models.DateTimeField(auto_now_add=True)
    opt_out = models.BooleanField(default=False)


    def __str__(self):
        return self.email


class TermsAndCondition(models.Model):
    name = models.CharField(max_length=99999,null=True,blank=True)
    html_content = models.TextField()

    def __str__(self):
        return self.name
    
class PrivacyPolicy(models.Model):
    name = models.CharField(max_length=99999,null=True,blank=True)
    html_content = models.TextField()

    def __str__(self):
        return self.name

