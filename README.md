# xml-to-redis

Exports subdomains and cookies from an XML file to Redis.

The supplied `config.xml` produces 47 keys.

- `subdomains` holds a JSON array of 38 URLs.
- Each of the 46 cookies gets its own key, `cookie:<name>:<host>`.

## Usage

Requires Bash and Docker Compose.

    ./export.sh -v config.xml

`-v` is optional and prints the keys saved during the export.

## Checking the export

    docker compose exec redis redis-cli GET subdomains
    docker compose exec redis redis-cli GET cookie:dlp-avast:amazon

## Stopping Redis

    docker compose down

## Unit tests

    python -m pip install -r requirements.txt
    python -m unittest
