import json
from django.shortcuts import render
from django.http import HttpResponse, JsonResponse, HttpResponseRedirect
from django.views.decorators.csrf import csrf_exempt
from django.core import serializers
from .models import * 
from django.contrib import messages




def staffHome(request):
    subjects = Subjects.objects.filter(staffId=request.user.id)
    subjectsCount = subjects.count()
    courseIdList = []
    subjectList = []
    attendanceList = []
    for sub in subjects:
        course = Courses.objects.get(id=sub.courseId.id)
        attendanceCount = Attendance.objects.filter(subjectId=sub.id).count()
        subjectList.append(sub.subjectName)
        courseIdList.append(course)
        attendanceList.append(attendanceCount)

    finalCourse = []
    for coursId in courseIdList:
        if coursId not in finalCourse:
            finalCourse.append(coursId)

    studentCount = Student.objects.filter(courseId__in=finalCourse).count()
    attendanceCount = Attendance.objects.filter(subjectId__in=subjects).count()
    staff = Staffs.objects.get(admin=request.user.id)
    leaveCount = LeaveReportStaff.objects.filter(staffId=staff.id,leaveStatus=1).count()

    studentAttendance = Student.objects.filter(courseId__in=finalCourse)
    studentList = []
    studentListAttendancePresent = []
    studentListAttendanceAbsent = []
    for stuAtt in studentAttendance:
        studentPresent = AttendanceReport.objects.filter(status=True,studentId=stuAtt.id).count()
        studentAbsent = AttendanceReport.objects.filter(status=False,studentId=stuAtt.id).count()
        
        studentList.append(stuAtt.admin.username)
        studentListAttendancePresent.append(studentPresent)
        studentListAttendanceAbsent.append(studentAbsent)


   

    context = {
        'subjectsCount':subjectsCount,
        'finalCourse':finalCourse,
        'studentCount':studentCount,
        'attendanceCount':attendanceCount,
        'staff':staff,
        'leaveCount':leaveCount,
        'subjectList':subjectList,
        'attendanceList':attendanceList,
        'studentList':studentList,
        'studentListAttendancePresent':studentListAttendancePresent,
        'studentListAttendanceAbsent':studentListAttendanceAbsent,
    }
    return render(request,'staffTemplates/base.html',context)

def staffProfile(request):
    customuser = CustomUser.objects.get(id=request.user.id)
    userObj = Staffs.objects.get(admin=customuser)
    context = {'userObj':userObj}

    if request.method == 'POST':
        firstName = request.POST.get('firstName')
        lastName = request.POST.get('lastName')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        address = request.POST.get('address')
        print(address)

        adminObj = CustomUser.objects.get(id=request.user.id)
        adminObj.first_name=firstName
        adminObj.last_name=lastName
        adminObj.email=email
        adminObj.username=username
        if password !=None and password != '':
            adminObj.set_password(password)
        adminObj.save()
        staffObj = Staffs.objects.get(admin=adminObj.id)
        staffObj.address=address
        staffObj.save()
        messages.success(request, "Successfully Updated Staff")
        return HttpResponseRedirect('/staffProfile')
    return render(request, 'staffTemplates/staffProfile.html',context)


def attendanceTack(request):
    subjectObj = Subjects.objects.filter(staffId=request.user.id)
    sessionObj = SessionYearModel.objects.all()
    context = {
        'subjectObj': subjectObj,
        'sessionObj': sessionObj,
    }
    return render(request,'staffTemplates/AttendanceTack.html',context)

@csrf_exempt
def studentGet(request):
    subjectId = request.POST.get('subjectId')
    sessionId = request.POST.get('sessionId')

    subjectObj = Subjects.objects.get(id=subjectId)
    sessionObj = SessionYearModel.objects.get(id=sessionId)

    studentObj = Student.objects.filter(courseId=subjectObj.courseId,sessionId=sessionObj)
    list_data = []
    for d in studentObj:
        data_append = {'id':d.admin.id,'name':d.admin.first_name + " "+ d.admin.last_name}
        list_data.append(data_append)
   
    return JsonResponse(json.dumps(list_data), content_type="application/json", safe=False)

