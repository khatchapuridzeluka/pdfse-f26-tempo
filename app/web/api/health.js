// GET /api/health: tells the page whether the database is set up (server mode).
import { sql, ensureTable } from "./_lib.js";

export default async function handler(req, res) {
  if (!sql) return res.status(200).json({ ok: false, reason: "DATABASE_URL is not set" });
  try {
    await ensureTable();
    return res.status(200).json({ ok: true });
  } catch (e) {
    console.error(e);
    return res.status(200).json({ ok: false, reason: "database not reachable" });
  }
}
