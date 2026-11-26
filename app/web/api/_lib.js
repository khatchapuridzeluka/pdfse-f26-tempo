// Shared by the api/ functions: the database and server-side PostHog capture.
// Files starting with "_" are not turned into endpoints by Vercel.

import { neon } from "@neondatabase/serverless";
import { CONFIG } from "../js/config.js";

export const sql = process.env.DATABASE_URL ? neon(process.env.DATABASE_URL) : null;

let ready = null;

/** Creates the alerts table on first use. One open alert per camera is enforced by the database. */
export function ensureTable() {
  ready ??= (async () => {
    await sql`
      create table if not exists alerts (
        id text primary key,
        owner_id text not null,
        site_id text not null,
        camera_id text not null,
        violation_type text not null default 'no_helmet',
        people_in_view integer,
        seconds_confirmed real,
        status text not null default 'open' check (status in ('open', 'resolved')),
        created_at timestamptz not null default now(),
        resolved_at timestamptz
      )`;
    await sql`
      create unique index if not exists one_open_alert_per_camera
        on alerts (site_id, camera_id) where status = 'open'`;
  })();
  return ready;
}

/** Sends one event to PostHog from the server, after the database write it describes. */
export async function capture(event, ownerId, properties, host) {
  // The project key is public (the browser sends it too), so js/config.js is the fallback.
  const key = process.env.POSTHOG_KEY || CONFIG.POSTHOG_KEY;
  if (!key) return;
  const apiHost = process.env.POSTHOG_HOST || CONFIG.POSTHOG_HOST;
  try {
    await fetch(`${apiHost}/i/v0/e/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        api_key: key,
        event,
        distinct_id: ownerId,
        properties: { owner_id: ownerId, ...properties, $host: host, fired_by: "server" },
        timestamp: new Date().toISOString(),
      }),
    });
  } catch (e) {
    console.error(`PostHog capture failed for ${event}`, e);
  }
}

const ID = /^[A-Za-z0-9_-]{1,64}$/;

/** Our own ids only (o_…, site_…, a_…): never free text, so nothing personal reaches the database. */
export function cleanId(value) {
  return typeof value === "string" && ID.test(value) ? value : null;
}
