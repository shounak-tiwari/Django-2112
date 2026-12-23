# Function based views : written as python function , they are simple and ideal for the small straightforward logic such as display any list or handle any submission 


from django.shortcuts import render
def Home(request):
    return render(request,'about.html')


# router v/s render
# match the path and if path is present redirect into the path other wise it return path not found  (404)
# render : is use for sent the request into the ui and also say that it return the file or ui file 