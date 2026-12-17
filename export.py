import argparse
import json
import os
import xml.etree.ElementTree as ET

from redis import Redis
from redis.exceptions import RedisError


def read_config(source):
    root = ET.parse(source).getroot()
    subdomains = [s.text for s in root.findall("subdomains/subdomain")]
    data = {"subdomains": json.dumps(subdomains)}

    for cookie in root.findall("cookies/cookie"):
        name = cookie.attrib["name"]
        host = cookie.attrib["host"]
        data[f"cookie:{name}:{host}"] = cookie.text or ""

    return data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-v", action="store_true", help="print saved keys")
    parser.add_argument("file")
    args = parser.parse_args()

    data = read_config(args.file)
    with Redis.from_url(os.environ["REDIS_URL"]) as client:
        client.mset(data)

    if args.v:
        for key in data:
            print(key)


if __name__ == "__main__":
    try:
        main()
    except ET.ParseError as error:
        raise SystemExit(f"Invalid XML: {error}")
    except RedisError as error:
        raise SystemExit(f"Redis error: {error}")
