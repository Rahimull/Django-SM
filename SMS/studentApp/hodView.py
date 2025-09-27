from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from . models import *
from django.contrib import messages
import json
from django.views.decorators.csrf import csrf_exempt

# return the Admin Home Page
def adminHome(request):
    studentCount = Student.objects.all().count()
    staffCount = Staffs.objects.all().count()
    subjectCount = Subjects.objects.all().count()
    courseCount = Courses.objects.all().count()

    sumeOfStudentStaff = (studentCount + staffCount)
    studentPercentage = round((studentCount * 100) / sumeOfStudentStaff)
    staffPercentage = round((staffCount * 100) / sumeOfStudentStaff)

    courseAll = Courses.objects.all()
    courseListName = []
    subjectListCount = []
    studentInEveryCourse = []
    for course in courseAll:
        subject = Subjects.objects.filter(courseId=course.id).count()
        student = Student.objects.filter(courseId=course.id).count()
        courseListName.append(course.courseName)
        subjectListCount.append(subject)
        studentInEveryCourse.append(student)

    subjectAll = Subjects.objects.all()
    subjectListName = []
    studentInEverySubject = []
    for sub in subjectAll:
        cours = Courses.objects.get(id=sub.courseId.id)
        student = Student.objects.filter(courseId=cours.id).count()
        subjectListName.append(sub.subjectName)
        studentInEverySubject.append(student)

    staffs = Staffs.objects.all()
    attendancePresentListStaff =[]
    attendanceAbsentListStaff =[]
    staffListName = []
    for staff in staffs:
        subjectIds = Subjects.objects.filter(staffId=staff.admin.id)
        attendance = Attendance.objects.filter(subjectId__in=subjectIds).count()
        leaves = LeaveReportStaff.objects.filter(staffId=staff.id,leaveStatus=1).count()
        attendancePresentListStaff.append(attendance)
        attendanceAbsentListStaff.append(leaves)
        staffListName.append(staff.admin.username)


    studentAll = Student.objects.all()
    attendancePresentListStudent =[]
    attendanceAbsentListStudent =[]
    studentListName = []
    for student in studentAll:
        present = AttendanceReport.objects.filter(studentId=student.id,status=True).count()
        absent = AttendanceReport.objects.filter(studentId=student.id,status=False).count()
        leaves = LeaveReportStudent.objects.filter(studentId=student.id,leaveStatus=1).count()
        attendancePresentListStudent.append(present)
        attendanceAbsentListStudent.append(absent)
        studentListName.append(student.admin.username)



    context = {
        'studentCount':studentCount,
        'staffCount':staffCount,
        'subjectCount':subjectCount,
        'courseCount':courseCount,
        'studentPercentage':studentPercentage,
        'staffPercentage':staffPercentage,
        'courseListName':courseListName,
        'subjectListCount':subjectListCount,
        'studentInEveryCourse':studentInEveryCourse,
        'subjectListName':subjectListName,
        'studentInEverySubject':studentInEverySubject,
        'attendancePresentListStaff':attendancePresentListStaff,
        'attendanceAbsentListStaff':attendanceAbsentListStaff,
        'staffListName':staffListName,
        'attendancePresentListStudent':attendancePresentListStudent,
        'attendanceAbsentListStudent':attendanceAbsentListStudent,
        'studentListName':studentListName,
    }
    return render(request,'common/base.html', context)

# Admin Profile Edit
def adminProfile(request):
    userObj = CustomUser.objects.get(id=request.user.id)
    context = {'userObj':userObj}
    if request.method == 'POST':
        firstName = request.POST.get('firstName')
        lastName = request.POST.get('lastName')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')

        adminObj = CustomUser.objects.get(id=request.user.id)
        adminObj.first_name=firstName
        adminObj.last_name=lastName
        adminObj.email=email
        adminObj.username=username
        if password !=None and password != '':
            adminObj.set_password(password)
        adminObj.save()
        messages.success(request, "Successfully Updated Staff")
        return HttpResponseRedirect('/adminProfile')


    return render(request, 'hodTemplates/adminProfile.html',context)


