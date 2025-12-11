from django.http import HttpResponse
from django.shortcuts import render,redirect
from . models import *
from django.contrib import messages
from .models import Login, User , Chat
from django.db.models import Q

# Create your views here.

# def index(request):
#     return render (request,'index.html')

# login
def login(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        query1=Login.objects.filter(username=username,password=password).exists()
        if query1:
            query2=Login.objects.get(username=username,password=password)
            request.session["lid"]=query2.pk
            lid=request.session.get('lid')
            if query2.user_type=='user':
                u=User.objects.get(LOGIN=lid)
                request.session["user_id"]=u.pk
                return redirect('home')
        else:
            return HttpResponse(f"<script>alert('Username or password incorrect...!');window.location='/'</script>")


    return render(request, "login.html")

    # signup

def signup(request):
    if request.method=='POST':
         Name=request.POST['name']
         email=request.POST['email']
         phone=request.POST['phone']
         Username=request.POST['username']
         Password=request.POST['password']
         profile_pic = request.FILES.get('image')
         q0=Login.objects.create(username=Username,password=Password,user_type='user')
         q0.save()
         q3=User.objects.create(name=Name,email=email,phone=phone,LOGIN=q0,image=profile_pic)
         q3.save()
         return HttpResponse(f"<script>alert('Completed...!');window.location='/'</script>")

    return render(request,'signup.html')

# from .models import Login, User  # (or the actual user model name)

# def signup(request):
#     if request.method == 'POST':
#         Name = request.POST['name']
#         email = request.POST['email']
#         phone = request.POST['phone']
#         Username = request.POST['username']
#         Password = request.POST['password']

#         # 1️⃣ Create login table entry
#         q0 = Login.objects.create(
#             username=Username,
#             password=Password,
#             user_type='user'
#         )

#         # 2️⃣ Create user table entry (correct model)
#         User.objects.create(
#             LOGIN=q0,
#             name=Name,
#             email=email,
#             phone=phone
#         )

#         # 3️⃣ Redirect to login page
#         return redirect('login')  # or '/login'

#     return render(request, 'signup.html')


def home(request):
    
    q1=Post.objects.all()
    return render(request,'home.html',{'data':q1})
       
# POST

def addpost(request):
    if request.method=="POST":
        Image=request.FILES.get("image")
        descp=request.POST["description"]
        q1=Post.objects.create(image=Image,description=descp,User_id=request.session["user_id"])
        q1.save()
        return redirect('/home')
    return render (request,'addpost.html')
    
def mypost(request):
    q1=Post.objects.filter(User_id=request.session["user_id"])
    return render(request,'mypost.html',{'data':q1})



def postedit(request,id):
    q1=Post.objects.get(id=id)
    if request.method=='POST':
        Image=request.FILES.get("image")
        descp=request.POST["description"]
        if Image:
            q1.image=Image
            q1.save()
        
        q1.description=descp
        q1.save()
        return redirect('/mypost')
    return render(request,'postedit.html',{'q1':q1})

def postdlt(request,id):
    q1=Post.objects.get(id=id)
    q1.delete()
    return redirect('home')

def postview(request):
    q1=Post.objects.all(request,'home.html')
    
# def otherusers(request):
#     user_id=request.session['user_id']
#     data=User.objects.exclude(id=user_id)
#     return render(request,'userlist.html',{'data':data})

def otherusers(request):
    user_id = request.session['user_id']
    logged_user = User.objects.get(id=user_id)

    result = []
    all_users = User.objects.exclude(id=user_id)

    for user in all_users:
        try:
            friendship = Friends.objects.get(SENDER=logged_user, RECEIVER=user)
            user.status = friendship.status
        except Friends.DoesNotExist:
            user.status = "none"

        result.append(user)

    return render(request, 'userlist.html', {'data': result})


    
    
    
# def follow(request,id):
#     sender_id=request.session['user_id']
#     receiver_id=id
#     data=Friends.objects.filter(SENDER_id=sender_id,RECEIVER_id=receiver_id,status='pending')

#     if data:
#         # messages.error(request,"Request already send")
#         return HttpResponse(f"<script>alert('request already send...!');window.location='/otherusers'</script>")

           
#     else:
    
#         q1=Friends.objects.create(SENDER_id=sender_id,RECEIVER_id=receiver_id,status='pending')
#         q1.save()
#         return redirect('otherusers')


def follow(request, id):
    sender_id = request.session['user_id']

    # Check if request already exists
    existing = Friends.objects.filter(SENDER_id=sender_id, RECEIVER_id=id).first()

    if existing:
        if existing.status == "pending":
            return HttpResponse("<script>alert('Request already sent!');window.location='/otherusers'</script>")
        else:
            # Update status again (FOLLOW AGAIN)
            existing.status = "pending"
            existing.save()
            return redirect('otherusers')

    # New follow request
    Friends.objects.create(SENDER_id=sender_id, RECEIVER_id=id, status='pending')
    return redirect('otherusers')

def undo(request, id):
    sender_id = request.session['user_id']
    receiver_id = id

    Friends.objects.filter(
        SENDER_id=sender_id,
        RECEIVER_id=receiver_id,
        status='pending'
    ).delete()

    return redirect('otherusers')




def frndreq(request):
    user_id=request.session['user_id']
    data=Friends.objects.filter(RECEIVER_id=user_id,status='pending')
    return render(request,'frndsreq.html',{'data':data})

def followback(request,id):
    q1=Friends.objects.get(id=id)
    q1.status='friends'
    q1.save()
    return redirect('home')

def rejectreq(request,id):
    q1=Friends.objects.get(id=id)
    q1.status="rejected"
    q1.save()
    return redirect('home')



def myfriends(request):
    user_id=request.session['user_id']
    q1=Friends.objects.filter(
        Q(SENDER_id=user_id,status='friends') | Q(RECEIVER_id=user_id,status='friends')
    )
    
    friends_list = []
    for f in q1:
        if f.SENDER_id==user_id:
            friends_list.append(f.RECEIVER)
        else:
            friends_list.append(f.SENDER)
    return render(request,'myfriends.html',{'friends':friends_list})

def like(request,id):
    user_id=request.session['user_id']
    user=User.objects.get(id=user_id)
    post=Post.objects.get(id=id)
    q1=Likes.objects.filter(USER=user,POST=post)
    
    if q1.exists():
        q1.delete()
        return HttpResponse(f"<script>alert(' already liked...!');window.location='/mypost'</script>")
        
    else:
        Likes.objects.create(USER=user,POST=post)
        return HttpResponse(f"<script>alert(' liked...!');window.location='/mypost'</script>")
    
    
    
def coment(request,id):
    if request.method == "POST":
        user_id = request.session['user_id']
        user = User.objects.get(id=user_id)
        post = Post.objects.get(id=id)
        comment_text = request.POST.get('comment')
        
        q1=Coment.objects.create(USER=user,POST=post,COMMENT=comment_text)
        q1.save()
        return redirect('/home')
    data=Coment.objects.filter(POST=id)
    return render(request,'coment.html',{'data':data})


# from django.shortcuts import render, redirect
# from .models import User, Chat

def chat_page(request, id):
    sender_id = request.session['user_id']  # logged-in user
    receiver_id = id                       # person they are chatting with

    sender = User.objects.get(id=sender_id)
    receiver = User.objects.get(id=receiver_id)

    # Fetch chat messages between TWO users
    messages = Chat.objects.filter(
        SENDER_id__in=[sender_id, receiver_id],
        RECEIVER_id__in=[sender_id, receiver_id],
    ).order_by('date', 'time')

    # If user sends a message
    if request.method == "POST":
        msg = request.POST.get("message")

        if msg.strip() != "":
            Chat.objects.create(
                SENDER_id=sender_id,
                RECEIVER_id=receiver_id,
                message=msg
            )
        return redirect(f"/chat/{receiver_id}/")

    return render(request, 'chat.html', {
        'messages': messages,
        'sender': sender,
        'receiver': receiver,
    })

    
    
    
    
        
        
    
    
    
    
    
    
    
    
    



    
    
    
    
        
    
                    


