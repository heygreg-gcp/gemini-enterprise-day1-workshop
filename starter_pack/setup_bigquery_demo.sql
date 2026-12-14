-- ============================================================================
-- Gemini Day 1 Value Workshop — Optional BigQuery Demo Dataset Setup (Add-On 1)
-- ============================================================================
-- Creates a least-privilege pilot dataset copying Google's public
-- `bigquery-public-data.thelook_ecommerce` retail tables into your customer
-- billing project with a 30-day automatic table expiration TTL.
--
-- STEP 1 (Admin bash): Enable BigQuery APIs + managed remote MCP endpoint,
-- and grant the three minimal PROJECT-LEVEL roles (never grant dataViewer at
-- project scope!).
--
--   export BILLING_PROJECT_ID="your-gcp-project-id"
--   # Track A (Google Workspace / Cloud Identity group):
--   export MEMBER="group:gemini-workshop@example.com"
--   # Track B (Workforce Identity Federation — Entra ID / Okta):
--   # Use your Entra Group Object ID GUID (not display name or email):
--   # export MEMBER="principalSet://iam.googleapis.com/locations/global/workforcePools/YOUR_POOL_ID/group/YOUR_ENTRA_GROUP_OBJECT_ID_GUID"
--
--   gcloud services enable bigquery.googleapis.com --project="$BILLING_PROJECT_ID"
--   gcloud beta services mcp enable bigquery.googleapis.com --project="$BILLING_PROJECT_ID"
--   for ROLE in roles/bigquery.jobUser roles/mcp.toolUser roles/serviceusage.serviceUsageConsumer; do
--     gcloud projects add-iam-policy-binding "$BILLING_PROJECT_ID" \
--       --member="$MEMBER" --role="$ROLE" --condition=None
--   done
--
-- STEP 2 (Run this SQL script): Replace `your-gcp-project-id` and group email
-- below, then execute with Standard SQL and explicit US location:
--   bq query --project_id="$BILLING_PROJECT_ID" --location=US --use_legacy_sql=false < setup_bigquery_demo.sql
--
-- STEP 3 (Workforce Identity Federation ONLY — Dataset-scoped dataViewer):
-- BigQuery SQL GRANT does NOT accept `principalSet://` identifiers. For WIF
-- tenants, comment out the SQL GRANT statement below and grant
-- `roles/bigquery.dataViewer` on ONLY `workshop_retail_demo` via:
--   Option A (Console): BigQuery > workshop_retail_demo > Sharing > Permissions > Add principal
--   Option B (CLI with jq):
--     bq show --format=prettyjson "${BILLING_PROJECT_ID}:workshop_retail_demo" > ds.json
--     jq --arg m "$MEMBER" '.access += [{"role":"roles/bigquery.dataViewer","iamMember":$m}]' ds.json > ds_updated.json
--     bq update --source ds_updated.json "${BILLING_PROJECT_ID}:workshop_retail_demo"
--
-- STEP 4 (Optional FinOps guardrail — dedicated pilot project ONLY):
-- In Google Cloud Console under IAM & Admin > Quotas & System Limits (requires
-- roles/servicemanagement.quotaAdmin), set BigQuery "Query usage per day per user"
-- (metric: QueryUsagePerUserPerDay) to 50 GB. WARNING: This quota applies to EVERY
-- user AND service account in the project—never apply a low cap to a shared
-- production project running ETL or BI pipelines.
--
-- STEP 5 (Post-workshop full teardown):
--   bq rm -r -f -d "${BILLING_PROJECT_ID}:workshop_retail_demo"
--   for ROLE in roles/bigquery.jobUser roles/mcp.toolUser roles/serviceusage.serviceUsageConsumer; do
--     gcloud projects remove-iam-policy-binding "$BILLING_PROJECT_ID" \
--       --member="$MEMBER" --role="$ROLE"
--   done
--   # Optional: disable the BigQuery MCP endpoint if no longer needed:
--   # gcloud beta services mcp disable bigquery.googleapis.com --project="$BILLING_PROJECT_ID"
-- ============================================================================

CREATE SCHEMA IF NOT EXISTS `your-gcp-project-id.workshop_retail_demo`
OPTIONS(
  location = 'US',
  description = 'Synthetic retail analytics dataset for Gemini Day 1 value workshop (auto-expires in 30 days)',
  default_table_expiration_days = 30
);

-- Enforce 30-day TTL even if the schema already existed prior to running this script:
ALTER SCHEMA `your-gcp-project-id.workshop_retail_demo`
SET OPTIONS(default_table_expiration_days = 30);

-- Least-privilege DATASET-LEVEL read access for Cloud Identity groups (Track A).
-- Track B (Workforce Identity Federation): comment out this GRANT and follow STEP 3 above.
GRANT `roles/bigquery.dataViewer`
ON SCHEMA `your-gcp-project-id.workshop_retail_demo`
TO "group:gemini-workshop@example.com";

CREATE OR REPLACE TABLE `your-gcp-project-id.workshop_retail_demo.orders` AS
SELECT * FROM `bigquery-public-data.thelook_ecommerce.orders`;

CREATE OR REPLACE TABLE `your-gcp-project-id.workshop_retail_demo.order_items` AS
SELECT * FROM `bigquery-public-data.thelook_ecommerce.order_items`;

CREATE OR REPLACE TABLE `your-gcp-project-id.workshop_retail_demo.products` AS
SELECT * FROM `bigquery-public-data.thelook_ecommerce.products`;

CREATE OR REPLACE TABLE `your-gcp-project-id.workshop_retail_demo.users` AS
SELECT * FROM `bigquery-public-data.thelook_ecommerce.users`;

-- Optional (~2.4M rows; uncomment only if your cohort plans to query web clickstream events):
-- CREATE OR REPLACE TABLE `your-gcp-project-id.workshop_retail_demo.events` AS
-- SELECT * FROM `bigquery-public-data.thelook_ecommerce.events`;
