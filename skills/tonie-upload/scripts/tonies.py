#!/usr/bin/env python3
"""Upload audio to a Creative Tonie through the Toniecloud API.

    tonies.py list
    tonies.py upload FILE --tonie NAME_OR_ID [--title TITLE]
    tonies.py status --tonie NAME_OR_ID

Credentials: TONIES_USERNAME and TONIES_PASSWORD from the environment, else
from ~/.config/tonies/credentials.env (KEY=value lines). Standard library only.
"""

import argparse
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

API = "https://api.prod.tcs.toys/v2"
TOKEN_URL = "https://login.tonies.com/auth/realms/tonies/protocol/openid-connect/token"
CREDENTIALS = Path.home() / ".config" / "tonies" / "credentials.env"


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def credentials():
    values = {}
    if CREDENTIALS.exists():
        for line in CREDENTIALS.read_text().splitlines():
            key, sep, value = line.strip().partition("=")
            if sep and not key.startswith("#"):
                values[key.strip()] = value.strip().strip("'\"")
    user = os.environ.get("TONIES_USERNAME") or values.get("TONIES_USERNAME")
    password = os.environ.get("TONIES_PASSWORD") or values.get("TONIES_PASSWORD")
    if not user or not password:
        fail(f"no Tonies login: set TONIES_USERNAME and TONIES_PASSWORD in {CREDENTIALS}")
    return user, password


def request(url, data=None, headers=None, method=None):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=300) as res:
            body = res.read()
            return res.status, json.loads(body) if body else None
    except urllib.error.HTTPError as err:
        body = err.read().decode(errors="replace")
        return err.code, body


def login():
    user, password = credentials()
    form = urllib.parse.urlencode({
        "grant_type": "password",
        "client_id": "my-tonies",
        "scope": "openid",
        "username": user,
        "password": password,
    }).encode()
    status, body = request(TOKEN_URL, form, {"Content-Type": "application/x-www-form-urlencoded"})
    if status != 200:
        fail(f"Tonies login failed ({status}): check the email and password in {CREDENTIALS}")
    return body["access_token"]


class Client:
    def __init__(self):
        self.token = login()

    def call(self, method, path, payload=None):
        headers = {"Authorization": f"Bearer {self.token}", "Accept": "application/json"}
        data = None
        if payload is not None:
            headers["Content-Type"] = "application/json"
            data = json.dumps(payload).encode()
        return request(API + path, data, headers, method)

    def get(self, path):
        status, body = self.call("GET", path)
        if status != 200:
            fail(f"GET {path} returned {status}: {body}")
        return body

    def creative_tonies(self):
        tonies = []
        for household in self.get("/households"):
            for tonie in self.get(f"/households/{household['id']}/creativetonies"):
                tonie["householdName"] = household.get("name", "")
                tonies.append(tonie)
        return tonies

    def find(self, wanted):
        tonies = self.creative_tonies()
        exact = [t for t in tonies if t["id"] == wanted or t["name"].lower() == wanted.lower()]
        matches = exact or [t for t in tonies if wanted.lower() in t["name"].lower()]
        if len(matches) == 1:
            return matches[0]
        options = "\n".join(
            f"  {t['id']}  {t['name']!r}  ({t.get('chaptersPresent')} chapters, first: "
            f"{((t.get('chapters') or [{}])[0]).get('title', 'none')!r})"
            for t in (matches or tonies)
        )
        fail(f"{'several' if matches else 'no'} Creative Tonies match {wanted!r}; pass an id:\n{options}")


def summary(tonie):
    return {
        "id": tonie["id"],
        "name": tonie["name"],
        "household": tonie.get("householdName"),
        "householdId": tonie["householdId"],
        "chaptersPresent": tonie.get("chaptersPresent"),
        "chaptersRemaining": tonie.get("chaptersRemaining"),
        "minutesRemaining": round((tonie.get("secondsRemaining") or 0) / 60, 1),
        "transcoding": tonie.get("transcoding"),
        "transcodingErrors": tonie.get("transcodingErrors") or [],
        "chapters": [c.get("title") for c in tonie.get("chapters") or []],
    }


def multipart(fields, path):
    boundary = uuid.uuid4().hex
    parts = []
    for key, value in fields.items():
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"\r\n\r\n{value}\r\n'.encode())
    kind = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    parts.append(
        f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{path.name}"\r\n'
        f"Content-Type: {kind}\r\n\r\n".encode()
    )
    parts.append(path.read_bytes())
    parts.append(f"\r\n--{boundary}--\r\n".encode())
    return b"".join(parts), f"multipart/form-data; boundary={boundary}"


def upload(client, path, wanted, title):
    if not path.is_file():
        fail(f"{path} is not a file")
    tonie = client.find(wanted)
    if (tonie.get("chaptersRemaining") or 0) < 1:
        fail(f"{tonie['name']!r} has no chapters left (250 max)")

    status, body = client.call("POST", "/file", {})
    if status == 409:
        fail("the Tonies account hasn't accepted the Terms of Use for uploads; accept them once at my.tonies.com")
    if status not in (200, 201):
        fail(f"POST /file returned {status}: {body}")
    data, content_type = multipart(body["request"]["fields"], path)
    s3_status, s3_body = request(body["request"]["url"], data, {"Content-Type": content_type}, "POST")
    if s3_status not in (200, 201, 204):
        fail(f"upload to storage returned {s3_status}: {s3_body}")

    chapter = {"title": (title or path.stem)[:128], "file": body["fileId"], "type": "file"}
    path_ = f"/households/{tonie['householdId']}/creativetonies/{tonie['id']}/chapters"
    status, result = client.call("POST", path_, chapter)
    if status not in (200, 201):
        fail(f"adding the chapter returned {status}: {result}")
    print(json.dumps({"added": chapter["title"], "tonie": summary(result)}, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="list Creative Tonies")
    up = sub.add_parser("upload", help="add an audio file as a new chapter")
    up.add_argument("file", type=Path)
    up.add_argument("--tonie", required=True, help="Creative Tonie name (or part of it) or id")
    up.add_argument("--title", help="chapter title; defaults to the file name")
    st = sub.add_parser("status", help="show one Creative Tonie, including transcoding")
    st.add_argument("--tonie", required=True)
    args = parser.parse_args()

    client = Client()
    if args.command == "list":
        print(json.dumps([summary(t) for t in client.creative_tonies()], indent=2))
    elif args.command == "status":
        print(json.dumps(summary(client.find(args.tonie)), indent=2))
    else:
        upload(client, args.file, args.tonie, args.title)


if __name__ == "__main__":
    main()
