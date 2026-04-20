from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import redirect, get_object_or_404
# FILE UPLOAD AND VIEW
from  django.core.files.storage import FileSystemStorage
# SESSION
from django.conf import settings
from .models import *

import random
from Crypto.Cipher import AES
import os

def index(request):
    return render(request,'index.html')

def first(request):
    return render(request,'index.html')

def register(request):
    return render(request,'register.html')


def addregister(request):
    if request.method=="POST":
        name=request.POST.get('deptname')
        memb=request.POST.get('memb')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        password=request.POST.get('password')

        cus=team_reg(deptname=name,no_membrs=memb,email=email,phone=phone,password=password)
        cus.save()
        return render(request,'index.html', {'message1':'successfully Registered'})
    
def login(request):
    return render(request,'login.html')


def addlogin(request):
    email = request.POST.get('email')
    password = request.POST.get('password')
    if email == 'admin@gmail.com' and password =='admin':
        request.session['logintdetail'] = email
        request.session['admin'] = 'admin'
        return redirect(index)

    elif team_reg.objects.filter(email=email,password=password).exists():
        userdetails=team_reg.objects.get(email=request.POST['email'],password=password)
        if userdetails.password == request.POST['password']:
            request.session['tid'] = userdetails.id
            request.session['tname'] = userdetails.deptname
            return redirect(index)
        
    elif member_reg.objects.filter(email=email,password=password).exists():
        userdetails=member_reg.objects.get(email=request.POST['email'], password=password)
        if userdetails.password == request.POST['password']:
            request.session['mid'] = userdetails.id
            request.session['mname'] = userdetails.name
            request.session['m_team'] = userdetails.dept_id
            return redirect(index)  
    else:
        return render(request, 'login.html')
    

def logout(request):
    session_keys = list(request.session.keys())
    for key in session_keys:
        del request.session[key]
    return redirect(first)


def member(request):
    return render(request,'member_reg.html')

def addmember(request):
    if request.method=="POST":
        name=request.POST.get('deptname')
        dept_id=request.session['tid']
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        password=request.POST.get('password')
        address=request.POST.get('address')

        cus=member_reg(name=name,dept_id=dept_id,email=email,phone=phone,password=password,address=address)
        cus.save()
        return render(request,'index.html',{'message1':'successfully Registered'})
    
def viewmembers(request):
    tid=request.session['tid']
    users=member_reg.objects.filter(dept_id=tid)
    return render(request,'viewmembers.html',{'result':users})

def remove_member(request,id):
    member=member_reg.objects.get(id=id)
    member.delete()
    return redirect(viewmembers)


def t_profile(request):
    tid=request.session['tid']
    pro=team_reg.objects.get(id=tid)
    return render(request,'t_profile.html',{'result':pro})

def updatepro_t(request):
    tid=request.session['tid']
    pro=team_reg.objects.get(id=tid)
    return render(request,'t_profileupdate.html',{'result':pro})

def addteam_update(request):
    if request.method=="POST":
        tid=request.session['tid']
        name=request.POST.get('deptname')
        memb=request.POST.get('memb')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        password=request.POST.get('password')

        cus=team_reg(deptname=name,no_membrs=memb,email=email,phone=phone,password=password,id=tid)
        cus.save()
        return redirect(t_profile)





    

    




def conference(request):
    return render(request,'conference.html')


def addconference(request):
    if request.method=="POST":
        subject=request.POST.get('subject')
        link=request.POST.get('link')
        date=request.POST.get('date')

        team_id=request.session['tid']

        cus=video_conference(subject=subject,link=link,date=date,team_id=team_id)
        cus.save()
        return render(request,'index.html',{'message1':'successfully Added'})
    
def viewconference(request):
    users=video_conference.objects.filter(team_id=request.session['m_team'])
    return render(request,'viewconference.html',{'result':users})


def sent_file(request,id):
    users=member_reg.objects.get(id=id)
    return render(request,'sent_file.html',{'result':users})

