from django.db import models

   
class team_reg(models.Model):
    deptname=models.CharField(max_length=150)
    no_membrs=models.CharField(max_length=150)
    email=models.CharField(max_length=150)
    phone=models.CharField(max_length=150)
    password=models.CharField(max_length=150)


class member_reg(models.Model):
    name=models.CharField(max_length=150)
    dept_id=models.CharField(max_length=150)
    email=models.CharField(max_length=150)
    phone=models.CharField(max_length=150)
    password=models.CharField(max_length=150)
    address=models.CharField(max_length=150)



class video_conference(models.Model):
    subject=models.CharField(max_length=150)
    date=models.CharField(max_length=150)
    link=models.CharField(max_length=150)
    team_id=models.CharField(max_length=150)

    
class chats(models.Model):
    mem_id=models.CharField(max_length=150)
    team_id=models.CharField(max_length=150)
    mem_msg=models.BinaryField()
    team_msg=models.BinaryField()
    iv=models.BinaryField()


class files_tbl(models.Model):
    document_name=models.CharField(max_length=150)
    member_name=models.CharField(max_length=150)
    member_id=models.CharField(max_length=150)
    team_id=models.CharField(max_length=150)
    file=models.CharField(max_length=150)




class public_key_table(models.Model):
    member_id=models.CharField(max_length=150)
    team_id=models.CharField(max_length=150)
    prime=models.CharField(max_length=150)
    base=models.CharField(max_length=150)
    member_public_key=models.CharField(max_length=150)
    mem_team_public_key=models.CharField(max_length=150)