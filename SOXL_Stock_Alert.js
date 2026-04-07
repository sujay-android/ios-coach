// SOXL Stock Alert — Scriptable Script
// Run via Apple Shortcuts automation every 15 minutes.
// Shows a notification whenever SOXL moves up or down from the last check.
//
// Setup:
//   1. Install the Scriptable app (https://scriptable.app)
//   2. Paste this file into a new script named "SOXL Stock Alert"
//   3. Follow SOXL_Shortcut_Setup.md to wire up the 15-min automation

const SYMBOL = "SOXL";
const STORAGE_KEY = "soxl_last_price";
const CHANGE_THRESHOLD = 0.0; // alert on any movement (set e.g. 0.5 for ≥0.5%)

// ── Fetch current price from Yahoo Finance ────────────────────────────────────
async function fetchPrice(symbol) {
  const url = `https://query1.finance.yahoo.com/v8/finance/chart/${symbol}?interval=1m&range=1d`;
  const req = new Request(url);
  req.headers = {
    "User-Agent": "Mozilla/5.0",
  };
  const json = await req.loadJSON();
  const meta = json?.chart?.result?.[0]?.meta;
  if (!meta) throw new Error("Unexpected API response");
  // regularMarketPrice is the most-recent trade price
  return meta.regularMarketPrice;
}

// ── Persistent storage helpers (survives between runs) ────────────────────────
function loadLastPrice() {
  const fm = FileManager.local();
  const path = fm.joinPath(fm.documentsDirectory(), `${STORAGE_KEY}.json`);
  if (!fm.fileExists(path)) return null;
  try {
    const raw = fm.readString(path);
    return JSON.parse(raw); // { price, timestamp }
  } catch {
    return null;
  }
}

function saveLastPrice(price) {
  const fm = FileManager.local();
  const path = fm.joinPath(fm.documentsDirectory(), `${STORAGE_KEY}.json`);
  fm.writeString(path, JSON.stringify({ price, timestamp: Date.now() }));
}

// ── Notification helper ───────────────────────────────────────────────────────
async function notify(title, body) {
  const n = new Notification();
  n.title = title;
  n.body = body;
  n.sound = "default";
  await n.schedule();
}

// ── Main ──────────────────────────────────────────────────────────────────────
async function main() {
  let currentPrice;
  try {
    currentPrice = await fetchPrice(SYMBOL);
  } catch (err) {
    await notify(`${SYMBOL} Alert — Error`, `Could not fetch price: ${err.message}`);
    Script.complete();
    return;
  }

  const stored = loadLastPrice();

  if (stored === null) {
    // First run — just save the baseline price
    saveLastPrice(currentPrice);
    await notify(
      `${SYMBOL} Alert — Tracking started`,
      `Baseline price set at $${currentPrice.toFixed(2)}. Alerts will fire on next run.`
    );
    Script.complete();
    return;
  }

  const lastPrice = stored.price;
  const diff = currentPrice - lastPrice;
  const pctChange = (diff / lastPrice) * 100;
  const absPct = Math.abs(pctChange);

  if (absPct > CHANGE_THRESHOLD) {
    const direction = diff > 0 ? "▲ UP" : "▼ DOWN";
    const sign = diff > 0 ? "+" : "";
    const title = `${SYMBOL} ${direction} ${sign}${pctChange.toFixed(2)}%`;
    const body =
      `Now: $${currentPrice.toFixed(2)}  |  ` +
      `Prev: $${lastPrice.toFixed(2)}  |  ` +
      `Change: ${sign}$${diff.toFixed(2)}`;
    await notify(title, body);
  }

  // Always update stored price so next diff is relative to the last check
  saveLastPrice(currentPrice);
  Script.complete();
}

await main();