def addfile(request):
    if request.method=="POST":
        mem_name=request.POST.get('mem_name')
        mem_id=request.POST.get('mem_id')
        document_name=request.POST.get('name')
        team_id=request.session['tid']
        image=request.FILES['userfile']
        fs=FileSystemStorage()
        file=fs.save(image.name,image)


        cus=files_tbl(member_name=mem_name,member_id=mem_id,document_name=document_name,team_id=team_id,file=file)
        cus.save()
        return render(request,'index.html', {'message1':'successfully Sent'})
    
def viewdocs(request):
    mem_id=request.session['mid']
    member=files_tbl.objects.filter(member_id=mem_id)
    return render(request,'viewdocs.html',{'result':member})



    



    


    #Admin

def viewteams(request):
    msg=team_reg.objects.all()
    return render(request,'viewteams.html',{'result':msg})

def remove_team(request,id):
    member=team_reg.objects.get(id=id)
    member.delete()
    return redirect(viewteams)

def viewmemadmin(request):
    msg=member_reg.objects.all()
    user3= team_reg.objects.all()
    for i in msg:
        for j in user3:
            if str(i.dept_id)==str(j.id):
               i.dept_id=j.deptname 
    return render(request,'viewmemadmin.html',{'result':msg})


def remove_mem(request,id):
    member=member_reg.objects.get(id=id)
    member.delete()
    return redirect(viewmemadmin)







 
#chat Section

#member chat



def member_chat(request):
    mem_id = request.session.get('mid', None)
    if mem_id is None:
        # Handle the case when the member is not logged in
        return redirect(login) 
    instance=public_key_table.objects.get(member_id=mem_id)

    """# Check if a public key exists for the team
    if public_key_table.objects.filter(member_id=mem_id).exists():
        instance=public_key_table.objects.get(member_id=mem_id)

        if instance.member_public_key != "":
            if instance.mem_team_public_key != "":"""
                # Public key exists, proceed to the member_chat.html page
    try:
        member = member_reg.objects.get(id=mem_id)
        team_id = member.dept_id
    except member_reg.DoesNotExist:
        team_id = None

    team_name = None
    if team_id is not None:
        try:
            team = team_reg.objects.get(id=team_id)
            team_name = team.deptname
        except team_reg.DoesNotExist:
            team_name = None

    cht = chats.objects.filter(mem_id=mem_id, team_id=team_id)
    try:
        shared_secret = calculate_shared_secret(int(request.session['mem_private_key']), int(instance.mem_team_public_key), int(instance.prime))
    except:
        return render(request,'end_to_end_encryption.html')
    dec_cht=[]
    for i in cht:
        if i.team_msg:
            try:
                decrypted_message = decrypt_message(shared_secret, i.team_msg, i.iv)
            except:
                return render(request,"Error_page.html")
            dec_cht.append({"mem_msg": "","team_msg": decrypted_message})
            print("decrypted team message:",decrypted_message)
        elif i.mem_msg:
            try:
                decrypted_message = decrypt_message(shared_secret, i.mem_msg, i.iv)
            except:
                 return render(request,'end_to_end_encryption.html')
            dec_cht.append({"mem_msg": decrypted_message,"team_msg": ""})
            print("decrypted team message:",decrypted_message)
        else:
            pass
    return render(request, 'member_chat.html', {'chat': dec_cht, 'team': team_name})
"""            else:
                return render(request, 'end_to_end_encryption.html')     
        elif instance.mem_team_public_key == "":
            return render(request, 'generate_key_page.html')
    else:
        return render(request, 'generate_key_page.html')"""
   


