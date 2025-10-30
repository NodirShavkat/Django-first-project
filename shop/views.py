from django.shortcuts import render # shop.views
from django.http import HttpResponse, JsonResponse

# Create your views here.

def home(request):
    return HttpResponse('<h1>Hello from home page</h1>')

def about(request):
    data = {
        'data':{
            'status_code':200,
            'message':'Hello from about page'
        }
    }
    return JsonResponse(data)

# djangoda check_age va regions viewlar yaratasz
def check_age(request, age):                    # (check age da 18 dan yoshdan kattaligiga) 
    return HttpResponse('Yoshingiz 18 dan katta' if age>=18 else 'Yoshingiz 18 dan kichik')

def region(request, region_name :str):     # (regionda viloyat ozbekiston ichida borligiga)
    """
    O'zbekistondagi hamma viloyat nomlarini yozib chiqamiz. Masalan 'Toshkent' yozsam 
    request qaytaradi. Agar 12 ta viloyatdan boshqa narsa yozilsa topilmadi deb chiqishi 
    kerak. HTTPResponse da chiqaramiz.
    """
    region_name = region_name.title()

    regions = [ # http://localserver/shop/region/farg'ona/ yoki /qoraqalpog'iston/ deb qidiruv berib bo'lmadi,
                # apostrf(') dan qutilish uchun viloyatlarning inglizcha nomlaridan foydalandim
        'Andijan', 'Namangan', 'Fergana', 'Tashkent', 'Syrdarya', 'Jizzakh', 'Samarkand', 
        'Surkhandarya', 'Kashkadarya', 'Bukhara', 'Navoi', 'Khorezm', 'Karakalpakstan'
    ]
    
    if region_name in regions:
        response = f'{region_name} Republic' if region_name==regions[-1] else f'{region_name} region'
    else:    
        response = f'{region_name} not found!'
    
    return HttpResponse(response)

