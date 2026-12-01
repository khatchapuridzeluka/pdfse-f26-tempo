// Settings for the gate build. The PostHog project key is public by design (it only lets
// a browser send events), so it is safe here. Database secrets live only in Vercel's
// environment variables, never in this file.
export const CONFIG = {
  // PostHog → Project settings → Project API key (starts with "phc_"). Empty = events only go to the console.
  POSTHOG_KEY: "phc_w6vTyrKR3jjgNEHc4pdvFMB5MLMhPR7EwySxGZn3sDmK",
  // "https://us.i.posthog.com" for a US project, "https://eu.i.posthog.com" for an EU project.
  POSTHOG_HOST: "https://us.i.posthog.com",
  // When the URL has no ?owner= / ?site=, each phone gets its own random code with these prefixes
  // (made once, kept in the browser). Our own test record is ?owner=o_test&site=site_test.
  DEVICE_OWNER_PREFIX: "o_",
  DEVICE_SITE_PREFIX: "site_",
  CAMERA_ID: "cam_1",
  // After "Resolved", wait this long before the same video can raise a new alert.
  NEW_ALERT_COOLDOWN_MS: 20000,
};
