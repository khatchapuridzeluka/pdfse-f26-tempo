// Events and alerts. Names and properties are copied from 03-build/analytics/event-schema.md.
//
// Two modes, picked once at start:
// - server: deployed on Vercel with api/ and a Neon database. Alerts are rows in `alerts`, and the
//   server fires system_detects_violation, system_sends_alert and owner_resolves_alert after the
//   database write, so PostHog and the database can be reconciled (gate rung 4).
// - local: any static host (GitHub Pages, python -m http.server). No database; the browser fires
//   every event itself. Good for trying the detector, not for the reconcile.

import { CONFIG } from "./config.js";

const params = new URLSearchParams(location.search);

/**
 * A random code for this phone, made on the first visit and kept in its browser storage, so each
 * visitor gets their own owner and site. With one shared default, an alert nobody resolved blocked
 * every new visitor (one open alert per site and camera). The code is random: it says nothing
 * about the person. If storage is blocked (private mode), the code lasts for this visit only.
 */
function deviceCode(key, prefix) {
  const fresh = () => prefix + Math.random().toString(36).slice(2, 12);
  try {
    let code = localStorage.getItem(key);
    if (!code) {
      code = fresh();
      localStorage.setItem(key, code);
    }
    return code;
  } catch {
    return fresh();
  }
}

export const OWNER_ID = params.get("owner") || deviceCode("tempo_owner_id", CONFIG.DEVICE_OWNER_PREFIX);
export const SITE_ID = params.get("site") || deviceCode("tempo_site_id", CONFIG.DEVICE_SITE_PREFIX);

let serverMode = false;

/** Sends one event to PostHog. Never put a name, phone number, photo or message text in `properties`. */
export function capture(event, properties = {}) {
  const props = {
    owner_id: OWNER_ID,
    site_id: SITE_ID,
    ...properties,
    $host: location.host,
    $current_url: location.origin + location.pathname,
    fired_by: "browser",
  };
  console.info("[event]", event, props);
  if (!CONFIG.POSTHOG_KEY) return;
  fetch(`${CONFIG.POSTHOG_HOST}/i/v0/e/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      api_key: CONFIG.POSTHOG_KEY,
      event,
      distinct_id: OWNER_ID,
      properties: props,
      timestamp: new Date().toISOString(),
    }),
    keepalive: true,
  }).catch((e) => console.warn("PostHog capture failed", e));
}

/** True when this page is served with the api/ functions (Vercel + Neon). */
export async function detectServer() {
  try {
    const r = await fetch("api/health", { cache: "no-store" });
    serverMode = r.ok && (await r.json()).ok === true;
  } catch {
    serverMode = false;
  }
  console.info(`[mode] ${serverMode ? "server (database + server events)" : "local (browser events only)"}`);
  return serverMode;
}

export const isServerMode = () => serverMode;

function newAlertId() {
  return `a_${Date.now().toString(36)}${Math.random().toString(36).slice(2, 6)}`;
}

/**
 * Opens an alert for a confirmed no-helmet violation. Returns the alert, or null when the camera
 * already has an open alert (one open alert per camera, as in the architecture).
 */
export async function createAlert({ peopleInView, secondsConfirmed }) {
  const alert = {
    id: newAlertId(),
    createdAt: Date.now(),
    peopleInView,
    secondsConfirmed,
  };
  const base = {
    camera_id: CONFIG.CAMERA_ID,
    alert_id: alert.id,
    violation_type: "no_helmet",
    people_in_view: peopleInView,
    seconds_confirmed: secondsConfirmed,
  };

  if (serverMode) {
    const r = await fetch("api/alerts", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ action: "create", owner_id: OWNER_ID, site_id: SITE_ID, ...base }),
    });
    if (!r.ok) throw new Error(`api/alerts create: ${r.status}`);
    const data = await r.json();
    if (!data.created) {
      // The camera already has an open alert, e.g. the page was reloaded before it was resolved.
      // Show that one again instead of a new one, so the owner can still open and resolve it.
      if (!data.open_alert) return null;
      alert.id = data.open_alert.id;
      alert.createdAt = Date.parse(data.open_alert.created_at) || alert.createdAt;
      if (Number.isInteger(data.open_alert.people_in_view)) alert.peopleInView = data.open_alert.people_in_view;
      return alert;
    }
    alert.createdAt = Date.parse(data.created_at) || alert.createdAt;
    return alert;
  }

  capture("system_detects_violation", base);
  capture("system_sends_alert", { alert_id: alert.id, channel: "screen", delivered: true, seconds_since_detect: 0 });
  return alert;
}

export function minutesSince(alert) {
  return Math.round(((Date.now() - alert.createdAt) / 60000) * 10) / 10;
}

/** Owner opened the alert. Fired from the browser in both modes, as the schema says. */
export function viewAlert(alert) {
  capture("owner_views_alert", { alert_id: alert.id, minutes_since_alert: minutesSince(alert), source: "list" });
}

/** Owner tapped Resolved: the north star event. */
export async function resolveAlert(alert) {
  if (serverMode) {
    const r = await fetch("api/alerts", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ action: "resolve", owner_id: OWNER_ID, site_id: SITE_ID, alert_id: alert.id }),
    });
    if (!r.ok) throw new Error(`api/alerts resolve: ${r.status}`);
    return;
  }
  capture("owner_resolves_alert", { alert_id: alert.id, minutes_since_alert: minutesSince(alert) });
}
