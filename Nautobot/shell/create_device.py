
from nautobot.dcim.models import Device, DeviceType
from nautobot.extras.models import Role, Status
from nautobot.dcim.models import Location

# Device information
device_name = "PUNE-SW-SHELL-01"

# Check if device already exists
if Device.objects.filter(name=device_name).exists():
    print("Device already exists:", device_name)

else:
    # Get existing records from Nautobot
    device_type = DeviceType.objects.get(
        model="Catalyst 9300"
    )

    role = Role.objects.get(
        name="Switch"
    )

    location = Location.objects.get(
        name="Pune Data Center"
    )

    status = Status.objects.get(
        name="Active"
    )

    # Create device
    device = Device(
        name=device_name,
        device_type=device_type,
        role=role,
        location=location,
        status=status
    )

    # Validate and save
    device.validated_save()

    print("Device created successfully!")
    print("Device name:", device.name)
