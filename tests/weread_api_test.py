import argparse
import base64
import hashlib
import json
import math
import os
import random
import sys
import time
from typing import Any
from urllib.parse import quote

import requests


BASE_URL = "https://weread.qq.com"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36"
DEFAULT_BOOK_ID = "3300008485"
DEFAULT_CHAPTER_UID = 1


def print_json(value: Any) -> None:
    print(json.dumps(value, ensure_ascii=False, indent=2)[:8000])


def md5(raw: str) -> str:
    return hashlib.md5(raw.encode("utf-8")).hexdigest()


def sha256(raw: str) -> str:
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def current_time() -> int:
    return int(time.time())


def timestamp() -> int:
    return int(time.time() * 1000)


def get_app_id(ua: str = USER_AGENT) -> str:
    rnd1 = ""
    parts = ua.split(" ")
    for part in parts[: min(len(parts), 12)]:
        rnd1 += str(len(part) % 10)
    num = 0
    for ch in ua:
        num = (131 * num + ord(ch)) & 0x7FFFFFFF
    rnd2 = str(num)
    if len(rnd2) > 16:
        rnd2 = rnd2[:16]
    return f"wb{rnd1}h{rnd2}"


def calc_hash(value: str | int) -> str:
    data = str(value)
    data_md5 = md5(data)
    result = data_md5[:3]
    if data.isdigit():
        chunks = []
        for index in range(0, len(data), 9):
            chunks.append(format(int(data[index : min(index + 9, len(data))]), "x"))
        kind = "3"
    else:
        chunks = ["".join(format(ord(ch), "x") for ch in data)]
        kind = "4"
    result += kind
    result += "2" + data_md5[-2:]
    for index, chunk in enumerate(chunks):
        length = format(len(chunk), "x")
        if len(length) == 1:
            length = "0" + length
        result += length + chunk
        if index < len(chunks) - 1:
            result += "g"
    if len(result) < 20:
        result += data_md5[: 20 - len(result)]
    return result + md5(result)[:3]


def sign_payload(data: dict[str, Any]) -> str:
    items = []
    for key in sorted(data.keys()):
        items.append(f"{key}={quote(str(data[key]), safe='')}")
    raw = "&".join(items)
    n1 = 0x15051505
    n2 = 0x15051505
    length = len(raw)
    index = length - 1
    while index > 0:
        n1 = 0x7FFFFFFF & (n1 ^ (ord(raw[index]) << ((length - index) % 30)))
        n2 = 0x7FFFFFFF & (n2 ^ (ord(raw[index - 1]) << (index % 30)))
        index -= 2
    return format(n1 + n2, "x").lower()


def decrypt_wr(data: str) -> str:
    if not data or not isinstance(data, str) or len(data) <= 1:
        return ""
    result = data[1:]
    length = len(result)
    if length < 4:
        positions: list[int] = []
    elif length < 11:
        positions = [0, 2]
    else:
        tail_len = min(4, math.ceil(length / 10))
        bits = ""
        for index in range(length - 1, length - 1 - tail_len, -1):
            bits += str(int(format(ord(result[index]), "b"), 4))
        mod_base = length - tail_len - 2
        mod_len = len(str(mod_base))
        positions = []
        index = 0
        while len(positions) < 10 and index + mod_len < len(bits):
            num = int(bits[index : index + mod_len])
            positions.append(num % mod_base)
            num = int(bits[index + 1 : index + 1 + mod_len])
            positions.append(num % mod_base)
            index += mod_len
    chars = list(result)
    for i in range(len(positions) - 1, -1, -2):
        for j in range(1, -1, -1):
            a = positions[i] + j
            b = positions[i - 1] + j
            chars[a], chars[b] = chars[b], chars[a]
    decoded = base64.b64decode("".join(chars)).decode("utf-8")
    return decoded


def chk(data: str) -> str:
    if not data or len(data) <= 32:
        return data
    header = data[:32]
    body = data[32:]
    return body if header == md5(body).upper() else ""


