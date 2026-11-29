#!/usr/bin/env python3
"""Azure週次ニュース記事を自動生成するスクリプト

GitHub Models API (openai/gpt-4.1-mini) でAzure公式RSSフィードを日本語まとめ記事に変換し、
Hugo用Markdownファイルとして出力します。
"""

import datetime
import os
import re
import sys

import feedparser
from openai import OpenAI

AZURE_FEEDS = [
    "https://azure.microsoft.com/en-us/blog/feed/",
    "https://azure.microsoft.com/en-us/updates/feed/",
]

GITHUB_MODELS_ENDPOINT = "https://models.github.ai/inference"
MODEL_NAME = "openai/gpt-4.1-mini"
MAX_ARTICLES = 20
AI_INPUT_LIMIT = 30
MAX_OUTPUT_TOKENS = 4000


def get_week_range(today=None):
    """先週の月曜〜日曜の日付範囲を返す"""
    today = today or datetime.date.today()
    last_monday = today - datetime.timedelta(days=today.weekday() + 7)
    last_sunday = last_monday + datetime.timedelta(days=6)
    return last_monday, last_sunday


def get_recent_week_ranges(today=None):
    """直近90日間に開始した週の記事期間を返す"""
    today = today or datetime.date.today()
    cutoff = today - datetime.timedelta(days=90)
    first_monday = cutoff + datetime.timedelta(days=(7 - cutoff.weekday()) % 7)
    last_monday, _ = get_week_range(today)

    ranges = []
    start = first_monday
    while start <= last_monday:
        ranges.append((start, start + datetime.timedelta(days=6)))
        start += datetime.timedelta(days=7)
    return ranges


def fetch_entries(feed_url, start_date, end_date):
    """RSS feedから指定期間のエントリを取得"""
    try:
        feed = feedparser.parse(feed_url)
        result = []
        for entry in feed.entries:
            pub_date = None
            for attr in ("published_parsed", "updated_parsed"):
                t = getattr(entry, attr, None)
                if t:
                    pub_date = datetime.date(*t[:3])
                    break
            if pub_date and start_date <= pub_date <= end_date:
                summary = re.sub(r"<[^>]+>", "", entry.get("summary", ""))[:400].strip()
                result.append({
                    "title": entry.get("title", "").strip(),
                    "link": entry.get("link", ""),
                    "summary": summary,
                    "published": pub_date.isoformat(),
                })
        return result
    except Exception as e:
        print(f"Warning: {feed_url} の取得失敗: {e}", file=sys.stderr)
        return []


def generate_with_ai(entries, start_date, end_date, github_token):
    """GitHub Models API (openai/gpt-4.1-mini) で日本語記事を生成"""
    client = OpenAI(base_url=GITHUB_MODELS_ENDPOINT, api_key=github_token)

    period = f"{start_date.strftime('%Y年%m月%d日')}〜{end_date.strftime('%Y年%m月%d日')}"
    news_text = "\n".join(
        f"- [{e['title']}]({e['link']}) ({e['published']})\n  {e['summary']}"
        for e in entries[:AI_INPUT_LIMIT]
    )

    prompt = f"""あなたはAzureの技術情報を日本語でまとめる専門ブログライターです。
以下の{period}のAzure公式情報を元に、日本語のAzureウィークリーニュース記事を作成してください。

## 収集した情報
{news_text}

## 出力要件
- 紹介文、見出し、要約は必ず日本語で書く。英語の元記事情報は日本語に翻訳し、英語の文章をそのまま転載しない（製品名・固有名詞・元記事タイトル・URLを除く）
- Hugo Markdown形式で本文のみ出力（front matterは含めない）
- 冒頭に「今週のハイライト」を箇条書きで3〜5件まとめる
- 続いてカテゴリ別（AI・機械学習、コンピューティング、セキュリティ、開発ツール、その他）に整理
- 各ニュースを2〜3文で日本語要約し、元記事リンクを必ず付ける
- 個別ニュースの掲載は最大{MAX_ARTICLES}件までとする
- エンジニア向けの簡潔・実用的な文体で書く
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=MAX_OUTPUT_TOKENS,
        temperature=0.7,
    )
    return response.choices[0].message.content


def generate_simple(entries, start_date, end_date):
    """AIなしのシンプルなフォールバック記事生成"""
    period = f"{start_date.strftime('%Y年%m月%d日')}〜{end_date.strftime('%Y年%m月%d日')}"

    if not entries:
        return (
            f"今週（{period}）はAzureの主要アップデートが見つかりませんでした。\n\n"
            "最新情報は下記公式サイトをご確認ください。\n\n"
            "- [Azure ブログ](https://azure.microsoft.com/ja-jp/blog/)\n"
            "- [Azure アップデート](https://azure.microsoft.com/ja-jp/updates/)\n"
        )

    lines = [
        f"今週（{period}）のAzure最新情報をまとめてお届けします。\n",
        "## 今週のアップデート\n",
    ]
    recent_entries = sorted(
        entries,
        key=lambda e: (e["published"], e["link"], e["title"]),
        reverse=True,
    )
    for e in recent_entries[:MAX_ARTICLES]:
        lines.append(f"### [{e['title']}]({e['link']})")
        lines.append(f"*公開日: {e['published']}*\n")
        lines.append("この更新の詳細は、リンク先の公式記事をご確認ください。\n")
    lines += [
        "---",
        "*この記事は自動生成されました。詳細は各リンク先をご確認ください。*",
    ]
    return "\n".join(lines)


def build_post(body, start_date, end_date, publish_date=None):
    """Hugo front matter + 本文を組み合わせてファイルパスと内容を返す"""
    period_start = start_date.strftime("%Y年%m月%d日")
    period_end = end_date.strftime("%Y年%m月%d日")
    today = (publish_date or datetime.date.today()).isoformat()
    filepath = f"content/posts/azure-weekly-{start_date.strftime('%Y-%m-%d')}.md"

    front_matter = f"""---
