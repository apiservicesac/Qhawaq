#!/bin/sh
# Leaves ready the user of Martin and GeoServer, which reads the published schema and
# nothing else. It can run again at any time, also to change the password.
set -eu

psql --no-psqlrc --quiet --set=ON_ERROR_STOP=1 --set=password="$READER_PASSWORD" <<'SQL'
SELECT 'CREATE ROLE qhawaq_reader' WHERE NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'qhawaq_reader') \gexec
ALTER ROLE qhawaq_reader WITH LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE PASSWORD :'password';
ALTER ROLE qhawaq_reader SET default_transaction_read_only = on;
ALTER ROLE qhawaq_reader SET statement_timeout = '30s';
GRANT USAGE ON SCHEMA published TO qhawaq_reader;
GRANT SELECT ON ALL TABLES IN SCHEMA published TO qhawaq_reader;
ALTER DEFAULT PRIVILEGES IN SCHEMA published GRANT SELECT ON TABLES TO qhawaq_reader;
SQL
