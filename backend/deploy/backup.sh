#!/bin/sh
# Keeps a daily copy of the database for the last days. It looks every quarter of an hour
# whether the last copy is a day old, so a restart neither skips a copy nor repeats it, and
# a new installation has collected its data before the first one. With `once`, it copies now.
set -eu

directory=/var/lib/qhawaq/backups
mkdir -p "$directory"

# Without the permissions of the user of Martin and GeoServer, which a new server does not have
# yet and create_reader.sh gives back.
# Joined with && because inside a condition the shell would go on after a failure.
copy_database() {
    copy="$directory/qhawaq_$(date -u +%Y%m%dT%H%M%SZ).dump"
    rm -f "$directory"/*.incomplete &&
        pg_dump --format=custom --no-privileges --file="$copy.incomplete" &&
        pg_restore --list "$copy.incomplete" > /dev/null &&
        mv "$copy.incomplete" "$copy" &&
        find "$directory" -name '*.dump' -mtime "+$KEEP_DAYS" -delete &&
        echo "copied to $copy"
}

if [ "${1:-}" = once ]; then
    copy_database
    exit
fi

while sleep 900; do
    if [ -z "$(find "$directory" -name '*.dump' -mmin -1440)" ]; then
        copy_database || echo "the copy failed and will be tried again" >&2
    fi
done