def generate_public_key(request):
    # Shared prime and base for Diffie-Hellman
    p = 23
    g = 5

    private_key = random.randint(1000, 9999)  # Choose a random value
    public_key = pow(g, private_key, p)
    try:
        mem_id = request.session.get('mid', None)
        mem_team = request.session.get('m_team', None)
        if public_key_table.objects.filter(member_id=mem_id).exists():
            insert=public_key_table.objects.get(member_id=mem_id,team_id=mem_team)
            insert.member_public_key=public_key
            insert.save()
        else:
            insert=public_key_table(member_id=mem_id,team_id=mem_team,prime=p,base=g,member_public_key=public_key)
            insert.save()
        print("PRIVATE KEY:",private_key)
        return render(request,'private_key.html',{'private_key':private_key})
    except:
        team_id = request.session.get('tid', None)
        m_id=request.session['m_id']
        if public_key_table.objects.filter(team_id=team_id,member_id=m_id).exists():
            insert=public_key_table.objects.get(member_id=m_id,team_id=team_id)
            insert.mem_team_public_key=public_key
            insert.save()
        else:
            insert=public_key_table(member_id=m_id,team_id=team_id,prime=p,base=g,mem_team_public_key=public_key)
            insert.save()
        print("PRIVATE KEY:",private_key)
        return render(request,'private_key.html',{'private_key':private_key})
    
    


def addchat_member(request):    
    if request.method == 'POST':
        mem_id = request.session['mid']
        message = request.POST.get('message')

        try:
            member = member_reg.objects.get(id=mem_id)
            team_id = member.dept_id
        except member_reg.DoesNotExist:
            team_id = None 
        instance=public_key_table.objects.get(team_id=team_id,member_id=mem_id)


        shared_secret = calculate_shared_secret(int(request.session['mem_private_key']), int(instance.mem_team_public_key), int(instance.prime))
        encrypted_message, iv = encrypt_message(shared_secret, message)

        ins = chats(mem_id=mem_id, mem_msg=encrypted_message,iv=iv,team_id=team_id) 
        ins.save()
   
        
        #ins = chats(mem_id=mem_id, mem_msg=message,team_id=team_id) 
        #ins.save()
                
    return redirect(member_chat)



#team chat

def view_chats(request):
    team_id=request.session['tid']
    member=member_reg.objects.filter(dept_id=team_id)
    return render(request,'viewchat.html',{'result':member})

def private_key_input_team(request,id):
    try:
        pvt_key=request.session['team_private_key']
        if request.session['m_id']==id:
            return redirect(chat_team)
        else:
            request.session['m_id']=id
            team_id=request.session['tid']
            if public_key_table.objects.filter(team_id=team_id,member_id=request.session['m_id']).exists():
                instance=public_key_table.objects.get(team_id=team_id,member_id=request.session['m_id'])

                if instance.mem_team_public_key != "":
                    if instance.member_public_key != "":
                        return render(request,'private_key_input_team.html')
                    else:
                        return render(request, 'end_to_end_encryption.html')
                elif instance.mem_team_public_key == "":
                    return render(request, 'generate_key_page.html')
            else:
                return render(request, 'generate_key_page.html')
    except:
        request.session['m_id']=id
        team_id=request.session['tid']
        if public_key_table.objects.filter(team_id=team_id,member_id=request.session['m_id']).exists():
            instance=public_key_table.objects.get(team_id=team_id,member_id=request.session['m_id'])

            if instance.mem_team_public_key != "":
                if instance.member_public_key != "":
                    return render(request,'private_key_input_team.html')
                else:
                    return render(request, 'end_to_end_encryption.html')
            elif instance.mem_team_public_key == "":
                return render(request, 'generate_key_page.html')
        else:
            return render(request, 'generate_key_page.html')

def private_key_input_team_(request):
    if request.method == "POST":
        private_key= request.POST.get('private_key')
        request.session['team_private_key']=private_key
        return redirect(chat_team)
    
def private_key_input_mem(request):
    try:
        pvt_key=request.session['mem_private_key']
        return redirect(member_chat)
    except:
        mem_id = request.session.get('mid', None)
        if mem_id is None:
            # Handle the case when the member is not logged in
            return redirect(login)
        print("mem_id:",mem_id)
        if public_key_table.objects.filter(member_id=mem_id).exists():
            print("flg")
            instance=public_key_table.objects.get(member_id=mem_id)

            if instance.member_public_key != "":
                if instance.mem_team_public_key != "":
                    return render(request,'private_key_input_mem.html')
                else:
                    return render(request, 'end_to_end_encryption.html')     
            else:
                return render(request, 'generate_key_page.html')
        else:
            return render(request, 'generate_key_page.html')

