# Production server

Everything behind one domain, with Traefik and Cloudflare in front. The web is not here:
Cloudflare builds and serves `frontend/`.

| Address | Service |
|---|---|
| `/v1`, `/docs`, `/mcp` | API |
| `/tiles` | Vector tiles, from Martin |
| `/geoserver/qhawaq/wms`, `/wfs` and `/ows` | GeoServer, without its administration |

## Start

The server needs Docker with Compose, 4 GB of memory and ports 80 and 443 free and open. In
Cloudflare, the domain points to the server through the proxy (orange cloud) and SSL/TLS is in
**Full** mode.

```sh
cd backend/deploy
cp .env.example .env      # the domain and a password for each line
docker compose up -d --build
```

Keep a copy of `.env` in a safe place: the database only opens with the password it was created with.

The first data take a few minutes. A source that fails meanwhile is tried again on its own:

```sh
docker compose ps
curl https://api.example.org/health/ready
curl https://api.example.org/v1/sources
```

## Past days

To fill the days before the server started, up to a year, once the first data have arrived:

```sh
docker compose run --detach --name qhawaq-past api qhawaq collect-past 2026-01-01
docker logs --follow qhawaq-past
docker rm qhawaq-past            # once it has finished
```

The [backend guide](../README.md#past-days) says what each agency still has. The warnings of a
year take about 5 GB of disk.

## Update

```sh
git pull
docker compose up -d --build
```

## Without the proxy of Cloudflare

Only the networks of Cloudflare may enter: anybody else gets a 403. If the domain points
straight to the server, remove `cloudflare` from the `middlewares` of `traefik/dynamic.yml` and set
`client_address_header = "x-real-ip"` in `config.toml`, which Traefik writes itself.

## When something fails

| What you see | What it means |
|---|---|
| 521 | Nothing listens on port 443: Traefik is not running or a firewall closes the port |
| 526 | There is no valid certificate yet. With SSL/TLS in Full mode it does not stop the site; `docker compose logs traefik` tells why |
| Endless redirects | SSL/TLS is in Flexible mode: change it to Full |
| 403 | The request did not come through Cloudflare |
