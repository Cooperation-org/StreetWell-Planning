/**
 * Download all Zoho Creator reports as CSV across all applications.
 *
 * Required env vars:
 *   ZOHO_CLIENT_ID
 *   ZOHO_CLIENT_SECRET
 *   ZOHO_REFRESH_TOKEN
 *   ZOHO_CREATOR_OWNER     (account owner / username used in API path)
 *
 * Optional:
 *   ZOHO_DC                (default: com) e.g. com, eu, in, com.au, jp
 *   OUT_DIR                (default: ./creator_csvs)
 */

// Load environment variables from .env file if it exists
require("dotenv").config();

const axios = require("axios");
const fs = require("fs");
const path = require("path");

const ZOHO_DC = process.env.ZOHO_DC || "com";
const CLIENT_ID = process.env.ZOHO_CLIENT_ID;
const CLIENT_SECRET = process.env.ZOHO_CLIENT_SECRET;
const REFRESH_TOKEN = process.env.ZOHO_REFRESH_TOKEN;
const OWNER = process.env.ZOHO_CREATOR_OWNER;
const OUT_DIR = process.env.OUT_DIR || path.join(process.cwd(), "creator_csvs");

function requireEnv(name, value) {
  if (!value) {
    console.error(`Missing env var: ${name}`);
    process.exit(1);
  }
}

requireEnv("ZOHO_CLIENT_ID", CLIENT_ID);
requireEnv("ZOHO_CLIENT_SECRET", CLIENT_SECRET);
requireEnv("ZOHO_REFRESH_TOKEN", REFRESH_TOKEN);
requireEnv("ZOHO_CREATOR_OWNER", OWNER);

const ACCOUNTS_BASE = `https://accounts.zoho.${ZOHO_DC}`;
const CREATOR_API_BASE = `https://creator.zoho.com/api/v2`; // Creator API base is typically creator.zoho.com

async function getAccessToken() {
  const url = `${ACCOUNTS_BASE}/oauth/v2/token`;
  const params = {
    refresh_token: REFRESH_TOKEN,
    client_id: CLIENT_ID,
    client_secret: CLIENT_SECRET,
    grant_type: "refresh_token",
  };

  const resp = await axios.post(url, null, { params, timeout: 30000 });
  const token = resp?.data?.access_token;

  if (!token) {
    throw new Error(`Could not fetch access_token. Response: ${JSON.stringify(resp.data)}`);
  }
  return token;
}

function authHeaders(accessToken) {
  return { Authorization: `Zoho-oauthtoken ${accessToken}` };
}

function safeName(s) {
  return String(s || "")
    .trim()
    .replace(/[\/\\?%*:|"<>]/g, "_")
    .replace(/\s+/g, "_");
}

async function getJson(accessToken, url) {
  const resp = await axios.get(url, { headers: authHeaders(accessToken), timeout: 30000 });
  return resp.data;
}

async function downloadCsv(accessToken, url, outFile) {
  const resp = await axios.get(url, {
    headers: {
      ...authHeaders(accessToken),
      Accept: "text/csv",
    },
    responseType: "arraybuffer",
    timeout: 120000,
  });

  fs.mkdirSync(path.dirname(outFile), { recursive: true });
  fs.writeFileSync(outFile, Buffer.from(resp.data));
}

async function main() {
  fs.mkdirSync(OUT_DIR, { recursive: true });

  console.log("Getting access token...");
  const accessToken = await getAccessToken();
  console.log("Access token OK.");

  console.log("Listing applications...");
  const appsUrl = `${CREATOR_API_BASE}/applications`;
  const appsData = await getJson(accessToken, appsUrl);

  // Creator sometimes returns { applications: [...] }
  const apps = appsData.applications || appsData.apps || [];
  console.log(`Found ${apps.length} apps.`);

  let totalReports = 0;
  let downloaded = 0;
  let failed = 0;

  for (const app of apps) {
    const appLinkName =
      app.link_name || app.linkName || app.api_name || app.apiName || app.app_name || app.appName;

    if (!appLinkName) continue;

    const appFolder = path.join(OUT_DIR, safeName(appLinkName));
    fs.mkdirSync(appFolder, { recursive: true });

    console.log(`\n=== App: ${appLinkName} ===`);
    const reportsUrl = `${CREATOR_API_BASE}/${encodeURIComponent(OWNER)}/${encodeURIComponent(appLinkName)}/reports`;

    let reportsData;
    try {
      reportsData = await getJson(accessToken, reportsUrl);
    } catch (e) {
      console.warn(
        `Could not list reports for app "${appLinkName}". ` +
          `(${e?.response?.status || ""}) ${JSON.stringify(e?.response?.data || e.message)}`
      );
      failed++;
      continue;
    }

    const reports = reportsData.reports || [];
    totalReports += reports.length;
    console.log(`Reports found: ${reports.length}`);

    for (const rpt of reports) {
      const reportLinkName = rpt.link_name || rpt.linkName;
      const reportDisplayName = rpt.display_name || rpt.displayName || reportLinkName;

      if (!reportLinkName) continue;

      const csvUrl = `${CREATOR_API_BASE}/${encodeURIComponent(OWNER)}/${encodeURIComponent(appLinkName)}/report/${encodeURIComponent(reportLinkName)}`;
      const outFile = path.join(appFolder, `${safeName(reportLinkName)}.csv`);

      try {
        await downloadCsv(accessToken, csvUrl, outFile);
        downloaded++;
        console.log(`  ✅ ${reportDisplayName} -> ${outFile}`);
      } catch (e) {
        failed++;
        console.warn(
          `  ❌ Failed ${appLinkName}/${reportLinkName}. ` +
            `(${e?.response?.status || ""}) ${JSON.stringify(e?.response?.data || e.message)}`
        );
      }
    }
  }

  console.log("\n==== Summary ====");
  console.log(`Apps: ${apps.length}`);
  console.log(`Reports found: ${totalReports}`);
  console.log(`Downloaded: ${downloaded}`);
  console.log(`Failed: ${failed}`);
  console.log(`Output folder: ${OUT_DIR}`);
}

main().catch((err) => {
  console.error("\nFatal error:", err?.response?.data || err.message || err);
  process.exit(1);
});
