import json
from django.shortcuts import render
from django.http import HttpResponse, JsonResponse, HttpResponseRedirect
from django.views.decorators.csrf import csrf_exempt
from django.core import serializers
from .models import * 
from django.contrib import messages




def studentHome(request):
    student_Id = CustomUser.objects.get(id=request.user.id)
    studentObj = Student.objects.get(admin=student_Id)
    totalAtten = AttendanceReport.objects.filter(studentId=studentObj).count()
    present = AttendanceReport.objects.filter(studentId=studentObj,status=True).count()
    absent = AttendanceReport.objects.filter(studentId=studentObj,status=False).count()
    course = Courses.objects.filter(id=studentObj.courseId.id).count()
    subject = Subjects.objects.filter(courseId=course).count()
    presentPercentage = 0
    absentPercentage = 0
    if present > 0:
        presentPercentage = int((present / totalAtten) * 100 )
        absentPercentage = int((absent / totalAtten) * 100 )

    subjectName = []
    presenData = []
    absentData = []
    subjectData = Subjects.objects.filter(courseId=studentObj.courseId.id)
    for sub in subjectData:
        attencance = Attendance.objects.filter(subjectId=sub.id)
        attPresentCount = AttendanceReport.objects.filter(attendanceId__in=attencance,status=True, studentId=studentObj.id).count()
        attAbsentCount = AttendanceReport.objects.filter(attendanceId__in=attencance,status=False,studentId=studentObj.id).count()

        subjectName.append(sub.subjectName)
        presenData.append(attPresentCount)
        absentData.append(attAbsentCount)
    context = {
        'present':present,
        'present':present,
        'absent':absent,
        'totalAtten':totalAtten,
        'subject':subject,
        'presentPercentage':presentPercentage,
        'absentPercentage':absentPercentage,
        'subjectName':subjectName,
        'presenData':presenData,
        'absentData':absentData,
    }
    return render(request,'studentTemplates/base.html',context)

def studentProfile(request):
    customuser = CustomUser.objects.get(id=request.user.id)
    userObj = Student.objects.get(admin=customuser)
    context = {'userObj':userObj}

    if request.method == 'POST':
        firstName = request.POST.get('firstName')
        lastName = request.POST.get('lastName')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        address = request.POST.get('address')
        img = request.POST.get('img')
        
        adminObj = CustomUser.objects.get(id=request.user.id)
        adminObj.first_name=firstName
        adminObj.last_name=lastName
        adminObj.email=email
        adminObj.username=username
        if password !=None and password != '':
            adminObj.set_password(password)
        adminObj.save()
        studentObj = Student.objects.get(admin=adminObj.id)
        studentObj.address=address
        if img !=None and img !='':
            studentObj.profilePic=img
        studentObj.save()
        messages.success(request, "Successfully Updated Student")
        return HttpResponseRedirect('/studentProfile')
    return render(request, 'studentTemplates/studentProfile.html',context)


@csrf_exempt
def studentAttendaceView(request):
    student = Student.objects.get(admin=request.user.id)
    courseId = student.courseId
    subjectList = Subjects.objects.filter(courseId=courseId)
    context ={'subjectList':subjectList}
    if request.method == 'POST':
        subjectId = request.POST.get('subjectId')
        startDate = request.POST.get('startDate')
        endDate = request.POST.get('endDate')

        subjectObj = Subjects.objects.get(id=subjectId)
        userObj = CustomUser.objects.get(id=request.user.id)
        studObj = Student.objects.get(admin=userObj)
        
        attendanceObj = Attendance.objects.filter(attendanceDate__range=(startDate,endDate),subjectId=subjectObj)
        attendanceReport = AttendanceReport.objects.filter(attendanceId__in=attendanceObj,studentId=studObj)
        dataList = []
        for repo in attendanceReport:
            small = {'date': str(repo.attendanceId.attendanceDate),'status':repo.status}
            dataList.append(small)
        return JsonResponse(json.dumps(dataList),content_type='application/json',safe=False)
    return render(request, 'studentTemplates/studentAttendanceView.html',context)




# Applay for Student Leave
def studentLeave(request):
    leaveList = LeaveReportStudent.objects.filter(studentId=request.user.id)
    context = {'leaveList': leaveList}
    if request.method == 'POST':
        leaveDate = request.POST.get('leaveDate')
        leaveMsg = request.POST.get('leaveMsg')

        try:
            studentObj = Student.objects.get(id=request.user.id)
            leaveObj = LeaveReportStudent(studentId=studentObj,leaveDate=leaveDate,leaveMessage=leaveMsg,leaveStatus=0) 
            leaveObj.save()

            messages.success(request, "Successfully Applay Leave")
            return HttpResponseRedirect('/studentLeave')
        except:
            messages.success(request, "Fialed to Applay Leave")
            return HttpResponseRedirect('/studentLeave')
    return render(request, 'studentTemplates/studentLeave.html',context)


# Applay for Staff Feedback
def studentFeedback(request):
    feedbackList = FeedbackStudent.objects.all()
    context = {'feedbackList': feedbackList}
    if request.method == 'POST':
        msg = request.POST.get('msg')

        try:
            studentObj = Student.objects.get(id=request.user.id)
            feedbackObj = FeedbackStudent(studentId=studentObj,feedback=msg,feedbackReply='') 
            feedbackObj.save()

            messages.success(request, "Successfully Applay Leave")
            return HttpResponseRedirect('/studentFeedback')
        except:
            messages.success(request, "Fialed to Applay Leave")
            return HttpResponseRedirect('/studentFeedback')
    return render(request, 'studentTemplates/studentFeedback.html',context)