def parse_cookie(cookie: str) -> dict[str, str]:
    result: dict[str, str] = {}
    for item in cookie.split(";"):
        name, _, value = item.strip().partition("=")
        if name:
            result[name] = value
    return result


def stringify_cookie(cookies: dict[str, str]) -> str:
    return "; ".join(f"{key}={value}" for key, value in cookies.items())


def update_cookie(old_cookie: str, values: dict[str, str]) -> str:
    cookies = parse_cookie(old_cookie)
    cookies.update(values)
    return stringify_cookie(cookies)


class WeReadClient:
    def __init__(self) -> None:
        self.cookie = os.getenv("WEREAD_COOKIE", "").strip()
        self.session = requests.Session()

    def require_cookie(self) -> str:
        if not self.cookie:
            raise RuntimeError("Set WEREAD_COOKIE first")
        return self.cookie

    def headers(self, cookie: str | None = None) -> dict[str, str]:
        value = {"User-Agent": USER_AGENT}
        if cookie is not None:
            value["cookie"] = cookie
        elif self.cookie:
            value["cookie"] = self.cookie
        return value

    def get(self, path: str, params: dict[str, Any] | None = None, auth: bool = True) -> Any:
        response = self.session.get(f"{BASE_URL}{path}", params=params or {}, headers=self.headers(self.require_cookie() if auth else None), timeout=30)
        response.raise_for_status()
        return response.json()

    def post(self, path: str, body: dict[str, Any] | None = None, auth: bool = True) -> requests.Response:
        response = self.session.post(f"{BASE_URL}{path}", json=body or {}, headers=self.headers(self.require_cookie() if auth else None), timeout=30)
        response.raise_for_status()
        return response

    def login_getuid(self) -> Any:
        return self.post("/web/login/getuid", {}, auth=False).json()

    def confirm_url(self, uid: str) -> Any:
        return {"uid": uid, "url": f"{BASE_URL}/web/confirm?pf=2&uid={uid}"}

    def login_getinfo(self, uid: str) -> Any:
        return self.post("/web/login/getinfo", {"uid": uid}, auth=False).json()

    def weblogin(self, info: dict[str, Any]) -> Any:
        data = dict(info)
        for key in ["redirect_uri", "expireMode", "pf"]:
            data.pop(key, None)
        data["fp"] = ""
        return self.post("/web/login/weblogin", data, auth=False).json()

    def session_init(self, info: dict[str, Any]) -> Any:
        payload = {
            "vid": info.get("vid"),
            "pf": 0,
            "skey": info.get("accessToken"),
            "rt": info.get("refreshToken"),
        }
        return self.post("/web/login/session/init", payload, auth=False).json()

    def renewal(self, url: str = "https://weread.qq.com/") -> Any:
        response = self.post("/web/login/renewal", {"rq": quote(url, safe="")}, auth=True)
        data = response.json()
        if data.get("succ") == 1:
            values = {}
            for raw_cookie in response.headers.get("set-cookie", "").split(","):
                item = raw_cookie.split(";")[0].strip()
                name, _, value = item.partition("=")
                if name == "wr_vid":
                    values["wr_vid"] = value
                elif name == "wr_skey":
                    values["wr_skey"] = value
                elif name == "wr_rt":
                    values["wr_rt"] = value
            if values:
                self.cookie = update_cookie(self.cookie, values)
            return {"data": data, "cookie": self.cookie, "updated": values}
        raise RuntimeError(data.get("errMsg") or json.dumps(data, ensure_ascii=False))

    def login_notify(self) -> Any:
        return self.get("/web/login/notify")

    def shelf_sync(self, only_book_id: bool = False, cbcount: bool = False) -> Any:
        query: dict[str, Any] = {}
        if only_book_id:
            query["onlyBookid"] = 1
        if cbcount:
            query["cbcount"] = 1
        return self.get("/web/shelf/sync", query)

    def shelf_sync_book(self, book_ids: list[str]) -> Any:
        return self.post("/web/shelf/syncBook", {"bookIds": book_ids}).json()

    def shelf_book_ids(self, book_ids: list[str]) -> Any:
        return self.get("/web/shelf/bookIds", {"bookIds": ",".join(book_ids)})

    def shelf_add(self, book_ids: list[str], execute: bool = False) -> Any:
        body = {"bookIds": book_ids}
        if not execute:
            return {"dry_run": True, "method": "POST", "url": f"{BASE_URL}/web/shelf/add", "body": body}
        return self.post("/web/shelf/add", body).json()

    def book_info(self, book_id: str) -> Any:
        return self.get("/web/book/info", {"bookId": book_id})

    def public_infos(self, book_ids: list[str]) -> Any:
        return self.post("/web/book/publicinfos", {"bookIds": book_ids}, auth=False).json()

    def book_search(self) -> Any:
        return self.get("/web/book/search")

    def chapter_infos(self, book_ids: list[str]) -> Any:
        return self.post("/web/book/chapterInfos", {"bookIds": book_ids}).json()

    def get_progress(self, book_id: str) -> Any:
        return self.get("/web/book/getProgress", {"bookId": book_id})

    def read_init(self, book_id: str, chapter_uid: int, percent: int = 0, chapter_offset: int = 0, pc: int = 0, ps: int = 0, book_format: str = "epub", execute: bool = False) -> Any:
        payload = self.read_payload(book_id, chapter_uid, percent, chapter_offset, pc, ps, book_format)
        if not execute:
            return {"dry_run": True, "method": "POST", "url": f"{BASE_URL}/web/book/read", "body": payload}
        return self.post("/web/book/read", payload).json()

    def read(self, book_id: str, chapter_uid: int, reader_token: str, percent: int = 0, chapter_offset: int = 0, pc: int = 0, ps: int = 0, book_format: str = "epub", rt: int = 60, execute: bool = False) -> Any:
        payload = self.read_payload(book_id, chapter_uid, percent, chapter_offset, pc, ps, book_format)
        ts = timestamp()
        rnd = random.randint(0, 999)
        payload.pop("s", None)
        payload.update({"rt": rt, "ts": ts, "rn": rnd, "sg": sha256(f"{ts}{rnd}{reader_token}")})
        payload["s"] = sign_payload(payload)
        if not execute:
            return {"dry_run": True, "method": "POST", "url": f"{BASE_URL}/web/book/read", "body": payload}
        return self.post("/web/book/read", payload).json()

    def read_payload(self, book_id: str, chapter_uid: int, percent: int, chapter_offset: int, pc: int, ps: int, book_format: str) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "appId": get_app_id(),
            "b": calc_hash(book_id),
            "c": calc_hash(chapter_uid or 0),
            "ci": chapter_uid or 0,
            "co": chapter_offset,
            "ct": current_time(),
            "dy": 0,
            "fm": book_format,
            "pc": calc_hash(pc),
            "pr": percent,
            "ps": calc_hash(ps),
            "sm": "",
        }
        payload["s"] = sign_payload(payload)
        return payload

    def bookmark_list(self, book_id: str) -> Any:
        return self.get("/web/book/bookmarklist", {"bookId": book_id})

    def chapter_piece(self, suffix: str, book_id: str, chapter_uid: int, st: int) -> str:
        payload: dict[str, Any] = {
            "b": calc_hash(book_id),
            "c": calc_hash(chapter_uid),
            "r": int(math.floor(10000 * random.random()) ** 2),
            "st": st,
            "ct": current_time(),
            "ps": "a2b325707a19e580g0186a2",
            "pc": "430321207a19e581g013ab0",
        }
        payload["s"] = sign_payload(payload)
        response = self.post(f"/web/book/chapter/{suffix}", payload)
        data = response.text
        return chk(data) if data else ""

    def chapter_content(self, book_id: str, chapter_uid: int) -> Any:
        info = self.book_info(book_id)
        book_format = info.get("format")
        if book_format in ("epub", "pdf"):
            p0 = self.chapter_piece("e_0", book_id, chapter_uid, 0)
            p1 = self.chapter_piece("e_1", book_id, chapter_uid, 0)
            p2 = self.chapter_piece("e_2", book_id, chapter_uid, 1)
            p3 = self.chapter_piece("e_3", book_id, chapter_uid, 0)
            if p0 and p1 and p3:
                return {"html": decrypt_wr(p0 + p1 + p3), "style": decrypt_wr(p2), "format": book_format}
        elif book_format == "txt":
            p0 = self.chapter_piece("t_0", book_id, chapter_uid, 0)
            p1 = self.chapter_piece("t_1", book_id, chapter_uid, 1)
            if p0 and p1:
                return {"html": decrypt_wr(p0 + p1), "style": "", "format": book_format}
        raise RuntimeError(f"Decrypt failed or unsupported format: {book_format}")

    def underlines(self, book_id: str, chapter_uid: int) -> Any:
        return self.get("/web/book/underlines", {"bookId": book_id, "chapterUid": chapter_uid})

    def read_reviews(self, book_id: str, chapter_uid: int, text_range: str) -> Any:
        return self.post("/web/book/readReviews", {"bookId": book_id, "chapterUid": chapter_uid, "reviews": [{"range": text_range, "maxIdx": 0, "count": 30, "synckey": 0}]}).json()

    def user(self, vid: str) -> Any:
        return self.get("/web/user", {"userVid": vid})

    def categories(self) -> Any:
        return self.get("/web/categories", {"synckey": 0}, auth=False)

    def category_info(self, category_id: str) -> Any:
        rank = 0 if category_id.isdigit() else 1
        return self.get("/web/categoryinfo", {"rank": rank, "categoryId": category_id})

    def category_books(self, category_id: str, start_at: int = 1) -> Any:
        query = {"maxIndex": start_at - 1}
        if not category_id.isdigit():
            query["rank"] = 1
        return self.get(f"/web/bookListInCategory/{category_id}", query, auth=False)

    def recommend_books(self) -> Any:
        return self.get("/web/recommend_books")

    def balance(self, pf: str = "ios") -> Any:
        return self.post("/web/pay/balance", {"pf": pf}).json()

    def member_card_summary(self, pf: str = "ios") -> Any:
        return self.get("/web/pay/memberCardSummary", {"pf": pf})

    def review_list(self, book_id: str, mine: bool = False, start_idx: int = 0, count: int = 20, synckey: int = 0) -> Any:
        return self.get("/web/review/list", {"bookId": book_id, "listType": 4 if mine else 3, "maxIdx": start_idx, "count": count, "listMode": 2, "synckey": synckey or 1}, auth=mine)

    def review_single(self, review_id: str) -> Any:
        return self.get("/web/review/single", {"reviewId": review_id})

    def review_add(self, book_id: str, rating_level: int, accessibility: str, content: str, execute: bool = False) -> Any:
        payload: dict[str, Any] = {"bookId": book_id, "content": content, "newRatingLevel": rating_level, "type": 4}
        if accessibility == "private":
            payload["isPrivate"] = 1
        elif accessibility == "friendship":
            payload["friendship"] = 1
        if not execute:
            return {"dry_run": True, "method": "POST", "url": f"{BASE_URL}/web/review/add", "body": payload}
        return self.post("/web/review/add", payload).json()


