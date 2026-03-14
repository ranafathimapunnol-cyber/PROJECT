from django.http import HttpResponse


def home(request):
    return HttpResponse("Hospital Project Running ✅")


def doctor_list(request):
    doctors = Doctor.objects.select_related("department")

    data = []
    for doctor in doctors:
        data.append({
            "doctor": doctor.name,
            "department": doctor.department.name
        })

    return JsonResponse(data, safe=False)
