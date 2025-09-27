
from django.contrib import admin
from django.urls import path
from . import views, hodView, staffView, studentView

urlpatterns = [
    # start the HOD user access URL
    path('demo/', views.demo, name='demo'),
    path('', views.showLoginPage, name='loginPage'),
    path('doLogin', views.doLogin, name='doLogin'),
    path('getUserDetails', views.getUserDetails, name='getUserDetails'),
    path('logoutUser', views.logoutUser, name='logoutUser'),

    # ADMIN
    path('adminHome', hodView.adminHome, name='adminHome'),
    path('adminProfile', hodView.adminProfile, name='adminProfile'),
    path('checkStudentEmail', hodView.checkStudentEmail, name='checkStudentEmail'),
    path('checkStudentUsername', hodView.checkStudentUsername, name='checkStudentUsername'),
    path('adminViewAttendance', hodView.adminViewAttendance, name='adminViewAttendance' ),
    path('adminGetAttendanceDate', hodView.adminGetAttendanceDate, name='adminGetAttendanceDate' ),
    path('adminGetAttendanceStudent', hodView.adminGetAttendanceStudent, name='adminGetAttendanceStudent' ),

    path('checkStaffEmail', hodView.checkStaffEmail, name='checkStaffEmail'),
    path('checkStaffUsername', hodView.checkStaffUsername, name='checkStaffUsername'),

    # Reply Staff Feedback
    path('replyFeedbackStaff', hodView.replyFeedbackStaff, name='replyFeedbackStaff'),
    path('staffLeaveView', hodView.staffLeaveView, name='staffLeaveView'),
    path('staffLeaveApprove/<int:leaveId>', hodView.staffLeaveApprove, name='staffLeaveApprove'),
    path('staffLeaveDespprove/<int:leaveId>', hodView.staffLeaveDespprove, name='staffLeaveDespprove'),

    # Reply Student Feedback
    path('replyFeedbackStudent', hodView.replyFeedbackStudent, name='replyFeedbackStudent'),
    path('studentLeaveView', hodView.studentLeaveView, name='studentLeaveView'),
    path('studentLeaveApprove/<int:leaveId>', hodView.studentLeaveApprove, name='studentLeaveApprove'),
    path('studentLeaveDespprove/<int:leaveId>', hodView.studentLeaveDespprove, name='studentLeaveDespprove'),


    # SESSION YEAR
    path('sessionYear', hodView.sessionYear, name='sessionYear'),
    path('sessionYear/<int:pk>/', hodView.sessionYear, name='sessionYearEdit'),

    # COURSES
    path('courseAdd', hodView.courseAddEdit, name='courseAdd'),
    path('courseAdd/<int:pk>/', hodView.courseAddEdit, name='courseEdit'),

    # STAFFER
    path('staffAdd', hodView.staffAddEdit, name='staffAdd'),
    path('staffAdd/<int:pk>', hodView.staffAddEdit, name='staffEdit'),

    # STUDENT
    path('studentAdd', hodView.studentAdd, name='studentAdd'),
    path('studentManage', hodView.studentManage, name='studentManage'),
    path('studentEdit/<int:pk>', hodView.studentEdit, name='studentEdit'),
    
    # SUBJECT
    path('subjectAdd', hodView.subjectAddEdit, name='subjectAdd'),
    path('subjectAdd/<int:pk>', hodView.subjectAddEdit, name='subjectEdit'),
    # End the HOD user access URL
    
    # staff URL
    path('staffHome', staffView.staffHome, name='staffHome'),
    path('staffProfile', staffView.staffProfile, name='staffProfile'),
    path('attendanceTack', staffView.attendanceTack, name='attendanceTack'),
    path('saveAttendanceData', staffView.saveAttendanceData, name='saveAttendanceData'),
    
    path('staffUpdateAttendance', staffView.staffUpdateAttendance, name='staffUpdateAttendance'),
    path('getAttendanceDate', staffView.getAttendanceDate, name='getAttendanceDate'),
    path('getAttendanceStudent', staffView.getAttendanceStudent, name='getAttendanceStudent'),
    path('saveUpdateAttendanceData', staffView.saveUpdateAttendanceData, name='saveUpdateAttendanceData'),
    path('studentGet', staffView.studentGet, name='studentGet'),

    path('staffLeave', staffView.staffLeave, name='staffLeave'),
    path('staffFeedback', staffView.staffFeedback, name='staffFeedback'),



    # student URL
    path('studentHome', studentView.studentHome, name='studentHome'),
    path('studentProfile', studentView.studentProfile, name='studentProfile'),
    path('studentAttendaceView', studentView.studentAttendaceView, name='studentAttendaceView'),
    path('studentLeave', studentView.studentLeave, name='studentLeave'),
    path('studentFeedback', studentView.studentFeedback, name='studentFeedback'),

]