// POST /api/alerts
//   { action: "create", owner_id, site_id, camera_id, alert_id, people_in_view, seconds_confirmed }
//     Inserts an open alert, then fires system_detects_violation and system_sends_alert.
//     If the camera already has an open alert (or this alert_id was already saved, e.g. a retry),
//     nothing is inserted and no event fires: this is the guard against the double fire
//     predicted in 03-build/analytics/event-schema.md. The reply then carries that open alert
//     (open_alert), so a phone that was reloaded can show it again and the owner can resolve it.
//   { action: "resolve", owner_id, alert_id }
//     Marks the alert resolved, then fires owner_resolves_alert. Tapping twice changes nothing.

import { sql, ensureTable, capture, cleanId } from "./_lib.js";

export default async function handler(req, res) {
  if (req.method !== "POST") return res.status(405).json({ error: "POST only" });
  if (!sql) return res.status(503).json({ error: "DATABASE_URL is not set" });
  await ensureTable();

  const body = typeof req.body === "string" ? JSON.parse(req.body || "{}") : req.body || {};
  const host = req.headers.host || "";
  const ownerId = cleanId(body.owner_id);
  const alertId = cleanId(body.alert_id);
  if (!ownerId || !alertId) return res.status(400).json({ error: "owner_id and alert_id are required" });

  if (body.action === "create") {
    const siteId = cleanId(body.site_id);
    const cameraId = cleanId(body.camera_id);
    if (!siteId || !cameraId) return res.status(400).json({ error: "site_id and camera_id are required" });
    const people = Number.isInteger(body.people_in_view) ? body.people_in_view : null;
    const seconds = typeof body.seconds_confirmed === "number" ? body.seconds_confirmed : null;

    const rows = await sql`
      insert into alerts (id, owner_id, site_id, camera_id, violation_type, people_in_view, seconds_confirmed)
      values (${alertId}, ${ownerId}, ${siteId}, ${cameraId}, 'no_helmet', ${people}, ${seconds})
      on conflict do nothing
      returning created_at`;
    if (rows.length === 0) {
      // Without this the open alert is lost after a reload: the screen keeps showing
      // NO HELMET DETECTED, but no card ever comes back and nothing can be resolved (eval run 1).
      const open = await sql`
        select id, created_at, people_in_view from alerts
        where owner_id = ${ownerId} and site_id = ${siteId} and camera_id = ${cameraId} and status = 'open'
        order by created_at desc
        limit 1`;
      return res.status(200).json({ created: false, open_alert: open[0] || null });
    }

    await capture("system_detects_violation", ownerId, {
      site_id: siteId,
      camera_id: cameraId,
      alert_id: alertId,
      violation_type: "no_helmet",
      people_in_view: people,
      seconds_confirmed: seconds,
    }, host);
    // The alert is returned to the owner's screen in this same response (no Telegram in this build).
    await capture("system_sends_alert", ownerId, {
      site_id: siteId,
      alert_id: alertId,
      channel: "screen",
      delivered: true,
      seconds_since_detect: 0,
    }, host);
    return res.status(200).json({ created: true, created_at: rows[0].created_at });
  }

  if (body.action === "resolve") {
    const rows = await sql`
      update alerts set status = 'resolved', resolved_at = now()
      where id = ${alertId} and owner_id = ${ownerId} and status = 'open'
      returning site_id, extract(epoch from (resolved_at - created_at)) as seconds_open`;
    if (rows.length === 0) return res.status(200).json({ resolved: false });

    await capture("owner_resolves_alert", ownerId, {
      site_id: rows[0].site_id,
      alert_id: alertId,
      minutes_since_alert: Math.round((Number(rows[0].seconds_open) / 60) * 10) / 10,
    }, host);
    return res.status(200).json({ resolved: true });
  }

  return res.status(400).json({ error: "action must be create or resolve" });
}