@csrf_exempt
def saveAttendanceData(request):
    studentId = request.POST.get('studentId')
    subjectId = request.POST.get('subjectId')
    sessionId = request.POST.get('sessionId')
    attendanceDatee = request.POST.get('attendanceDate')

    subjectObj = Subjects.objects.get(id=subjectId)
    sessionObj = SessionYearModel.objects.get(id=sessionId)

    try:
        attendanceObj = Attendance(subjectId=subjectObj,attendanceDate=attendanceDatee,sessionId=sessionObj)
        attendanceObj.save()
        print(attendanceObj.attendanceDate)
        data = json.loads(studentId)
        for i in data:
            sid = Student.objects.get(admin=i['id'])
            attendanceR = AttendanceReport(attendanceId=attendanceObj,studentId=sid,status=i['status'])
            attendanceR.save()
        return HttpResponse("OK")
    except:
        return HttpResponse('ERR')
    
def staffUpdateAttendance(request):
    subjectObj = Subjects.objects.filter(staffId=request.user.id)
    sessionObj = SessionYearModel.objects.all()
    context = {
        'subjectObj': subjectObj,
        'sessionObj': sessionObj,
    }
    return render(request,'staffTemplates/staffUpdateAttendance.html',context)


@csrf_exempt
def getAttendanceDate(request):
    subjectId = request.POST.get('subjectId')
    sessionId = request.POST.get('sessionId')
    
    subjectOjb = Subjects.objects.get(id=subjectId)
    sessionOjb = SessionYearModel.objects.get(id=sessionId)
    attendance = Attendance.objects.filter(subjectId=subjectOjb, sessionId=sessionOjb)

    attendanceObj = []
    for attSingle in attendance:
        data = {'id':attSingle.id, 'attendanceDate':str(attSingle.attendanceDate), 'sessionYearId':attSingle.sessionId.id}
        attendanceObj.append(data)
    return JsonResponse(json.dumps(attendanceObj), safe=False)

@csrf_exempt
def getAttendanceStudent(request):
    attendanceDate = request.POST.get('attendanceDate')
    attendance=Attendance.objects.get(id=attendanceDate)

    attendanceData=AttendanceReport.objects.filter(attendanceId=attendance)

    listData=[]
    for stu in attendanceData:
        smallD = {'id':stu.studentId.admin.id,'name':stu.studentId.admin.first_name +" "+ stu.studentId.admin.last_name,'status':stu.status}
        listData.append(smallD)
    return JsonResponse(json.dumps(listData),content_type='application/json',safe=False)



@csrf_exempt
def saveUpdateAttendanceData(request):
    studentId = request.POST.get('studentId')
    attendanceDate = request.POST.get('attendanceDate')
    attendance = Attendance.objects.get(id=attendanceDate)
    data = json.loads(studentId)

    try:
        for stud in data:
            sid = Student.objects.get(admin=stud['id'])
            attendanceR = AttendanceReport.objects.get(attendanceId=attendance,studentId=sid)
            attendanceR.status=stud['status']
            attendanceR.save()
        return HttpResponse("OK")
    except:
        return HttpResponse('ERR')
    


# Applay for Staff Leave
def staffLeave(request):
    leaveList = LeaveReportStaff.objects.filter(staffId=request.user.id)
    context = {'leaveList': leaveList}
    if request.method == 'POST':
        leaveDate = request.POST.get('leaveDate')
        leaveMsg = request.POST.get('leaveMsg')

        try:
            staffObj = Staffs.objects.get(id=request.user.id)
            leaveObj = LeaveReportStaff(staffId=staffObj,leaveDate=leaveDate,leaveMessage=leaveMsg,leaveStatus=0) 
            leaveObj.save()

            messages.success(request, "Successfully Applay Leave")
            return HttpResponseRedirect('/staffLeave')
        except:
            messages.success(request, "Fialed to Applay Leave")
            return HttpResponseRedirect('/staffLeave')
    return render(request, 'staffTemplates/staffLeave.html',context)


# Applay for Staff Feedback
def staffFeedback(request):
    feedbackList = FeedbackStaff.objects.all()
    context = {'feedbackList': feedbackList}
    if request.method == 'POST':
        msg = request.POST.get('msg')

        try:
            staffObj = Staffs.objects.get(id=request.user.id)
            feedbackObj = FeedbackStaff(staffId=staffObj,feedback=msg,feedbackReply='') 
            feedbackObj.save()

            messages.success(request, "Successfully Applay Leave")
            return HttpResponseRedirect('/staffFeedback')
        except:
            messages.success(request, "Fialed to Applay Leave")
            return HttpResponseRedirect('/staffFeedback')
    return render(request, 'staffTemplates/staffFeedback.html',context)
