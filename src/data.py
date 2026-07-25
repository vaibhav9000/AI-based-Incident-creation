eventObj_types = [
    {
      "eventType": "FIRMWARE_UPDATE_FAILED",
      "eventDescription": "Firmware update - Failed",
      "severity": "moderate",
      "eventAge": "72h",
      "eventWeight": 0.4,
      "eventTitle": "Firmware update - Failed",
      "isLocked": False,
      "_id": {
        "$oid": "69f475149ca17148c6936f6a"
      }
    },
    {
      "eventType": "USB_CAMERA_NO_ERROR",
      "eventDescription": "USB Camera Error Resolved",
      "severity": "critical",
      "eventAge": "24h",
      "eventWeight": 0.4,
      "eventTitle": "USB Camera Error Resolved",
      "isLocked": False,
      "_id": {
        "$oid": "69f475149ca17148c6936f6b"
      }
    },
    {
      "eventType": "USB_CAMERA_ERROR",
      "eventDescription": "USB Camera Error",
      "severity": "critical",
      "eventAge": "24h",
      "eventWeight": 0.4,
      "eventTitle": "USB Camera Error",
      "isLocked": False,
      "_id": {
        "$oid": "69f475149ca17148c6936f6c"
      }
    },
    {
      "eventType": "FIRMWARE_UPDATE_SUCCESS",
      "eventDescription": "Firmware update - Success",
      "severity": "info",
      "eventAge": "24h",
      "eventWeight": 1,
      "eventTitle": "Firmware update - Success",
      "isLocked": False,
      "_id": {
        "$oid": "69f475149ca17148c6936f6d"
      }
    },
    {
      "eventType": "BUTTON_PAIRING_FAILED",
      "eventDescription": "Button - Pairing failed",
      "severity": "moderate",
      "eventAge": "48h",
      "eventWeight": 0.5,
      "eventTitle": "Button - Pairing failed",
      "isLocked": False,
      "_id": {
        "$oid": "69f475149ca17148c6936f6e"
      }
    },
    {
      "eventType": "BUTTON_PAIRING_SUCCESS",
      "eventDescription": "Button - Pairing success",
      "severity": "info",
      "eventAge": "24h",
      "eventWeight": 1,
      "eventTitle": "Button - Pairing success",
      "isLocked": False,
      "_id": {
        "$oid": "69f475149ca17148c6936f6f"
      }
    },
    {
      "eventType": "SYSTEM_CPU_CRITICAL_TEMPERATURE",
      "eventDescription": "System - CPU critical temperature reached",
      "severity": "critical",
      "eventAge": "8h",
      "eventWeight": 0.1,
      "eventTitle": "System - CPU critical temperature reached",
      "isLocked": False,
      "_id": {
        "$oid": "69f475149ca17148c6936f70"
      }
    },
    {
      "eventType": "SYSTEM_FAN_STOPPED",
      "eventDescription": "System - Fan stopped",
      "severity": "critical",
      "eventAge": "8h",
      "eventWeight": 0.2,
      "eventTitle": "System - Fan stopped",
      "isLocked": False,
      "_id": {
        "$oid": "69f475149ca17148c6936f71"
      }
    },
    {
      "eventType": "DISPLAY_EDID_NOT_FOUND",
      "eventDescription": "Display - Edid not found",
      "severity": "critical",
      "eventAge": "24h",
      "eventWeight": 0.3,
      "eventTitle": "Display - Edid not found",
      "isLocked": False,
      "_id": {
        "$oid": "69f475149ca17148c6936f72"
      }
    },
    {
      "eventType": "DISPLAY_RESOLUTION_FAILED",
      "eventDescription": "Display - Resolution change failed",
      "severity": "critical",
      "eventAge": "24h",
      "eventWeight": 0.3,
      "eventTitle": "Display - Resolution change failed",
      "isLocked": False,
      "_id": {
        "$oid": "69f475149ca17148c6936f73"
      }
    },
    {
      "eventType": "PERIPHERAL_DISCONNECTED",
      "eventDescription": "Peripheral Disconnected",
      "severity": "critical",
      "eventAge": "24h",
      "eventWeight": 0.2,
      "eventTitle": "Peripheral Disconnected",
      "isLocked": False,
      "_id": {
        "$oid": "69f475149ca17148c6936f74"
      }
    },
    {
      "eventType": "PERIPHERAL_CONNECTED",
      "eventDescription": "Peripheral Connected",
      "severity": "info",
      "eventAge": "24h",
      "eventWeight": 1,
      "eventTitle": "Peripheral Connected",
      "isLocked": False,
      "_id": {
        "$oid": "69f475149ca17148c6936f75"
      }
    },
    {
      "eventType": "DISPLAY_DISCONNECTED",
      "eventDescription": "Display Disconnected",
      "severity": "critical",
      "eventAge": "24h",
      "eventWeight": 0.2,
      "eventTitle": "Display Disconnected",
      "isLocked": False,
      "_id": {
        "$oid": "69f475149ca17148c6936f76"
      }
    },
    {
      "eventType": "DISPLAY_CONNECTED",
      "eventDescription": "Display connected",
      "severity": "info",
      "eventAge": "24h",
      "eventWeight": 1,
      "eventTitle": "Display connected",
      "isLocked": False,
      "_id": {
        "$oid": "69f475149ca17148c6936f77"
      }
    }
  ]

eventExample = {
  "_id": {
    "$oid": "69f475879ca17148c6936f98"
  },
  "eventObj": {
    "eventType": "PERIPHERAL_CONNECTED",
    "eventDescription": "USB camera connected",
    "severity": "info",
    "eventWeight": 1,
    "eventTitle": "Peripheral Connected",
    "eventAge": "24h"
  },
  "otherProperties": {
    "meetingRoomName": "Room A"
  },
  "app": "XMS",
  "tenantId": "test-tenant",
  "deviceId": "device-456",
  "locationId": "location-123",
  "eventState": "active",
  "createdAt": {
    "$date": "2026-05-01T09:42:31.701Z"
  },
  "updatedAt": {
    "$date": "2026-05-01T09:42:31.701Z"
  },
  "eventId": 1,
  "__v": 0
}
