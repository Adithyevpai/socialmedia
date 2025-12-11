from django.db import models

# Create your models here.

class Login(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    user_type=models.CharField(max_length=100)

    def __str__(self):
        return self.username

class User(models.Model):
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    image=models.ImageField(upload_to='profile pic',blank=True,null=True)

    def __str__(self):
        return self.name

class Post(models.Model):
    User=models.ForeignKey(User,on_delete=models.CASCADE)
    image=models.ImageField(upload_to='mypost')
    description=models.CharField(max_length=100)
    date=models.DateField(auto_now=True) 
    time=models.TimeField(auto_now=True)
    
    def __str__(self):
        return self.description
    
    
class Friends(models.Model):
    SENDER=models.ForeignKey(User,on_delete=models.CASCADE,related_name='sender')
    RECEIVER=models.ForeignKey(User,on_delete=models.CASCADE,related_name='receiver')
    status=models.CharField(max_length=100)
    date=models.DateField(auto_now=True) 
    time=models.TimeField(auto_now=True)
    
    def __str__(self):
        return self.status
    

class Likes(models.Model):
    USER=models.ForeignKey(User,on_delete=models.CASCADE,related_name='likes')
    POST=models.ForeignKey(Post,on_delete=models.CASCADE,related_name='likes')
    
    def __str__(self):
        return self.USER.name
    
class Coment(models.Model):
    USER=models.ForeignKey(User,on_delete=models.CASCADE,related_name='comment')
    POST=models.ForeignKey(Post,on_delete=models.CASCADE,related_name='comment')
    COMMENT=models.CharField(max_length=100)
    date=models.DateField(auto_now=True) 
    time=models.TimeField(auto_now=True)
  
    def __str__(self):
        return self.COMMENT
    
    
class Chat(models.Model):
    SENDER = models.ForeignKey(User, on_delete=models.CASCADE, related_name='chat_sender')
    RECEIVER = models.ForeignKey(User, on_delete=models.CASCADE, related_name='chat_receiver')
    message = models.TextField()
    date = models.DateField(auto_now=True)
    time = models.TimeField(auto_now=True)

    def __str__(self):
        return f"{self.SENDER.name} → {self.RECEIVER.name}"
    
    
    

