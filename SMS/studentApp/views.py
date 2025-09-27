from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect
from django.contrib.auth import login,logout
from studentApp.EmailBackEnd import EmailBackEnd
# Create your views here.


def demo(request):
    return render(request,'common/base.html')

def showLoginPage(request):
    return render(request,'common/login.html')

def doLogin(request):
    if request.method != "POST":
        return HttpResponse("<h3> Method is not valid </h3>")

    else:
        users = EmailBackEnd.authenticate(request,request.POST.get('username'),request.POST.get('password'))
        if users != None:
            login(request,users)
            if users.userType == '1':
                return HttpResponseRedirect('/adminHome')
            elif users.userType == '2':
                return HttpResponseRedirect('/staffHome')
            elif users.userType == '3':
                return HttpResponseRedirect('/studentHome')
            else:
                return HttpResponseRedirect('')
        else:
            return HttpResponse("Invalid User!!!")
        
def getUserDetails(request):
    if request.user !=None:
        return HttpResponse('User : '+request.user.username + 'User Type : '+str(request.user.userType))
    else:
        return HttpResponse("Please Login First")

def logoutUser(request):
    logout(request)
    return HttpResponseRedirect('/')

        