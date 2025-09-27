from django.http import HttpResponseRedirect
from django.urls import reverse
from django.utils.deprecation import MiddlewareMixin



class LoginCheckMiddleWare(MiddlewareMixin):

    def process_view(self,request,view_func,view_args,view_kwargs):
        modulename = view_func.__module__
        user = request.user
        if user.is_authenticated:
            if user.userType == '1':
                if modulename == 'studentApp.hodView' or modulename == 'django.views.static':
                    pass
                elif modulename == 'studentApp.views' or modulename == 'django.views.static':
                    pass
                else:
                    return HttpResponseRedirect(reverse('adminHome'))
                
            elif user.userType == '2':
                    if modulename == 'studentApp.staffView' or modulename == 'django.views.static':
                        pass
                    elif modulename == 'studentApp.views' or modulename == 'django.views.static':
                        pass
                    else:
                        return HttpResponseRedirect(reverse('staffHome'))
                    
            elif user.userType == '3':
                    if modulename == 'studentApp.studentView' or modulename == 'django.views.static':
                        pass
                    elif modulename == 'studentApp.views' or modulename == 'django.views.static':
                        pass
                    else:
                        return HttpResponseRedirect(reverse('studentHome'))
            else: 
                return HttpResponseRedirect(reverse(""))  
        else:
             if request.path == reverse("doLogin") or request.path == reverse('loginPage'):
                  pass
             else:
                return HttpResponseRedirect(reverse('loginPage'))
                  
         