#  ADD, UPDATE, LIST, DELETE the STAFFER function
def staffAddEdit(request, pk=None):
    staffObj = Staffs.objects.all()
    context = { 'staffObj' : staffObj }
    if pk:
        staffModel = get_object_or_404(CustomUser,pk=pk)

        firstName = request.POST.get('firstName')
        lastName = request.POST.get('lastName')
        username = request.POST.get('username')
        email = request.POST.get('email')
        address = request.POST.get('address')
        if username:
            staffModel.first_name = firstName
            staffModel.last_name = lastName
            staffModel.username = username
            staffModel.email = email

            staffAddress = Staffs.objects.get(admin=pk)
            staffAddress.address = address
            staffAddress.save()
            staffModel.save()
            messages.success(request, "Successfully Updated Staff")
            return HttpResponseRedirect('/staffAdd')

        
    else:
        staffModel = None


    if request.method == 'POST' and pk == None:
        firstName = request.POST.get('firstName')
        lastName = request.POST.get('lastName')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        address = request.POST.get('address')
        try:
            user = CustomUser.objects.create_user(username=username,password=password,email=email,first_name=firstName,last_name=lastName,userType=2)
            user.staffs.address = address
            user.save()
            messages.success(request, "Successfully Added Staff")
            return HttpResponseRedirect('/staffAdd')
        except:
            messages.error(request, "Failed to Add Staff")
            return HttpResponseRedirect('/staffAdd')
    context['staffModel'] = staffModel
    context['pk'] = pk
    return render(request,'hodTemplates/staffAdd.html', context)



# STUDENT ADD FUNCTION
def studentAdd(request):
    courseObj = Courses.objects.all()
    sessionObj = SessionYearModel.objects.all()
    context = {
        'courseObj':courseObj,
        'sessionObj':sessionObj,
        }
    if request.method == 'POST':
        firstName = request.POST.get('firstName')
        lastName = request.POST.get('lastName')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        address = request.POST.get('address')
        courseId = request.POST.get('courseId')
        gender = request.POST.get('gender')
        sessionId = request.POST.get('sessionId')
        image = request.FILES.get('image')
       

        try:
            user = CustomUser.objects.create_user(username=username,password=password,email=email,first_name=firstName,last_name=lastName,userType=3)
            user.student.address= address
            user.student.gender = gender
            user.student.profilePic = image

            course = Courses.objects.get(id=courseId)
            user.student.courseId = course
            
            sessionO = SessionYearModel.objects.get(id=sessionId)
            user.student.sessionId = sessionO

            
            user.save()
            messages.success(request, "Successfully Added Student User")
            return HttpResponseRedirect('/studentAdd')
        except:
            messages.error(request, "Failed to Add Student User")
            return HttpResponseRedirect('/studentAdd')
    return render(request,'hodTemplates/studentAdd.html',context)

# STUDENT LIST FUNCTION
def studentManage(request):
    studentObj = Student.objects.all()
    context = { 'studentObj' : studentObj }
    return render(request, 'hodTemplates/studentManage.html',context)

# STUDENT UPDATE FUNCTION
def studentEdit(request,pk):
    courseObj = Courses.objects.all()
    sessionObj = SessionYearModel.objects.all()
    if pk:
        userObj = get_object_or_404(CustomUser, pk=pk)
        firstName = request.POST.get('firstName')
        lastName = request.POST.get('lastName')
        username = request.POST.get('username')
        email = request.POST.get('email')
        address = request.POST.get('address')
        courseId = request.POST.get('courseId')
        gender = request.POST.get('gender')
        sessionId = request.POST.get('sessionId')

        if username:
            userObj.first_name= firstName
            userObj.last_name= lastName
            userObj.email= email
            userObj.username= username
            userObj.save()

            studentOb = Student.objects.get(admin=pk)
            studentOb.address= address
            studentOb.gender = gender

            course = Courses.objects.get(id=courseId)
            studentOb.courseId = course
            
            sessionO = SessionYearModel.objects.get(id=sessionId)
            studentOb.sessionId = sessionO

            studentOb.save()
            messages.success(request, "Successfully Update Studnts")
            return HttpResponseRedirect('/studentManage')
        
    else:
        userObj = None
    context = {
        'studentObj': userObj,
        'courseObj': courseObj,
        'sessionObj': sessionObj,
        'pk':pk,
    }
    return render(request, 'hodTemplates/studentAdd.html',context)