def list_arg(values: list[str] | None, default: str | None = None) -> list[str]:
    if values:
        return values
    return [default] if default else []


def summarize(name: str, func) -> dict[str, Any]:
    try:
        data = func()
        if isinstance(data, dict):
            return {"api": name, "ok": True, "keys": list(data.keys())[:10]}
        return {"api": name, "ok": True, "type": type(data).__name__}
    except Exception as error:
        return {"api": name, "ok": False, "error": str(error)}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Test WeRead APIs")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("all")
    sub.add_parser("login-getuid")
    p = sub.add_parser("confirm-url")
    p.add_argument("--uid", required=True)
    p = sub.add_parser("login-getinfo")
    p.add_argument("--uid", required=True)
    p = sub.add_parser("weblogin")
    p.add_argument("--info-json", required=True)
    p = sub.add_parser("session-init")
    p.add_argument("--info-json", required=True)
    p = sub.add_parser("renewal")
    p.add_argument("--url", default="https://weread.qq.com/")
    sub.add_parser("login-notify")
    p = sub.add_parser("shelf-sync")
    p.add_argument("--only-book-id", action="store_true")
    p.add_argument("--cbcount", action="store_true")
    p = sub.add_parser("shelf-sync-book")
    p.add_argument("--book-id", action="append")
    p = sub.add_parser("shelf-book-ids")
    p.add_argument("--book-id", action="append")
    p = sub.add_parser("shelf-add")
    p.add_argument("--book-id", action="append", required=True)
    p.add_argument("--execute", action="store_true")
    p = sub.add_parser("book-info")
    p.add_argument("--book-id", default=DEFAULT_BOOK_ID)
    p = sub.add_parser("book-publicinfos")
    p.add_argument("--book-id", action="append", default=[])
    sub.add_parser("book-search")
    p = sub.add_parser("chapter-infos")
    p.add_argument("--book-id", action="append", default=[])
    p = sub.add_parser("get-progress")
    p.add_argument("--book-id", default=DEFAULT_BOOK_ID)
    p = sub.add_parser("read-init")
    add_read_args(p)
    p = sub.add_parser("read")
    add_read_args(p)
    p.add_argument("--reader-token", required=True)
    p.add_argument("--rt", type=int, default=60)
    p = sub.add_parser("bookmark-list")
    p.add_argument("--book-id", default=DEFAULT_BOOK_ID)
    p = sub.add_parser("chapter-content")
    p.add_argument("--book-id", default=DEFAULT_BOOK_ID)
    p.add_argument("--chapter-uid", type=int, default=DEFAULT_CHAPTER_UID)
    p = sub.add_parser("underlines")
    p.add_argument("--book-id", default=DEFAULT_BOOK_ID)
    p.add_argument("--chapter-uid", type=int, default=DEFAULT_CHAPTER_UID)
    p = sub.add_parser("read-reviews")
    p.add_argument("--book-id", default=DEFAULT_BOOK_ID)
    p.add_argument("--chapter-uid", type=int, default=DEFAULT_CHAPTER_UID)
    p.add_argument("--range", required=True)
    p = sub.add_parser("user")
    p.add_argument("--vid", required=True)
    sub.add_parser("categories")
    p = sub.add_parser("category-info")
    p.add_argument("--category-id", default="all")
    p = sub.add_parser("category-books")
    p.add_argument("--category-id", default="all")
    p.add_argument("--start-at", type=int, default=1)
    sub.add_parser("recommend-books")
    p = sub.add_parser("balance")
    p.add_argument("--pf", default="ios")
    p = sub.add_parser("member-card-summary")
    p.add_argument("--pf", default="ios")
    p = sub.add_parser("review-list")
    p.add_argument("--book-id", default=DEFAULT_BOOK_ID)
    p.add_argument("--mine", action="store_true")
    p.add_argument("--start-idx", type=int, default=0)
    p.add_argument("--count", type=int, default=20)
    p.add_argument("--synckey", type=int, default=0)
    p = sub.add_parser("review-single")
    p.add_argument("--review-id", required=True)
    p = sub.add_parser("review-add")
    p.add_argument("--book-id", default=DEFAULT_BOOK_ID)
    p.add_argument("--rating-level", type=int, choices=[1, 2, 3], default=1)
    p.add_argument("--accessibility", choices=["private", "friendship", "public"], default="private")
    p.add_argument("--content", required=True)
    p.add_argument("--execute", action="store_true")
    return parser


