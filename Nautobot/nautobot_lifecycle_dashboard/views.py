
from datetime import timedelta

from django.shortcuts import render
from django.utils import timezone

from nautobot.dcim.models import Device
from nautobot_device_lifecycle_mgmt.models import HardwareLCM


def dashboard(request):

    # Get all devices
    devices = Device.objects.select_related(
        "device_type",
        "device_type__manufacturer",
        "role",
        "location",
        "status"
    ).all()

    # Get all hardware lifecycle records
    hardware_records = HardwareLCM.objects.select_related(
        "device_type"
    )

    # Create a dictionary using device type ID
    lifecycle_map = {
        record.device_type_id: record
        for record in hardware_records
        if record.device_type_id
    }

    # Prepare device information
    device_rows = []

    today = timezone.localdate()
    next_year = today + timedelta(days=365)

    expired_count = 0
    upcoming_count = 0

    for device in devices:

        lifecycle = lifecycle_map.get(
            device.device_type_id
        )

        end_of_sale = (
            lifecycle.end_of_sale if lifecycle else None
        )

        end_of_support = (
            lifecycle.end_of_support if lifecycle else None
        )

        if end_of_support and end_of_support < today:
            expired_count += 1

        elif end_of_support and today <= end_of_support <= next_year:
            upcoming_count += 1

        device_rows.append({
            "device": device,
            "manufacturer": device.device_type.manufacturer,
            "model": device.device_type.model,
            "end_of_sale": end_of_sale,
            "end_of_support": end_of_support,
        })

    # Dashboard statistics
    total_devices = devices.count()

    active_devices = devices.filter(
        status__name="Active"
    ).count()

    total_manufacturers = devices.values(
        "device_type__manufacturer_id"
    ).distinct().count()

    hardware_notice_count = hardware_records.count()

    context = {
        "total_devices": total_devices,
        "active_devices": active_devices,
        "total_manufacturers": total_manufacturers,
        "hardware_notice_count": hardware_notice_count,
        "expired_count": expired_count,
        "upcoming_count": upcoming_count,
        "device_rows": device_rows,
    }

    return render(
        request,
        "nautobot_lifecycle_dashboard/dashboard.html",
        context
    )