def private_key_input_mem_(request):
    if request.method == "POST":
        private_key= request.POST.get('private_key')
        request.session['mem_private_key']=private_key
        return redirect(member_chat)



def chat_team(request):
    team_id=request.session['tid']
    instance=public_key_table.objects.get(team_id=team_id,member_id=request.session['m_id'])
    """if public_key_table.objects.filter(team_id=team_id,member_id=request.session['m_id']).exists():
        instance=public_key_table.objects.get(team_id=team_id,member_id=request.session['m_id'])

        if instance.mem_team_public_key != "":
            if instance.member_public_key != "":"""
    mem_id = member_reg.objects.get(id=request.session['m_id'])    
    m_id=mem_id.id
    # print (s_id)
    m_name = mem_id.name
    cht = chats.objects.filter(mem_id=m_id, team_id=team_id)
    try:
        shared_secret = calculate_shared_secret(int(request.session['team_private_key']), int(instance.member_public_key), int(instance.prime))
    except:
        return render(request,'end_to_end_encryption.html')
    dec_cht=[]
    for i in cht:
        if i.team_msg:
            try:
                decrypted_message = decrypt_message(shared_secret, i.team_msg, i.iv)
            except:
                 return render(request,'Error_page.html')

            dec_cht.append({"mem_msg": "","team_msg": decrypted_message})
            print("decrypted team message:",decrypted_message)
        elif i.mem_msg:
            try:
                decrypted_message = decrypt_message(shared_secret, i.mem_msg, i.iv)
            except:
                 return render(request,'end_to_end_encryption.html')
            dec_cht.append({"mem_msg": decrypted_message,"team_msg": ""})
            print("decrypted team message:",decrypted_message)
        else:
            pass
        
    return render(request,'team_chat.html', {'chat': dec_cht,'stud':m_name,'student':m_id})

"""else:
                    return render(request, 'end_to_end_encryption.html')
        elif instance.mem_team_public_key == "":
            return render(request, 'generate_key_page.html')
    else:
        print("flg1")
        return render(request, 'generate_key_page.html')"""
    
def calculate_shared_secret(private_key, public_key, prime):
    # Calculate the shared secret key using the private and received public key
    shared_secret = pow(public_key, private_key, prime)
    return shared_secret

def encrypt_message(shared_secret, message):
    # Generate a random IV (Initialization Vector)
    iv = os.urandom(16)

    # AES encryption using the shared secret key
    cipher = AES.new(shared_secret.to_bytes(16, byteorder='big'), AES.MODE_CFB, iv)
    encrypted_message = cipher.encrypt(message.encode())
    return encrypted_message, iv

def decrypt_message(shared_secret, encrypted_message, iv):
    # AES decryption using the shared secret key and IV
    cipher = AES.new(shared_secret.to_bytes(16, byteorder='big'), AES.MODE_CFB, iv)
    decrypted_message = cipher.decrypt(encrypted_message).decode()
    return decrypted_message
    
def addchat_team(request):
    if request.method == 'POST':
        team_id=request.session['tid']
        message = request.POST.get('message')
        mem_id = request.POST.get('mem_id')
        instance=public_key_table.objects.get(team_id=team_id,member_id=mem_id)


        shared_secret = calculate_shared_secret(int(request.session['team_private_key']), int(instance.member_public_key), int(instance.prime))
        encrypted_message, iv = encrypt_message(shared_secret, message)

        ins = chats(mem_id=mem_id, team_msg=encrypted_message,iv=iv,team_id=team_id) 
        ins.save()

        return redirect(chat_team)
    
    # Handle other cases if needed
    return HttpResponse("Invalid request")