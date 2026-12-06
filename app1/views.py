from .models import Vehicle, ServiceAppointment
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.utils.decorators import method_decorator
from django.db import IntegrityError
from django.views.decorators.csrf import csrf_exempt
import json

from .models import Vehicle


@csrf_exempt
@require_http_methods(["GET", "POST"])
def vehicle_list(request):

    if request.method == "GET":
        vehicles = Vehicle.objects.all().values()

        return JsonResponse({
            "success": True,
            "vehicles": list(vehicles)
        })

    try:
        data = json.loads(request.body)

        vehicle = Vehicle.objects.create(
            vehicle_type=data.get("vehicle_type"),
            vehicle_number=data.get("vehicle_number"),
            vehicle_name=data.get("vehicle_name")
        )

        return JsonResponse({
            "success": True,
            "message": "Vehicle registered successfully",
            "id": vehicle.id
        }, status=201)

    except (ValueError, TypeError):
        return JsonResponse({
            "success": False,
            "message": "Invalid data"
        }, status=400)



@csrf_exempt
@require_http_methods(["DELETE"])
def vehicle_delete(request, id):
    try:
        vehicle = Vehicle.objects.get(id=id)
        vehicle.delete()

        return JsonResponse({
            "success": True,
            "message": "Vehicle deleted successfully"
        })

    except Vehicle.DoesNotExist:
        return JsonResponse({
            "success": False,
            "message": "Vehicle not found"
        }, status=404)



@csrf_exempt
@require_http_methods(["POST"])
def create_appointment(request):
    try:
        data = json.loads(request.body)

        appointment = ServiceAppointment.objects.create(
            customer_name=data.get("customer_name"),
            vehicle_number=data.get("vehicle_number"),
            service=data.get("service"),
            appointment_date=data.get("appointment_date"),
            appointment_time=data.get("appointment_time")
        )

        return JsonResponse({
            "success": True,
            "message": "Appointment booked successfully!",
            "id": appointment.id
        }, status=201)

    except (ValueError, TypeError):
        return JsonResponse({
            "success": False,
            "message": "Invalid appointment data"
        }, status=400)
