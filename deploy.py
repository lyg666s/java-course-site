#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把当前目录的静态站发布到 GitHub（main + gh-pages）。

为什么不用 git push：本机环境的 HTTPS 代理会拦掉 git 的 CONNECT 隧道，
但 gh api 是通的，所以走 Git Data API 提交。等价于 push。

用法：
    1. 覆盖 index.html / chapters.md（重新生成后复制过来）
    2. python3 deploy.py
"""
import base64
import json
import subprocess
import sys

OWNER, REPO = "lyg666s", "java-course-site"
FILES = ["index.html", "README.md", "chapters.md", ".nojekyll", "deploy.py"]


def gh(args, data=None):
    cmd = ["gh", "api"] + args
    if data is not None:
        p = "/tmp/_gh_body.json"
        with open(p, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
        cmd += ["--input", p]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("FAIL:", " ".join(cmd))
        print(r.stderr[:900])
        sys.exit(1)
    return json.loads(r.stdout) if r.stdout.strip() else {}


def blob(path):
    content = base64.b64encode(open(path, "rb").read()).decode()
    return gh([f"repos/{OWNER}/{REPO}/git/blobs", "-X", "POST"],
              {"content": content, "encoding": "base64"})["sha"]


def tree(entries):
    return gh([f"repos/{OWNER}/{REPO}/git/trees", "-X", "POST"],
              {"tree": entries})["sha"]


def commit(tree_sha, msg, parents):
    return gh([f"repos/{OWNER}/{REPO}/git/commits", "-X", "POST"],
              {"message": msg, "tree": tree_sha, "parents": parents})["sha"]


def ref(branch):
    return gh([f"repos/{OWNER}/{REPO}/git/ref/heads/{branch}"])["object"]["sha"]


def move(branch, sha):
    gh([f"repos/{OWNER}/{REPO}/git/refs/heads/{branch}", "-X", "PATCH"],
       {"sha": sha, "force": True})


def main():
    head = ref("main")
    entries = [{"path": p, "mode": "100644", "type": "blob", "sha": blob(p)} for p in FILES]
    c1 = commit(tree(entries), "update: 重新生成站点", [head])
    move("main", c1)
    print(f"main      {head[:8]} -> {c1[:8]}")

    pages = [{"path": p, "mode": "100644", "type": "blob", "sha": blob(p)}
             for p in ["index.html", ".nojekyll"]]
    c2 = commit(tree(pages), "deploy: 静态站", [c1])
    move("gh-pages", c2)
    print(f"gh-pages  -> {c2[:8]}")
    print("GitHub Pages 约 30 秒后自动重建：https://lyg666s.github.io/java-course-site/")


if __name__ == "__main__":
    main()