def add_read_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--book-id", default=DEFAULT_BOOK_ID)
    parser.add_argument("--chapter-uid", type=int, default=DEFAULT_CHAPTER_UID)
    parser.add_argument("--percent", type=int, default=0)
    parser.add_argument("--chapter-offset", type=int, default=0)
    parser.add_argument("--pc", type=int, default=0)
    parser.add_argument("--ps", type=int, default=0)
    parser.add_argument("--format", default="epub")
    parser.add_argument("--execute", action="store_true")


def run_all(client: WeReadClient) -> list[dict[str, Any]]:
    return [
        summarize("login_getuid", client.login_getuid),
        summarize("categories", client.categories),
        summarize("book_publicinfos", lambda: client.public_infos([DEFAULT_BOOK_ID])),
        summarize("shelf_sync", client.shelf_sync),
        summarize("book_info", lambda: client.book_info(DEFAULT_BOOK_ID)),
    ]


def main() -> int:
    args = build_parser().parse_args()
    client = WeReadClient()
    cmd = args.command
    if cmd == "all":
        print_json(run_all(client))
    elif cmd == "login-getuid":
        print_json(client.login_getuid())
    elif cmd == "confirm-url":
        print_json(client.confirm_url(args.uid))
    elif cmd == "login-getinfo":
        print_json(client.login_getinfo(args.uid))
    elif cmd == "weblogin":
        print_json(client.weblogin(json.loads(args.info_json)))
    elif cmd == "session-init":
        print_json(client.session_init(json.loads(args.info_json)))
    elif cmd == "renewal":
        print_json(client.renewal(args.url))
    elif cmd == "login-notify":
        print_json(client.login_notify())
    elif cmd == "shelf-sync":
        print_json(client.shelf_sync(args.only_book_id, args.cbcount))
    elif cmd == "shelf-sync-book":
        print_json(client.shelf_sync_book(list_arg(args.book_id, DEFAULT_BOOK_ID)))
    elif cmd == "shelf-book-ids":
        print_json(client.shelf_book_ids(list_arg(args.book_id, DEFAULT_BOOK_ID)))
    elif cmd == "shelf-add":
        print_json(client.shelf_add(args.book_id, args.execute))
    elif cmd == "book-info":
        print_json(client.book_info(args.book_id))
    elif cmd == "book-publicinfos":
        print_json(client.public_infos(list_arg(args.book_id, DEFAULT_BOOK_ID)))
    elif cmd == "book-search":
        print_json(client.book_search())
    elif cmd == "chapter-infos":
        print_json(client.chapter_infos(list_arg(args.book_id, DEFAULT_BOOK_ID)))
    elif cmd == "get-progress":
        print_json(client.get_progress(args.book_id))
    elif cmd == "read-init":
        print_json(client.read_init(args.book_id, args.chapter_uid, args.percent, args.chapter_offset, args.pc, args.ps, args.format, args.execute))
    elif cmd == "read":
        print_json(client.read(args.book_id, args.chapter_uid, args.reader_token, args.percent, args.chapter_offset, args.pc, args.ps, args.format, args.rt, args.execute))
    elif cmd == "bookmark-list":
        print_json(client.bookmark_list(args.book_id))
    elif cmd == "chapter-content":
        print_json(client.chapter_content(args.book_id, args.chapter_uid))
    elif cmd == "underlines":
        print_json(client.underlines(args.book_id, args.chapter_uid))
    elif cmd == "read-reviews":
        print_json(client.read_reviews(args.book_id, args.chapter_uid, args.range))
    elif cmd == "user":
        print_json(client.user(args.vid))
    elif cmd == "categories":
        print_json(client.categories())
    elif cmd == "category-info":
        print_json(client.category_info(args.category_id))
    elif cmd == "category-books":
        print_json(client.category_books(args.category_id, args.start_at))
    elif cmd == "recommend-books":
        print_json(client.recommend_books())
    elif cmd == "balance":
        print_json(client.balance(args.pf))
    elif cmd == "member-card-summary":
        print_json(client.member_card_summary(args.pf))
    elif cmd == "review-list":
        print_json(client.review_list(args.book_id, args.mine, args.start_idx, args.count, args.synckey))
    elif cmd == "review-single":
        print_json(client.review_single(args.review_id))
    elif cmd == "review-add":
        print_json(client.review_add(args.book_id, args.rating_level, args.accessibility, args.content, args.execute))
    return 0


if __name__ == "__main__":
    sys.exit(main())
