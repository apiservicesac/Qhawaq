# Qhawaq for AI assistants

Qhawaq speaks the [Model Context Protocol](https://modelcontextprotocol.io) at `/mcp`, so an
assistant can answer about the climate and the natural hazards of Peru with its data. It only
reads and needs no key. The examples use the address of a local installation,
`http://127.0.0.1:3100/mcp`.

## Connect it

Claude Code:

```sh
claude mcp add --transport http qhawaq http://127.0.0.1:3100/mcp
```

Any program that keeps its servers in a JSON file, although the name of the keys may change:

```json
{ "mcpServers": { "qhawaq": { "type": "http", "url": "http://127.0.0.1:3100/mcp" } } }
```

From Python, with `mcp` 2.4 or later:

```python
import asyncio

from mcp import Client


async def main() -> None:
    async with Client("http://127.0.0.1:3100/mcp") as client:
        question = {"kind": "gully", "inside": "20", "minimum_level": 4}
        answer = await client.call_tool("places_at_risk", question)
        for place in answer.structured_content["places"]:
            print(place["name"], place["shares"])


asyncio.run(main())
```

Assistants that live on the internet, such as Claude on the web, cannot reach an address of
your own computer: they need Qhawaq on a public address with HTTPS.

## What it can answer

| Tool | Example |
|---|---|
| `find_places` | How many districts are called Miraflores? |
| `places_at_risk` | Which provinces of Piura have gullies at level 4 today? |
| `hazards_of_place` | How much of Castilla may flood tomorrow? |
| `describe_point` | How much will it rain tomorrow at -5.19, -80.63? |
| `find_earthquakes` | What was the strongest earthquake of the last 30 days? |
| `daily_history` | How hot did it get in Castilla yesterday? |
| `source_states` | Is the wildfire data up to date? |

## What it promises

- Every answer carries its agency, a link and when it was last read.
- `status` tells apart a place without hazard, `in_force` with level 0, from a day without
  data, `no_bulletin`.
- The levels are the ones the agency gives. The tools never estimate one.
- An address may ask 300 times a minute. Past that it gets a 429 error.

The assistant writes the final words, and it can be wrong: open the link before a decision.
None of this is an official warning. In an emergency follow SENAMHI, the IGP and INDECI.

## How it is tested

`backend/tests/known_questions.py` has forty questions about a small invented Peru whose
answers can be worked out by hand. The tests ask them through the protocol and compare
every datum.
