from django.shortcuts import render
from .models import Destination

# Create your views here.
def indexFun(request):
    # dest1 = Destination(1, 'Boston', 'Its the financial capital', 'destination_1.jpg', 200, False)
    # dest2 = Destination(2, 'Florida', 'Place of aligators', 'destination_2.jpg', 300, True)
    # dest3 = Destination(3, 'Vegas', 'Land of casinos', 'destination_3.jpg', 400, False)

    # Destination 1: Boston
    # dest1 = Destination()
    # dest1.id = 1
    # dest1.name = 'Boston'
    # dest1.desc = 'Its the financial capital'
    # dest1.img = 'destination_1.jpg'
    # dest1.price = 200
    # dest1.offer = False

    # # Destination 2: Florida
    # dest2 = Destination()
    # dest2.id = 2
    # dest2.name = 'Florida'
    # dest2.desc = 'Place of aligators'
    # dest2.img = 'destination_2.jpg'
    # dest2.price = 300
    # dest2.offer = True

    # # Destination 3: Vegas
    # dest3 = Destination()
    # dest3.id = 3
    # dest3.name = 'Vegas'
    # dest3.desc = 'Land of casinos'
    # dest3.img = 'destination_3.jpg'
    # dest3.price = 400
    # dest3.offer = False

    # dests = [dest1, dest2, dest3]

    dests = Destination.objects.all()
    return render(request, "index.html", {'dests': dests})

def maineFun(request):
    return render(request, "maine.html")