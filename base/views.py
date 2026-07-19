
from django.shortcuts import render
from product.models import CategoryModel, ProductModel
from django.shortcuts import render, get_object_or_404
# Create your views here.


def home(request):

    cat_list=[]
    for ele in CategoryModel.objects.filter(is_delete=False):
        if ele.cname not in cat_list:
            cat_list.append(ele.cname)

    if 'q' in request.GET:
        q=request.GET['q']
        all_products = ProductModel.objects.filter(is_delete=False,pname__icontains=q).order_by('?')
    
    elif 'cat' in request.GET:
        cat = request.GET['cat']
        cat_id=CategoryModel.objects.get(cname=cat)
        all_products=ProductModel.objects.filter(is_delete=False,category =cat_id)


    else:
        all_products = ProductModel.objects.filter(is_delete=False).order_by('?')
    


    return render(request, 'home.html', {
    'products': all_products,
    'categories': CategoryModel.objects.filter(is_delete=False)
})


def prod_det(request, id):
    product = ProductModel.objects.get(id=id)

    return render(request, "prod_det.html", {
        "product": product
    })
    
    
    
# elif 'cat' in request.GET:
#         cat = request.GET['cat']
#         cat_id=CategoryModel.objects.get(catName=cat)
#         all_products=ProductModel.objects.filter(is_delete=False,category =cat_id)
        
            
def about(request):
    return render(request,'about.html')


# def cart(request):
#     return render(request,'cart.html')




def address(request):
    return render(request,'address.html')

