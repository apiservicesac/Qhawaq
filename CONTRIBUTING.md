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

- Behaviour lives in classes. No module-level functions, variables or constants: a constant
  is an attribute of the class that owns it.
- One responsibility per file, class and method.
- No name starts with an underscore, except those Python or a library require.
- Names say what they hold. No abbreviations and no one, two or three letter names.
- Comments and docstrings only for what the code cannot say.
- Code, commits and repository documentation are in English.

## Modules

A feature is a kernel module in `backend/src/qhawaq/modules/<name>`, registered in
`ModuleCatalog`. It holds only the files it needs: `module`, `router`, `service`,
`repository`, `models`, `schemas`, `domain`, `errors`, `config` and `dependencies`.
A module imports only from the modules listed before it in the catalog.

## Database

Tables change through migrations in `backend/src/qhawaq/migrations`, never by hand. Store
geometries with `GeometryField`, in longitude and latitude (EPSG:4326).

## Dependencies

Before adding one, check its last release, usage, license and open advisories, and explain
in the pull request why it is needed.
