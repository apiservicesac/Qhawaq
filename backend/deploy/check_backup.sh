#!/bin/sh
# Restores the last copy into a temporary database, which must succeed whole, and shows the
# rows of each table beside those of the live one, which goes on collecting meanwhile.
set -eu

copy=$(find /var/lib/qhawaq/backups -name '*.dump' | sort | tail -n 1)
restored=qhawaq_restored_copy
trap 'dropdb --if-exists --force "$restored"' EXIT

dropdb --if-exists --force "$restored"
createdb "$restored"
pg_restore --exit-on-error --no-owner --dbname="$restored" "$copy"

for table in $(psql --no-psqlrc -At --dbname="$restored" -c "SELECT tablename FROM pg_tables WHERE schemaname = 'public' ORDER BY 1"); do
    copied=$(psql --no-psqlrc -At --dbname="$restored" -c "SELECT count(*) FROM \"$table\"")
    live=$(psql --no-psqlrc -Atc "SELECT count(*) FROM \"$table\"")
    echo "$table: $copied rows restored, $live live"
done
echo "$copy restored whole"
