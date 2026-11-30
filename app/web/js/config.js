// Settings for the gate build. The PostHog project key is public by design (it only lets
// a browser send events), so it is safe here. Database secrets live only in Vercel's
// environment variables, never in this file.
export const CONFIG = {
  // PostHog → Project settings → Project API key (starts with "phc_"). Empty = events only go to the console.
  POSTHOG_KEY: "phc_w6vTyrKR3jjgNEHc4pdvFMB5MLMhPR7EwySxGZn3sDmK",
  // "https://us.i.posthog.com" for a US project, "https://eu.i.posthog.com" for an EU project.
  POSTHOG_HOST: "https://us.i.posthog.com",
  // Defaults when the URL has no ?owner= / ?site=. Our own test record is o_test / site_test.
  DEFAULT_OWNER_ID: "o_demo",
  DEFAULT_SITE_ID: "site_demo",
  CAMERA_ID: "cam_1",
  // After "Resolved", wait this long before the same video can raise a new alert.
  NEW_ALERT_COOLDOWN_MS: 20000,
};