title: "Azureウィークリーニュース（{period_start}〜{period_end}）"
date: {today}
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "{period_start}〜{period_end}のAzure最新情報をまとめてお届けします。"
---
"""
    return filepath, front_matter + body


def get_existing_publish_date(filepath):
    """既存記事の日付が取得できれば返す"""
    try:
        with open(filepath, encoding="utf-8") as post:
            match = re.search(r"^date:\s*['\"]?(\d{4}-\d{2}-\d{2})", post.read(), re.MULTILINE)
        if match:
            return datetime.date.fromisoformat(match.group(1))
    except (OSError, ValueError):
        pass
    return None


def generate_post(start, end, token, overwrite=False):
    filepath = f"content/posts/azure-weekly-{start.strftime('%Y-%m-%d')}.md"
    exists = os.path.exists(filepath)
    if exists and not overwrite:
        print(f"スキップ（既存）: {filepath}")
        return

    entries = []
    for url in AZURE_FEEDS:
        batch = fetch_entries(url, start, end)
        print(f"  {len(batch)}件 <- {url}")
        entries.extend(batch)

    # 重複除去（リンクで判定）して新しい順に並べる
    seen: set[str] = set()
    unique = []
    for e in entries:
        if e["link"] not in seen:
            seen.add(e["link"])
            unique.append(e)
    unique.sort(key=lambda e: (e["published"], e["link"], e["title"]), reverse=True)
    print(f"取得完了: {len(unique)}件（重複除去後）")

    if overwrite and exists and not unique:
        print(f"再生成スキップ（対象期間のニュースなし）: {filepath}")
        return

    body = None
    ai_failed = False
    if unique:
        try:
            print("GitHub Models API で記事生成中...")
            body = generate_with_ai(unique, start, end, token)
            if not body or not body.strip():
                raise ValueError("AI生成結果が空です")
            print("AI生成完了")
        except Exception as e:
            ai_failed = True
            print(
                f"Warning: AI生成失敗 ({type(e).__name__}: {e})、"
                "シンプル形式にフォールバック"
            )

    if overwrite and exists and ai_failed:
        print(f"再生成スキップ（AI生成失敗）: {filepath}")
        return

    if body is None:
        body = generate_simple(unique, start, end)

    publish_date = get_existing_publish_date(filepath) if exists and overwrite else None
    if overwrite and publish_date is None:
        publish_date = end + datetime.timedelta(days=1)
    _, content = build_post(body, start, end, publish_date)

    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    if overwrite and exists:
        print(f"再生成上書き: {filepath}")
    else:
        print(f"記事作成: {filepath}")


def main():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print("Error: GITHUB_TOKEN が設定されていません", file=sys.stderr)
        sys.exit(1)

    regenerate_recent = os.environ.get("REGENERATE_RECENT") == "true"
    if regenerate_recent:
        week_ranges = get_recent_week_ranges()
        print(f"直近3か月の記事を再生成: {len(week_ranges)}週")
    else:
        week_ranges = [get_week_range()]

    for start, end in week_ranges:
        print(f"対象期間: {start} 〜 {end}")
        generate_post(start, end, token, overwrite=regenerate_recent)

    if not regenerate_recent:
        gha_output = os.environ.get("GITHUB_OUTPUT")
        if gha_output:
            filepath = f"content/posts/azure-weekly-{week_ranges[0][0].strftime('%Y-%m-%d')}.md"
            with open(gha_output, "a") as f:
                f.write(f"filepath={filepath}\n")


if __name__ == "__main__":
    main()
