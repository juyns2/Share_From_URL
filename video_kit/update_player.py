"""Cập nhật trang phát video (player/index.html) theo bản dựng mới: mục lục, thời lượng, phụ đề WebVTT.

Cách dùng: python3 update_player.py <work/chapters.json> <file.srt> <player_dir> "<dòng mô tả>"
"""
import json
import os
import re
import sys


def main(chap_json, srt, pdir, subtitle):
    d = json.load(open(chap_json, encoding="utf-8"))
    html_p = os.path.join(pdir, "index.html")
    s = open(html_p, encoding="utf-8").read()
    rows = ",\n".join(f"    [{t}, {json.dumps(part, ensure_ascii=False)}, {json.dumps(name, ensure_ascii=False)}]"
                      for t, part, name in d["chapters"])
    s = re.sub(r"const RAW = \[\n.*?\n  \];", "const RAW = [\n" + rows + "\n  ];", s, flags=re.S)
    s = re.sub(r"const BUILT_TOTAL = [\d.]+;", f"const BUILT_TOTAL = {d['total']};", s)
    s = re.sub(r"(<header>\s*<h1>[^<]*</h1>\s*<p>)[^<]*(</p>)", lambda m: m.group(1) + subtitle + m.group(2), s)
    open(html_p, "w", encoding="utf-8").write(s)
    vtt = "WEBVTT\n\n" + re.sub(r"(\d\d:\d\d:\d\d),(\d\d\d)", r"\1.\2", open(srt, encoding="utf-8").read())
    open(os.path.join(pdir, "subs.txt"), "w", encoding="utf-8").write(vtt)
    print("ok:", len(d["chapters"]), "chương,", d["total"], "giây")


if __name__ == "__main__":
    main(*sys.argv[1:5])