# ADD, UPDATE, LIST, DELETE, THE SESSION YEAR FUNCTION
def sessionYear(request, pk=None):
    sessionList = SessionYearModel.objects.all()
    context = {
        'sessionList': sessionList
    }
    if pk:
        sessionModel = get_object_or_404(SessionYearModel, pk=pk)
        sessionStart = request.POST.get('sessionStart')
        sessionEnd = request.POST.get('sessionEnd')
        if sessionStart and sessionEnd:
            sessionModel.sessionYearStart = sessionStart
            sessionModel.sessionYearEnd = sessionEnd
            sessionModel.save()
            messages.success(request, "Successfully Update Session")
            return HttpResponseRedirect('/sessionYear')
        
    else:
        sessionModel = None

    if request.method == 'POST' and pk == None:
        sessionStart = request.POST.get('sessionStart')
        sessionEnd = request.POST.get('sessionEnd')
        # try:
        sessionObj = SessionYearModel(sessionYearStart=sessionStart,sessionYearEnd=sessionEnd)
        sessionObj.save()
        messages.success(request, "Successfully Added Session")
        return HttpResponseRedirect('/sessionYear')
        # except:
        #     messages.error(request, "Failed to Add Course")
        #     return HttpResponseRedirect('/sessionYear')
        
    context['sessionModel']=sessionModel
    context['pk']=pk

    return render(request,'hodTemplates/sessionYear.html', context)


# ADD, UPDATE, LIST, DELETE, THE COURSES FUNCTION
def courseAddEdit(request, pk=None):
    courseList = Courses.objects.all()
    context = {
        'courseList': courseList
    }
    if pk:
        item = get_object_or_404(Courses, pk=pk)
        courseName = request.POST.get('courseName')
        if courseName:
            item.courseName = courseName
            item.save()
            messages.success(request, "Successfully Update Course")
            return HttpResponseRedirect('/courseAdd')
        
    else:
        item = None

    if request.method == 'POST' and pk == None:
        courseName = request.POST.get('courseName')
        try:
            courseObj = Courses.objects.create(courseName = courseName)
            courseObj.save()
            messages.success(request, "Successfully Added Course")
            return HttpResponseRedirect('/courseAdd')
        except:
            messages.error(request, "Failed to Add Course")
            return HttpResponseRedirect('/courseAdd')
    return render(request,'hodTemplates/courseAdd.html', {'courseList': courseList, 'item': item, 'pk':pk})


# ADD, UPDATE, LIST, DELETE SUBJECT FUNCTION
def subjectAddEdit(request, pk=None):
    courseObj = Courses.objects.all()
    staffObj = CustomUser.objects.filter(userType=2)
    subjectObj = Subjects.objects.all()
    context = {
        'courseObj': courseObj,
        'staffObj': staffObj,
        'subjectObj' : subjectObj 
    }
    if pk:
        subjectEdit = get_object_or_404(Subjects,pk=pk)
        subject = request.POST.get('subject')
        courseId = request.POST.get('courseId')
        staffId = request.POST.get('staffId')

        if subject and courseId and staffId:
            
            courses = Courses.objects.get(id=courseId)
            staffs = CustomUser.objects.get(id=staffId)
            subjectEdit.subjectName = subject
            subjectEdit.courseId = courses
            subjectEdit.staffId = staffs
            subjectEdit.save()

            messages.success(request, "Successfully Upadate Subject")
            return HttpResponseRedirect('/subjectAdd')
    else:
        subjectEdit = None
        
    if request.method == 'POST' and pk==None:
        subject = request.POST.get('subject')
        courseId = request.POST.get('courseId')
        courses = Courses.objects.get(id=courseId)

        staffId = request.POST.get('staffId')
        staffs = CustomUser.objects.get(id=staffId)
       
        try:
            obj = Subjects(subjectName=subject,courseId=courses,staffId=staffs)
            obj.save()

            messages.success(request, "Successfully Added Subject")
            return HttpResponseRedirect('/subjectAdd')
        except:
            messages.error(request, "Failed to Add Subject")
            return HttpResponseRedirect('/subjectAdd')
        
    context['subjectEdit'] = subjectEdit
    context['pk'] = pk
    return render(request,'hodTemplates/subjectAdd.html',context)

