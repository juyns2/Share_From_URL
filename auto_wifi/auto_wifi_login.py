#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tự động đăng nhập lại Wi-Fi có trang "captive portal" (ví dụ Wi-Fi GS25).

Cách hoạt động:
  1. Cứ vài giây lại gọi thử một địa chỉ kiểm tra (generate_204).
     - Trả về 204  -> đang có Internet, không làm gì.
     - Bị chuyển hướng / trả về trang khác -> đang bị chặn bởi trang đăng nhập.
  2. Mở trang đăng nhập, tự tìm form / nút "Kết nối", "Connect", "Đồng ý"...
     rồi tự bấm (gửi form) giống như bạn bấm tay.
  3. Kiểm tra lại, nếu chưa được thì thử thêm vài bước (trang 2, trang 3...).

Chỉ dùng thư viện có sẵn của Python, chạy được trên Termux (Android).
"""
import argparse
import datetime
import html
import html.parser
import http.cookiejar
import os
import re
import ssl
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

CHECK_URL = "http://connectivitycheck.gstatic.com/generate_204"
UA = ("Mozilla/5.0 (Linux; Android 13; Mobile) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36")

# Từ khoá (đã bỏ dấu, chữ thường) cho nút cần bấm
GOOD_WORDS = [
    "ket noi", "connect", "internet", "truy cap", "dong y", "accept", "agree",
    "dang nhap", "login", "log in", "sign in", "tiep tuc", "continue",
    "bat dau", "start", "access", "free wifi", "wifi mien phi", "su dung",
    "online", "submit", "go", "ok",
]
# Từ khoá cho nút KHÔNG nên bấm
BAD_WORDS = ["huy", "cancel", "tu choi", "decline", "logout", "dang xuat",
             "dang ky", "register", "quen mat khau", "forgot"]

LOG_FILE = None
DEBUG_DIR = None


def log(msg):
    line = "[%s] %s" % (datetime.datetime.now().strftime("%H:%M:%S"), msg)
    print(line, flush=True)
    if LOG_FILE:
        try:
            with open(LOG_FILE, "a", encoding="utf-8") as f:
                f.write(line + "\n")
        except OSError:
            pass


def norm(text):
    """Chữ thường, bỏ dấu tiếng Việt, gộp khoảng trắng."""
    text = (text or "").lower().replace("đ", "d")
    text = unicodedata.normalize("NFD", text)
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", text).strip()


def score_text(text):
    t = norm(text)
    if not t:
        return 0
    s = 0
    for w in BAD_WORDS:
        if re.search(r"\b%s\b" % re.escape(w), t):
            s -= 10
    for w in GOOD_WORDS:
        if re.search(r"\b%s\b" % re.escape(w), t):
            s += 3 if len(w) > 2 else 1
    return s


# ---------------------------------------------------------------- HTTP

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def make_openers():
    jar = http.cookiejar.CookieJar()
    ctx = ssl.create_default_context()
    # Trang captive portal hay dùng chứng chỉ tự ký -> bỏ kiểm tra chứng chỉ
    # (chỉ dùng cho trang đăng nhập Wi-Fi, không gửi dữ liệu nhạy cảm).
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    https = urllib.request.HTTPSHandler(context=ctx)
    cookies = urllib.request.HTTPCookieProcessor(jar)
    follow = urllib.request.build_opener(cookies, https)
    nofollow = urllib.request.build_opener(cookies, https, NoRedirect)
    for o in (follow, nofollow):
        o.addheaders = [("User-Agent", UA),
                        ("Accept", "text/html,application/xhtml+xml,*/*")]
    return follow, nofollow


def read_body(resp):
    raw = resp.read(2_000_000)
    charset = resp.headers.get_content_charset() or "utf-8"
    try:
        return raw.decode(charset, errors="replace")
    except LookupError:
        return raw.decode("utf-8", errors="replace")


def check_online(nofollow, check_url, timeout):
    """Trả về (online: bool|None, url_trang_dang_nhap|None, body).
    None = không có mạng nào (mất Wi-Fi hẳn)."""
    try:
        resp = nofollow.open(check_url, timeout=timeout)
        body = read_body(resp)
        if resp.status == 204:
            return True, None, ""
        return False, resp.geturl(), body
    except urllib.error.HTTPError as e:
        if e.code in (301, 302, 303, 307, 308):
            loc = e.headers.get("Location")
            return False, urllib.parse.urljoin(check_url, loc) if loc else None, ""
        try:
            body = read_body(e)
        except Exception:
            body = ""
        return False, None, body
    except Exception as e:  # timeout, DNS lỗi, không có Wi-Fi...
        log("Không kết nối được tới máy kiểm tra: %s" % e)
        return None, None, ""


# ---------------------------------------------------------------- HTML

class PageParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.forms = []      # dict(action, method, fields[], submits[])
        self.links = []      # (href, text)
        self.metas = []      # nội dung meta refresh
        self.cur_form = None
        self.cur_button = None
        self.cur_link = None
        self.cur_select = None

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v if v is not None else "") for k, v in attrs}
        if tag == "form":
            self.cur_form = {"action": a.get("action", ""),
                             "method": a.get("method", "get").lower(),
                             "fields": [], "submits": []}
            self.forms.append(self.cur_form)
        elif tag == "input":
            typ = a.get("type", "text").lower()
            item = {"name": a.get("name", ""), "type": typ,
                    "value": a.get("value", ""), "checked": "checked" in a,
                    "label": a.get("value", "") + " " + a.get("id", "")
                    + " " + a.get("class", "") + " " + a.get("alt", "")}
            form = self.cur_form if self.cur_form is not None else self._orphan()
            if typ in ("submit", "image"):
                form["submits"].append(item)
            elif typ != "button" and typ != "reset" and typ != "file":
                form["fields"].append(item)
        elif tag == "button":
            typ = a.get("type", "submit").lower()
            self.cur_button = {"name": a.get("name", ""), "type": typ,
                               "value": a.get("value", ""),
                               "label": a.get("id", "") + " " + a.get("class", "")
                               + " " + a.get("onclick", ""),
                               "text": ""}
            if typ == "submit":
                form = self.cur_form if self.cur_form is not None else self._orphan()
                form["submits"].append(self.cur_button)
        elif tag == "select":
            self.cur_select = {"name": a.get("name", ""), "type": "select",
                               "value": None, "checked": False, "label": ""}
            if self.cur_form is not None:
                self.cur_form["fields"].append(self.cur_select)
        elif tag == "option" and self.cur_select is not None:
            if self.cur_select["value"] is None or "selected" in a:
                self.cur_select["value"] = a.get("value", "")
        elif tag == "textarea" and self.cur_form is not None:
            self.cur_form["fields"].append({"name": a.get("name", ""),
                                            "type": "textarea", "value": "",
                                            "checked": False, "label": ""})
        elif tag == "a":
            self.cur_link = {"href": a.get("href", ""), "text": "",
                             "label": a.get("id", "") + " " + a.get("class", "")}
            self.links.append(self.cur_link)
        elif tag == "meta" and a.get("http-equiv", "").lower() == "refresh":
            self.metas.append(a.get("content", ""))

    def handle_endtag(self, tag):
        if tag == "form":
            self.cur_form = None
        elif tag == "button":
            self.cur_button = None
        elif tag == "a":
            self.cur_link = None
        elif tag == "select":
            self.cur_select = None

    def handle_data(self, data):
        if self.cur_button is not None:
            self.cur_button["text"] += data
        if self.cur_link is not None:
            self.cur_link["text"] += data

    def _orphan(self):
        # input/nút nằm ngoài <form>: gom vào 1 form "ảo"
        for f in self.forms:
            if f.get("orphan"):
                return f
        f = {"action": "", "method": "get", "fields": [], "submits": [],
             "orphan": True}
        self.forms.append(f)
        return f


JS_REDIRECT = re.compile(
    r"""(?:window\.|top\.|self\.|document\.)?location(?:\.href)?\s*=\s*["']([^"']+)["']"""
    r"""|location\.(?:replace|assign)\(\s*["']([^"']+)["']""", re.I)


def find_redirect(body, base):
    p = PageParser()
    try:
        p.feed(body)
    except Exception:
        pass
    for m in p.metas:
        mm = re.search(r"url\s*=\s*['\"]?([^'\";]+)", m, re.I)
        if mm:
            return urllib.parse.urljoin(base, html.unescape(mm.group(1).strip()))
    m = JS_REDIRECT.search(body)
    if m:
        return urllib.parse.urljoin(base, html.unescape(m.group(1) or m.group(2)))
    return None


def build_form_request(form, base):
    """Chọn nút submit tốt nhất và tạo dữ liệu gửi đi. Trả về (score, method, url, data)."""
    best_sub, best_score = None, 0
    for s in form["submits"]:
        sc = score_text(s.get("text", "") + " " + s.get("value", "") + " "
                        + s.get("label", "") + " " + s.get("name", ""))
        if best_sub is None or sc > best_score:
            best_sub, best_score = s, sc
    form_score = best_score + score_text(form["action"]) // 2
    if form["submits"]:
        form_score += 2
    names = " ".join(norm(f["name"]) for f in form["fields"])
    # Có ô mật khẩu -> có thể cần tài khoản, vẫn thử nhưng ưu tiên thấp
    if any(f["type"] == "password" for f in form["fields"]):
        form_score -= 3
    if "search" in names or "q" == names.strip():
        form_score -= 10

    data, radios_done = [], set()
    for f in form["fields"]:
        if not f["name"]:
            continue
        t = f["type"]
        if t == "checkbox":
            # Ô "Tôi đồng ý điều khoản" -> tích luôn
            data.append((f["name"], f["value"] or "on"))
        elif t == "radio":
            if f["checked"] and f["name"] not in radios_done:
                data.append((f["name"], f["value"]))
                radios_done.add(f["name"])
        else:
            data.append((f["name"], f["value"] or ""))
    for f in form["fields"]:  # radio chưa chọn cái nào -> chọn cái đầu
        if f["type"] == "radio" and f["name"] and f["name"] not in radios_done:
            data.append((f["name"], f["value"]))
            radios_done.add(f["name"])
    if best_sub is not None and best_sub.get("name"):
        if best_sub.get("type") == "image":
            data += [(best_sub["name"] + ".x", "1"), (best_sub["name"] + ".y", "1")]
        else:
            data.append((best_sub["name"], best_sub.get("value", "")))

    url = urllib.parse.urljoin(base, html.unescape(form["action"] or ""))
    return form_score, form["method"], url, data


def next_action(body, base):
    """Quyết định bước tiếp theo trên trang: gửi form / bấm link / chuyển hướng."""
    p = PageParser()
    try:
        p.feed(body)
    except Exception:
        pass

    candidates = []
    for f in p.forms:
        if not f["fields"] and not f["submits"]:
            continue
        sc, method, url, data = build_form_request(f, base)
        candidates.append((sc, "form", method, url, data))
    for l in p.links:
        href = (l["href"] or "").strip()
        if not href or href.startswith("#") or href.lower().startswith(("javascript:", "mailto:", "tel:")):
            continue
        sc = score_text(l["text"] + " " + l["label"])
        if sc > 0:
            candidates.append((sc, "link", "get",
                               urllib.parse.urljoin(base, html.unescape(href)), None))
    candidates.sort(key=lambda c: c[0], reverse=True)
    if candidates and candidates[0][0] > 0:
        return candidates[0]

    redir = find_redirect(body, base)
    if redir:
        return (0, "redirect", "get", redir, None)
    if candidates:
        return candidates[0]
    return None


def dump_debug(step, url, body):
    if not DEBUG_DIR:
        return
    os.makedirs(DEBUG_DIR, exist_ok=True)
    name = os.path.join(DEBUG_DIR, "%s_buoc%d.html" % (
        datetime.datetime.now().strftime("%Y%m%d_%H%M%S"), step))
    with open(name, "w", encoding="utf-8") as f:
        f.write("<!-- URL: %s -->\n" % url)
        f.write(body)
    log("  Đã lưu trang vào %s" % name)


# ---------------------------------------------------------------- Đăng nhập

def fetch(opener, method, url, data, referer, timeout):
    body_bytes = None
    if data is not None and method == "post":
        body_bytes = urllib.parse.urlencode(data).encode()
    elif data is not None:
        sep = "&" if "?" in url else "?"
        url = url + (sep + urllib.parse.urlencode(data) if data else "")
    req = urllib.request.Request(url, data=body_bytes,
                                 method="POST" if body_bytes is not None else "GET")
    if referer:
        req.add_header("Referer", referer)
    if body_bytes is not None:
        req.add_header("Content-Type", "application/x-www-form-urlencoded")
    try:
        resp = opener.open(req, timeout=timeout)
        return resp.geturl(), read_body(resp)
    except urllib.error.HTTPError as e:
        try:
            return e.geturl(), read_body(e)
        except Exception:
            return url, ""


def try_login(args, follow, nofollow, portal_url, first_body):
    # Cách 1: người dùng đã cấu hình sẵn yêu cầu cố định
    if args.login_url:
        method = "post" if args.login_data is not None else "get"
        data = urllib.parse.parse_qsl(args.login_data, keep_blank_values=True) \
            if args.login_data is not None else None
        log("Gửi yêu cầu đăng nhập cố định tới %s" % args.login_url)
        fetch(follow, method, args.login_url, data, portal_url, args.timeout)
        time.sleep(2)
        return check_online(nofollow, args.check_url, args.timeout)[0] is True

    # Cách 2: tự dò trang
    url, body = portal_url, first_body
    if url:
        url, body = fetch(follow, "get", url, None, None, args.timeout)
    elif not body:
        log("Không tìm thấy địa chỉ trang đăng nhập.")
        return False

    visited = set()
    for step in range(1, args.max_steps + 1):
        log("Bước %d: trang %s" % (step, url))
        dump_debug(step, url, body)
        act = next_action(body, url)
        if act is None:
            log("  Không tìm thấy nút/form nào để bấm. Hãy chạy với --debug và gửi file trang cho người hỗ trợ.")
            return False
        sc, kind, method, target, data = act
        key = (kind, method, target, str(data))
        if key in visited:
            log("  Lặp lại bước cũ, dừng.")
            return False
        visited.add(key)
        if kind == "form":
            log("  Gửi form %s %s (điểm %d) dữ liệu=%s" % (method.upper(), target, sc,
                                                       [k for k, _ in data]))
        else:
            log("  Mở %s: %s" % (kind, target))
        url, body = fetch(follow, method, target, data, url, args.timeout)
        time.sleep(2)
        if check_online(nofollow, args.check_url, args.timeout)[0] is True:
            return True
    return False


def notify(text):
    # Thông báo trên Android nếu có Termux:API (không bắt buộc)
    if os.path.exists("/data/data/com.termux/files/usr/bin/termux-notification"):
        os.system("termux-notification --id autowifi --title 'Auto Wi-Fi' "
                  "--content %s >/dev/null 2>&1 &" % repr(text))


def main():
    global LOG_FILE, DEBUG_DIR
    ap = argparse.ArgumentParser(description="Tự động kết nối lại Wi-Fi captive portal (GS25...)")
    ap.add_argument("--interval", type=int, default=15, help="Số giây giữa 2 lần kiểm tra (mặc định 15)")
    ap.add_argument("--timeout", type=int, default=8, help="Thời gian chờ mỗi yêu cầu (giây)")
    ap.add_argument("--max-steps", type=int, default=6, help="Số bước tối đa khi tự bấm qua các trang")
    ap.add_argument("--check-url", default=CHECK_URL)
    ap.add_argument("--login-url", help="(Tuỳ chọn) URL đăng nhập cố định nếu đã biết")
    ap.add_argument("--login-data", help="(Tuỳ chọn) dữ liệu POST cố định, ví dụ 'a=1&b=2'")
    ap.add_argument("--log", help="Ghi log ra file này")
    ap.add_argument("--debug", action="store_true", help="Lưu HTML các trang đăng nhập để kiểm tra")
    ap.add_argument("--once", action="store_true", help="Chỉ chạy 1 lần rồi thoát")
    args = ap.parse_args()
    LOG_FILE = args.log
    if args.debug:
        DEBUG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "debug_pages")

    log("Bắt đầu theo dõi mạng (kiểm tra mỗi %ds). Nhấn Ctrl+C để dừng." % args.interval)
    was_online = None
    fails = 0
    while True:
        follow, nofollow = make_openers()  # cookie mới cho mỗi lần
        online, portal, body = check_online(nofollow, args.check_url, args.timeout)
        if online is True:
            if was_online is not True:
                log("✅ Đang có Internet.")
            was_online, fails = True, 0
        elif online is False:
            log("❌ Mất Internet - phát hiện trang đăng nhập Wi-Fi, đang tự kết nối...")
            was_online = False
            try:
                ok = try_login(args, follow, nofollow, portal, body)
            except Exception as e:
                log("  Lỗi khi đăng nhập: %r" % e)
                ok = False
            if ok:
                log("✅ Đã kết nối lại Internet!")
                notify("Đã tự kết nối lại Internet")
                was_online, fails = True, 0
            else:
                fails += 1
                log("  Chưa kết nối được (lần %d), sẽ thử lại." % fails)
                if fails == 3:
                    notify("Không tự kết nối được, hãy kiểm tra")
        else:
            was_online = None  # không có mạng, chờ
        if args.once:
            return 0 if (online or was_online) else 1
        # thất bại nhiều lần thì giãn thời gian thử lại một chút
        time.sleep(args.interval if fails < 3 else min(args.interval * 2, 60))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        log("Đã dừng.")
