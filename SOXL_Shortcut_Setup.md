# SOXL Stock Alert — Setup Guide

Get a notification every 15 minutes whenever SOXL moves up or down.

---

## Requirements

| App | Where to get it |
|-----|----------------|
| **Scriptable** | [App Store](https://apps.apple.com/app/scriptable/id1405459188) — free |
| **Shortcuts** | Built into iOS 13+ |

---

## Step 1 — Add the script to Scriptable

1. Open **Scriptable**.
2. Tap **+** (top-right) to create a new script.
3. Paste the entire contents of `SOXL_Stock_Alert.js` into the editor.
4. Tap the script name at the top and rename it to exactly:
   ```
   SOXL Stock Alert
   ```
5. Tap **Done**.
6. Run the script once manually (▶ button) to set the baseline price.
   You should see a "Tracking started" notification.

---

## Step 2 — Create the Apple Shortcut

1. Open the **Shortcuts** app.
2. Tap **+** to create a new shortcut.
3. Tap **Add Action** and search for **"Scriptable"**.
4. Select **Run Script**.
5. In the action block:
   - **Script** → pick `SOXL Stock Alert`
   - **Run in App** → toggle **OFF** (runs silently in background)
   - **Show When Run** → toggle **OFF**
6. Tap the shortcut name (top-center) and rename it to `SOXL Stock Alert`.
7. Tap **Done**.

---

## Step 3 — Set up the 15-minute automation

> iOS only supports time-based automation at set clock times, not arbitrary
> intervals. The workaround is to add **four triggers** (every hour at :00, :15,
> :30, :45). This effectively fires every 15 minutes.

1. In Shortcuts, open the **Automation** tab (bottom).
2. Tap **+** → **Create Personal Automation**.
3. Select **Time of Day**.
4. Set **Time** to `12:00 AM`, repeat **Daily**.
5. Tap **Next** → **Add Action** → search **Shortcuts** → **Run Shortcut**.
6. Set the shortcut to `SOXL Stock Alert`.
7. Tap **Next**.
8. Toggle **Ask Before Running** → **OFF** (confirm "Don't Ask").
9. Tap **Done**.
10. **Repeat steps 2–9** three more times for:
    - `12:15 AM` Daily
    - `12:30 AM` Daily
    - `12:45 AM` Daily
11. Continue adding automations for every hour of the day at `:00`, `:15`,
    `:30`, `:45` — or use the shortcut below to cover all 96 daily slots.

### Faster way — bulk-create via Shortcuts

Instead of 96 manual automations you can run the **"Add 15-min Automation"
helper shortcut** (optional):

1. In Shortcuts, create a new shortcut named `Add 15-min Automation`.
2. Add a **Repeat** action, count = `96`.
3. Inside the loop:
   - Add a **Calculate** action: `Repeat Index − 1` → store in `Slot`
   - Calculate `Slot × 15` minutes → convert to hours/minutes
   - Add **Add New Automation** → Time of Day → use the computed time
   - Set it to run `SOXL Stock Alert` without asking
4. Run it once — it creates all 96 daily triggers automatically.

> **Note:** iOS may batch background automations during low-power periods.
> For the most reliable alerts keep your iPhone plugged in or charging.

---

## Customisation

Open `SOXL_Stock_Alert.js` in Scriptable and edit the constants at the top:

| Constant | Default | Meaning |
|----------|---------|---------|
| `SYMBOL` | `"SOXL"` | Any Yahoo Finance ticker |
| `CHANGE_THRESHOLD` | `0.0` | Minimum % move to trigger alert (`0` = any move, `0.5` = only ≥0.5%) |

---

## How it works

```
Every 15 min
     │
     ▼
Fetch SOXL price  ──error──▶  notify "Error"
     │
     ▼
Compare with last stored price
     │
  ┌──┴──────────────────────────────┐
  │ |change| > CHANGE_THRESHOLD?    │
  │  YES → notify ▲/▼ with %        │
  │  NO  → silent update            │
  └──────────────────────────────────┘
     │
     ▼
Save current price for next run
```

Price data is sourced from **Yahoo Finance** (no API key required).
Prices are stored locally on-device in Scriptable's Documents folder.
