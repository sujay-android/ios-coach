#!/usr/bin/env python3
"""
Generates a Hello World Apple Shortcut (.shortcut) file.
Apple Shortcuts files are signed binary property lists (bplist).
This script creates the binary plist that can be AirDropped or
transferred to an iOS/macOS device and imported into the Shortcuts app.
"""

import plistlib
import struct
import uuid

# Define the shortcut actions
# is.workflow.actions.showresult displays a dialog/alert with the given text
actions = [
    {
        "WFWorkflowActionIdentifier": "is.workflow.actions.showresult",
        "WFWorkflowActionParameters": {
            "Text": {
                "Value": {
                    "attachmentsByRange": {},
                    "string": "Hello, World!",
                },
                "WFSerializationType": "WFTextTokenString",
            }
        },
    }
]

shortcut = {
    "WFWorkflowActions": actions,
    "WFWorkflowClientVersion": "1140.5",
    "WFWorkflowHasShortcutInputVariables": False,
    "WFWorkflowIcon": {
        "WFWorkflowIconGlyphNumber": 59511,
        "WFWorkflowIconStartColor": 4282601983,
    },
    "WFWorkflowImportQuestions": [],
    "WFWorkflowInputContentItemClasses": [],
    "WFWorkflowMinimumClientVersion": 900,
    "WFWorkflowName": "Hello World",
    "WFWorkflowTypes": [],
}

output_path = "HelloWorld.shortcut"

with open(output_path, "wb") as f:
    plistlib.dump(shortcut, f, fmt=plistlib.FMT_BINARY)

print(f"Shortcut created: {output_path}")
print()
print("To use:")
print("  1. Transfer HelloWorld.shortcut to your iPhone/iPad/Mac")
print("     (AirDrop, iCloud Drive, email, or USB)")
print("  2. Tap/double-click the file to open it in the Shortcuts app")
print("  3. Tap 'Add Shortcut' to import it")
print("  4. Run the shortcut — it will display a 'Hello, World!' alert")
