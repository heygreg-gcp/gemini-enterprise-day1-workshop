-- ============================================================================
-- Gemini Day 1 Value Workshop — Optional BigQuery Demo Dataset Setup (Day 2A, Module 1)
-- ============================================================================
-- Creates a least-privilege pilot dataset copying Google's public
-- `bigquery-public-data.thelook_ecommerce` retail tables into a DEDICATED,
-- ISOLATED pilot Google Cloud project (never a shared production project) with
-- a 30-day automatic table expiration TTL and time-bounded IAM bindings.
--
-- STEP 1 (Admin bash): Enable the BigQuery API (enabling bigquery.googleapis.com
-- automatically activates the managed remote MCP endpoint; the older
-- `gcloud beta services mcp enable` command was removed in Cloud SDK 581.0.0)
-- and grant the three minimal PROJECT-LEVEL roles with a time-bounded expiry
-- condition (never grant dataViewer at project scope, and never use a permanent
-- `--condition=None` binding for a temporary pilot!).
--
--   export BILLING_PROJECT_ID="your-dedicated-pilot-gcp-project-id"
--   export PILOT_EXPIRY_UTC="2027-01-15T00:00:00Z"  # Adjust to pilot end date
--   # Track A (Google Workspace / Cloud Identity group):
--   export MEMBER="group:gemini-workshop@example.com"
--   # Track B (Workforce Identity Federation — Entra ID / Okta):
--   # Use your Entra Group Object ID GUID (not display name or email):
--   # export MEMBER="principalSet://iam.googleapis.com/locations/global/workforcePools/YOUR_POOL_ID/group/YOUR_ENTRA_GROUP_OBJECT_ID_GUID"
--
--   gcloud services enable bigquery.googleapis.com --project="$BILLING_PROJECT_ID"
--   for ROLE in roles/bigquery.jobUser roles/mcp.toolUser roles/serviceusage.serviceUsageConsumer; do
--     gcloud projects add-iam-policy-binding "$BILLING_PROJECT_ID" \
--       --member="$MEMBER" --role="$ROLE" \
--       --condition="expression=request.time < timestamp('${PILOT_EXPIRY_UTC}'),title=workshop-pilot-expiry,description=Auto-expires temporary Gemini workshop pilot BigQuery access"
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
--     rm -f ds.json ds_updated.json
--
-- STEP 4 (MANDATORY FinOps guardrail — dedicated isolated pilot project ONLY):
-- In Google Cloud Console under IAM & Admin > Quotas & System Limits (requires
-- roles/servicemanagement.quotaAdmin), cap BigQuery "Query usage per day per
-- user" (metric: QueryUsagePerUserPerDay) at 50 GB in your dedicated pilot
-- project. WARNING: This quota applies to EVERY user AND service account in
-- the project—always isolate workshop pilots in a dedicated project and never
-- apply a low cap to a shared production project running ETL or BI pipelines.
--
-- STEP 5 (Post-workshop full teardown):
--   bq rm -r -f -d "${BILLING_PROJECT_ID}:workshop_retail_demo"
--   for ROLE in roles/bigquery.jobUser roles/mcp.toolUser roles/serviceusage.serviceUsageConsumer; do
--     gcloud projects remove-iam-policy-binding "$BILLING_PROJECT_ID" \
--       --member="$MEMBER" --role="$ROLE" \
--       --condition="expression=request.time < timestamp('${PILOT_EXPIRY_UTC}'),title=workshop-pilot-expiry,description=Auto-expires temporary Gemini workshop pilot BigQuery access"
--   done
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

-- Least-privilege DATASET-LEVEL read access:
-- Track A (Cloud Identity group): Uncomment the three lines below and replace
-- BOTH `your-gcp-project-id` and `gemini-workshop@example.com` with your real
-- dedicated pilot project ID and Workshop User Group email.
-- Track B (Workforce Identity Federation): Leave commented out and run STEP 3 above.
-- GRANT `roles/bigquery.dataViewer`
-- ON SCHEMA `your-gcp-project-id.workshop_retail_demo`
-- TO "group:gemini-workshop@example.com";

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