@csrf_exempt
def checkStudentEmail(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        studentObj = CustomUser.objects.filter(email=email).exists()
        return HttpResponse(studentObj)
        
    return HttpResponse("False")

@csrf_exempt
def checkStudentUsername(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        studentObj = CustomUser.objects.filter(username=username).exists()
        return HttpResponse(studentObj)
        
    return HttpResponse("False")

@csrf_exempt
def checkStaffEmail(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        studentObj = CustomUser.objects.filter(email=email).exists()
        return HttpResponse(studentObj)
        
    return HttpResponse("False")

@csrf_exempt
def checkStaffUsername(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        studentObj = CustomUser.objects.filter(username=username).exists()
        return HttpResponse(studentObj)
        
    return HttpResponse("False")




# Staff Feedback
@csrf_exempt
def replyFeedbackStaff(request):
    feedbackList = FeedbackStaff.objects.all()
    context = {'feedbackList':feedbackList}
    if request.method == 'POST':
        id = request.POST.get('id')
        replyMsg = request.POST.get('replyMsg')

        try:
            stFeedback = FeedbackStaff.objects.get(id=id)
            stFeedback.feedbackReply=replyMsg
            stFeedback.save()
            return HttpResponse('True')
        except:
            return HttpResponse('False')
    return render(request,'hodTemplates/replyFeedbackStaff.html',context)

# staff Leave View
def staffLeaveView(request):
    staffLeaveObj = LeaveReportStaff.objects.all()
    context = {'staffLeaveObj':staffLeaveObj}
    return render(request,'hodTemplates/staffLeaveView.html',context)

# staff Leave Approve
def staffLeaveApprove(requset,leaveId):
    leaveObj = LeaveReportStaff.objects.get(id=leaveId)
    leaveObj.leaveStatus=1
    leaveObj.save()
    return HttpResponseRedirect('/staffLeaveView')

# staff Leave Despprove
def staffLeaveDespprove(requset,leaveId):
    leaveObj = LeaveReportStaff.objects.get(id=leaveId)
    leaveObj.leaveStatus=2
    leaveObj.save()
    return HttpResponseRedirect('/staffLeaveView')


@csrf_exempt
def replyFeedbackStudent(request):
    feedbackList = FeedbackStudent.objects.all()
    context = {'feedbackList':feedbackList}
    if request.method == 'POST':
        id = request.POST.get('id')
        replyMsg = request.POST.get('replyMsg')

        try:
            stFeedback = FeedbackStudent.objects.get(id=id)
            stFeedback.feedbackReply=replyMsg
            stFeedback.save()
            return HttpResponse('True')
        except:
            return HttpResponse('False')
    return render(request,'hodTemplates/replyFeedbackStudent.html',context)

# Student Leave View
def studentLeaveView(request):
    studentLeaveObj = LeaveReportStudent.objects.all()
    context = {'studentLeaveObj':studentLeaveObj}
    return render(request,'hodTemplates/studentLeaveView.html',context)

# Student Leave Approve
def studentLeaveApprove(requset,leaveId):
    leaveObj = LeaveReportStudent.objects.get(id=leaveId)
    leaveObj.leaveStatus=1
    leaveObj.save()
    return HttpResponseRedirect('/studentLeaveView')

# Student Leave Despprove
def studentLeaveDespprove(requset,leaveId):
    leaveObj = LeaveReportStudent.objects.get(id=leaveId)
    leaveObj.leaveStatus=2
    leaveObj.save()
    return HttpResponseRedirect('/studentLeaveView')



# View Attendance
def adminViewAttendance(request):
    subjectObj = Subjects.objects.all()
    sessionObj = SessionYearModel.objects.all()
    context = {
        'subjectObj': subjectObj,
        'sessionObj': sessionObj,
    }
    return render(request,'hodTemplates/adminAttendanceView.html',context)


@csrf_exempt
def adminGetAttendanceDate(request):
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
def adminGetAttendanceStudent(request):
    attendanceDate = request.POST.get('attendanceDate')
    attendance=Attendance.objects.get(id=attendanceDate)

    attendanceData=AttendanceReport.objects.filter(attendanceId=attendance)

    listData=[]
    for stu in attendanceData:
        smallD = {'id':stu.studentId.admin.id,'name':stu.studentId.admin.first_name +" "+ stu.studentId.admin.last_name,'status':stu.status}
        listData.append(smallD)
    return JsonResponse(json.dumps(listData),content_type='application/json',safe=False)


    