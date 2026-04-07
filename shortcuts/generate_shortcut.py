#!/usr/bin/env python3
"""
Generates a Hello World iOS Shortcut (.shortcut) file.
Apple Shortcuts files are signed binary property lists (bplist).
This script creates the binary plist that can be AirDropped or
transferred to an iPhone/iPad and imported into the Shortcuts app.
"""

import plistlib

# Use is.workflow.actions.alert — the native iOS alert dialog action.
# It shows a title + message popup with an OK button.
actions = [
    {
        "WFWorkflowActionIdentifier": "is.workflow.actions.alert",
        "WFWorkflowActionParameters": {
            "WFAlertActionMessage": {
                "Value": {
                    "attachmentsByRange": {},
                    "string": "Hello, World!",
                },
                "WFSerializationType": "WFTextTokenString",
            },
            "WFAlertActionTitle": "Hello World",
            "WFAlertActionCancelButtonShown": False,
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
    # Restricts the shortcut to iPhone and iPad only
    "WFWorkflowTypes": ["iPhone", "iPad"],
}

output_path = "HelloWorld.shortcut"

with open(output_path, "wb") as f:
    plistlib.dump(shortcut, f, fmt=plistlib.FMT_BINARY)

print(f"iOS Shortcut created: {output_path}")
print()
print("To use:")
print("  1. Transfer HelloWorld.shortcut to your iPhone or iPad")
print("     (AirDrop, iCloud Drive, email, or USB)")
print("  2. Tap the file to open it in the Shortcuts app")
print("  3. Tap 'Add Shortcut' to import it")
print("  4. Run the shortcut — it will show a 'Hello, World!' alert dialog")
