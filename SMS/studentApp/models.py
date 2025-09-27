from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models.signals import post_save
from django.dispatch import receiver

# Create your models here.

class SessionYearModel(models.Model):
    id=models.AutoField(primary_key=True)
    sessionYearStart = models.DateField()
    sessionYearEnd = models.DateField()

class CustomUser(AbstractUser):
    userTypeData = (
        (1,"HOD"),
        (2,"Staffs"),
        (3,"Students"),
    )
    userType = models.CharField(default=1,max_length=10,choices=userTypeData)


class AdminHOD(models.Model):
    id=models.AutoField(primary_key=True)
    admin = models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    createdAt=models.DateTimeField(auto_now_add=True)
    updatedAt=models.DateTimeField(auto_now_add=True)
    objects=models.Manager()


class Staffs(models.Model):
    id=models.AutoField(primary_key=True)
    admin = models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    address=models.TextField()
    createdAt=models.DateTimeField(auto_now_add=True)
    updatedAt=models.DateTimeField(auto_now_add=True)

class Courses(models.Model):
    id = models.AutoField(primary_key=True)
    courseName = models.CharField(max_length=100)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now_add=True)
    objects=models.Manager()

class Subjects(models.Model):
    id=models.AutoField(primary_key=True)
    subjectName = models.CharField(max_length=100)
    courseId = models.ForeignKey(Courses,on_delete=models.CASCADE,default=1)
    staffId = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    createdAt=models.DateTimeField(auto_now_add=True)
    updatedAt=models.DateTimeField(auto_now_add=True)
    objects=models.Manager()

class Student(models.Model): 
    id=models.AutoField(primary_key=True)
    admin = models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    gender=models.CharField(max_length=100)
    profilePic=models.FileField(upload_to='images/',blank=True, null=True)
    address=models.TextField() 
    courseId = models.ForeignKey(Courses,on_delete=models.DO_NOTHING)
    sessionId = models.ForeignKey(SessionYearModel, on_delete=models.CASCADE)
    createdAt=models.DateTimeField(auto_now_add=True)
    updatedAt=models.DateTimeField(auto_now_add=True)
    objects=models.Manager()

class Attendance(models.Model):
    id=models.AutoField(primary_key=True)
    subjectId = models.ForeignKey(Subjects,on_delete=models.CASCADE)
    attendanceDate=models.DateField(auto_now_add=True)
    sessionId = models.ForeignKey(SessionYearModel,on_delete=models.CASCADE)
    createdAt=models.DateTimeField(auto_now_add=True)
    updatedAt=models.DateTimeField(auto_now_add=True)
    objects=models.Manager()

class AttendanceReport(models.Model):
    id=models.AutoField(primary_key=True)
    studentId = models.ForeignKey(Student,on_delete=models.DO_NOTHING)
    attendanceId = models.ForeignKey(Attendance,on_delete=models.CASCADE)
    status=models.BooleanField(default=False)
    createdAt=models.DateTimeField(auto_now_add=True)
    updatedAt=models.DateTimeField(auto_now_add=True)
    objects=models.Manager()


class LeaveReportStudent(models.Model):
    id=models.AutoField(primary_key=True)
    studentId = models.ForeignKey(Student,on_delete=models.CASCADE)
    leaveDate=models.DateTimeField(auto_now_add=True)
    leaveMessage=models.TextField()
    leaveStatus=models.IntegerField(default=0)
    createdAt=models.DateTimeField(auto_now_add=True)
    updatedAt=models.DateTimeField(auto_now_add=True)
    objects=models.Manager()

class LeaveReportStaff(models.Model):
    id=models.AutoField(primary_key=True)
    staffId = models.ForeignKey(Staffs,on_delete=models.CASCADE)
    leaveDate=models.DateTimeField(auto_now_add=True)
    leaveMessage=models.TextField()
    leaveStatus=models.IntegerField(default=0)
    createdAt=models.DateTimeField(auto_now_add=True)
    updatedAt=models.DateTimeField(auto_now_add=True)
    objects=models.Manager()

class FeedbackStudent(models.Model):
    id=models.AutoField(primary_key=True)
    studentId = models.ForeignKey(Student,on_delete=models.CASCADE)
    feedback=models.TextField()
    feedbackReply=models.TextField()
    createdAt=models.DateTimeField(auto_now_add=True)
    updatedAt=models.DateTimeField(auto_now_add=True)
    objects=models.Manager()

class FeedbackStaff(models.Model):
    id=models.AutoField(primary_key=True)
    staffId = models.ForeignKey(Staffs,on_delete=models.CASCADE)
    feedback=models.TextField()
    feedbackReply=models.TextField()
    createdAt=models.DateTimeField(auto_now_add=True)
    updatedAt=models.DateTimeField(auto_now_add=True)
    objects=models.Manager()

class NotificationStaff(models.Model):
    id=models.AutoField(primary_key=True)
    staffId = models.ForeignKey(Staffs,on_delete=models.CASCADE)
    message=models.TextField()
    createdAt=models.DateTimeField(auto_now_add=True)
    updatedAt=models.DateTimeField(auto_now_add=True)
    objects=models.Manager()

class NotificationStudent(models.Model):
    id=models.AutoField(primary_key=True)
    studentId = models.ForeignKey(Student,on_delete=models.CASCADE)
    message=models.TextField()
    createdAt=models.DateTimeField(auto_now_add=True)
    updatedAt=models.DateTimeField(auto_now_add=True)
    objects=models.Manager()


@receiver(post_save,sender=CustomUser)
def CreateUserProfile(sender,instance,created,**kwargs):
    if created:
        if instance.userType==1:
            AdminHOD.objects.create(admin=instance)
        if instance.userType == 2:
            Staffs.objects.create(admin=instance)
        if instance.userType == 3:
            Student.objects.create(admin=instance,address='rai',gender='male',profilePic='',courseId=Courses.objects.get(id=1),sessionId=SessionYearModel.objects.get(id=1))

@receiver(post_save,sender=CustomUser)
def SaveUserProfile(sender,instance,**kwargs):
    
    if instance.userType == 2:
        instance.staffs.save()
    if instance.userType == 3:
        instance.student.save()
    if instance.userType == 1:
        instance.adminhod.save()


