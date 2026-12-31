# Contributing

## Setup

You need [uv](https://docs.astral.sh/uv/) and Docker.

```sh
cd backend
make install
make check
```

`make check` runs what CI runs: lint, format, types and tests. The tests start the PostGIS
container of `compose.yml`.

## Code rules

- Behaviour lives in classes. No module-level functions or variables.
- The constants of a module live in its `constants.py`, and nowhere else. A value used once
  that already reads clearly is written where it is used.
- One responsibility per file, class and method.
- No name starts with an underscore, except those Python or a library require.
- Names say what they hold. No abbreviations and no one, two or three letter names.
- Comments and docstrings only for what the code cannot say.
- Everything is in English: code, field names, routes, API answers, commits and repository
  documentation. The names an agency gives to its columns appear only in `constants.py`,
  beside ours.

In `frontend/` the rules are the same, with functions instead of classes: one component, hook
or idea per file, file names in snake_case, and every text a person reads in `src/locales`, in
Spanish and English. A feature lives in `src/modules/<name>` and the others use only what its
`index.ts` exports. Its [README](frontend/README.md) has the commands.

## Modules

A feature is a kernel module in `backend/src/qhawaq/modules/<name>`, registered in
`ModuleCatalog`. It holds only the files it needs: `module`, `router`, `service`,
`repository`, `models`, `schemas`, `domain`, `errors`, `config`, `constants` and `dependencies`.
A module imports only from the modules listed before it in the catalog.

## Database

Tables change through migrations in `backend/src/qhawaq/migrations`, never by hand. Store
geometries with `GeometryField`, in longitude and latitude (EPSG:4326).

## Dependencies

Before adding one, check its last release, usage, license and open advisories, and explain
in the pull request why it is needed.
