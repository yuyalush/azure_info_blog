#!/usr/bin/env python3
"""Azure週次ニュース記事を自動生成するスクリプト

Azure AI Foundry（Azure OpenAI）でAzure公式情報を日本語まとめ記事に変換し、
Hugo用Markdownファイルとして出力します。
"""

import datetime
import glob
import html
import json
import os
import re
import sys
import time
from itertools import count
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlencode, urlsplit, urlunsplit
from urllib.request import urlopen

import feedparser
from openai import OpenAI

AZURE_BLOG_FEED = "https://azure.microsoft.com/en-us/blog/feed/"
AZURE_UPDATES_API = "https://www.microsoft.com/releasecommunications/api/v2/azure"
AZURE_UPDATES_RSS = "https://www.microsoft.com/releasecommunications/api/v2/azure/rss"
MAX_FEED_PAGES = 30
UPDATES_PAGE_SIZE = 100
HTTP_RETRIES = 3

DEFAULT_DEPLOYMENT = "gpt-6-luna"
COGNITIVE_SERVICES_SCOPE = "https://cognitiveservices.azure.com/.default"
REASONING_EFFORT = "low"
MAX_ARTICLES = 20
AI_INPUT_LIMIT = 30
TITLE_TRANSLATION_BATCH_SIZE = 40
RECENT_DAYS = 30
# 推論モデルは推論トークンも上限に含むため、余裕を持たせる
MAX_OUTPUT_TOKENS = 16000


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


def parse_date(value):
    """フィード/APIの日付値をdateに変換する"""
    if isinstance(value, (tuple, list)):
        return datetime.date(*value[:3])
    if not value:
        return None
    try:
        return datetime.date.fromisoformat(str(value)[:10])
    except ValueError:
        return None


def clean_html(value):
    """HTMLを除去してテキストを返す"""
    text = html.unescape(re.sub(r"<[^>]+>", " ", value or ""))
    return " ".join(text.split())


def read_url_with_retry(url):
    """一時的なHTTP/ネットワーク障害時にURLを最大3回試行する"""
    for attempt in range(HTTP_RETRIES):
        try:
            with urlopen(url, timeout=30) as response:
                return response.read()
        except Exception as e:
            if isinstance(e, HTTPError):
                retryable = e.code in (408, 429, 500, 502, 503, 504)
            else:
                retryable = isinstance(
                    e,
                    (URLError, TimeoutError, ConnectionError, OSError),
                )
            if not retryable or attempt + 1 == HTTP_RETRIES:
                raise RuntimeError(
                    f"HTTP取得失敗 ({attempt + 1}/{HTTP_RETRIES}): {url}: {e}"
                ) from e
            delay = attempt + 1
            print(
                f"Warning: HTTP取得を再試行します "
                f"({attempt + 1}/{HTTP_RETRIES}, {delay}秒後): {url}: {e}",
                file=sys.stderr,
            )
            time.sleep(delay)


def fetch_blog_entries(start_date, end_date):
    """Azure Blog RSSを過去ページへ辿り、対象期間の記事を返す"""
    entries = []
    for page in range(1, MAX_FEED_PAGES + 1):
        feed_url = AZURE_BLOG_FEED if page == 1 else f"{AZURE_BLOG_FEED}?paged={page}"
        try:
            feed = feedparser.parse(read_url_with_retry(feed_url))
        except Exception as e:
            print(f"Warning: {feed_url} の取得失敗: {e}", file=sys.stderr)
            raise RuntimeError(f"Azure Blog取得失敗: {e}") from e

        page_entries = []
        page_dates = []
        for item in feed.entries:
            pub_date = parse_date(
                item.get("published_parsed") or item.get("updated_parsed")
            )
            if pub_date:
                page_dates.append(pub_date)
            if not pub_date or not start_date <= pub_date <= end_date:
                continue
            page_entries.append({
                "source": "blog",
                "title": (item.get("title") or "").strip(),
                "link": item.get("link", ""),
                "summary": clean_html(item.get("summary", ""))[:400],
                "published": pub_date.isoformat(),
                "status": "",
                "tags": [],
            })
        entries.extend(page_entries)
        if not feed.entries or (page_dates and min(page_dates) < start_date):
            break
    return entries


def fetch_updates_rss_entries(start_date, end_date):
    """Azure Updates RSSから対象期間の更新を取得"""
    try:
        feed = feedparser.parse(read_url_with_retry(AZURE_UPDATES_RSS))
    except Exception as e:
        raise RuntimeError(f"Azure Updates RSS取得失敗: {e}") from e

    entries = []
    for item in feed.entries:
        pub_date = parse_date(
            item.get("published_parsed") or item.get("updated_parsed")
        )
        if not pub_date or not start_date <= pub_date <= end_date:
            continue
        item_id = ""
        query = parse_qs(urlsplit(item.get("link", "")).query)
        if query.get("id"):
            item_id = query["id"][0]
        tags = [
            str(tag.get("term", "") or "").strip()
            for tag in item.get("tags", [])
            if isinstance(tag, dict) and tag.get("term")
        ]
        statuses = {
            "launched": "Launched",
            "in preview": "In preview",
            "in development": "In development",
        }
        status = next(
            (statuses[tag.casefold()] for tag in tags if tag.casefold() in statuses),
            "",
        )
        entries.append({
            "source": "updates",
            "title": (item.get("title") or "").strip(),
            "link": (
                f"https://azure.microsoft.com/updates?id={item_id}"
                if item_id else item.get("link", "")
            ),
            "summary": clean_html(item.get("summary", ""))[:400],
            "published": pub_date.isoformat(),
            "status": status,
            "tags": tags,
        })
    return entries


def fetch_updates_entries(start_date, end_date):
    """Release Communications OData APIをページングして対象期間の更新を返す"""
    entries = []
    for skip in count(0, UPDATES_PAGE_SIZE):
        query = urlencode({
            "$filter": (
                f"created ge {start_date.isoformat()}T00:00:00Z and "
                f"created lt {(end_date + datetime.timedelta(days=1)).isoformat()}T00:00:00Z"
            ),
            "$orderby": "created desc",
            "$top": UPDATES_PAGE_SIZE,
            "$skip": skip,
        })
        request_url = f"{AZURE_UPDATES_API}?{query}"
        try:
            page = json.loads(read_url_with_retry(request_url).decode("utf-8"))
        except Exception as e:
            print(f"Warning: {request_url} の取得失敗: {e}", file=sys.stderr)
            raise RuntimeError(f"Azure Updates取得失敗: {e}") from e

        for item in page.get("value", []):
            pub_date = parse_date(item.get("created"))
            if not pub_date or not start_date <= pub_date <= end_date:
                continue
            item_id = item.get("id", "")
            tags = item.get("tags", [])
            if isinstance(tags, str):
                tags = [tags]
            elif isinstance(tags, list):
                tags = [
                    str(tag.get("name", tag.get("title", "")) or "") if isinstance(tag, dict)
                    else str(tag or "")
                    for tag in tags
                ]
            else:
                tags = []
            entries.append({
                "source": "updates",
                "title": (item.get("title") or "").strip(),
                "link": f"https://azure.microsoft.com/updates?id={item_id}",
                "summary": clean_html(item.get("description", ""))[:400],
                "published": pub_date.isoformat(),
                "status": item.get("status", ""),
                "tags": tags,
            })

        if len(page.get("value", [])) < UPDATES_PAGE_SIZE:
            break
    return entries


def fetch_entries(start_date, end_date):
    """過去分再生成用にAzure BlogとAzure Updates APIから週次エントリを取得"""
    entries = []
    failures = []
    for fetcher in (fetch_blog_entries, fetch_updates_entries):
        try:
            entries.extend(fetcher(start_date, end_date))
        except Exception as e:
            failures.append(str(e))
    if failures:
        raise RuntimeError("; ".join(failures))
    return entries


def normalize_url(url):
    """照合用URLをロケール・余分なクエリ・フラグメントなしに正規化する"""
    try:
        parsed = urlsplit(url.strip().rstrip(".,;:'\""))
    except ValueError:
        return ""
    if not parsed.scheme or not parsed.netloc:
        return ""

    scheme = parsed.scheme.lower()
    host = parsed.netloc.lower()
    path = re.sub(r"^/[a-z]{2}(?:-[a-z]{2})?(?=/|$)", "", parsed.path, flags=re.IGNORECASE)
    if path != "/":
        path = path.rstrip("/")

    query = ""
    if path.rstrip("/").lower().endswith("/updates"):
        update_id = parse_qs(parsed.query).get("id", [])
        if update_id:
            query = urlencode({"id": update_id[0]})
    return urlunsplit((scheme, host, path, query, ""))


def extract_posted_links(posts_dir="content/posts"):
    """既存記事に掲載済みのリンクを正規化して集める"""
    links = set()
    for filepath in glob.glob(os.path.join(posts_dir, "*.md")):
        try:
            with open(filepath, encoding="utf-8") as post:
                content = post.read()
        except OSError:
            continue
        for match in re.findall(r"https?://[^\s<>()\]]+", content, flags=re.IGNORECASE):
            normalized = normalize_url(match)
            if normalized:
                links.add(normalized)
    return links


def filter_unpublished_entries(entries, posted_links, cutoff_date, end_date):
    """30日以内かつ既存記事に掲載されていないリンクのみ返す"""
    unique = []
    seen = set()
    for entry in entries:
        pub_date = parse_date(entry.get("published"))
        link = normalize_url(entry.get("link", ""))
        if not pub_date or not cutoff_date <= pub_date <= end_date or not link:
            continue
        if link in posted_links or link in seen:
            continue
        seen.add(link)
        unique.append(entry)
    unique.sort(key=lambda e: (e["published"], normalize_url(e["link"])), reverse=True)
    return unique


def select_ai_entries(entries, limit=AI_INPUT_LIMIT):
    """両ソースを確保しつつGA・Retirementを優先してAI入力を選ぶ"""
    def rank(entry):
        tags = entry.get("tags", [])
        if isinstance(tags, str):
            tags = [tags]
        status = (entry.get("status") or "").casefold()
        is_priority = status == "launched" or any(
            "retirement" in str(tag).casefold() for tag in tags
        )
        return (is_priority, entry["published"], entry["link"], entry["title"])

    grouped = {}
    unique_entries = {}
    for entry in entries:
        key = entry.get("link") or f"{entry.get('source')}:{entry.get('title')}"
        unique_entries.setdefault(key, entry)
    for entry in unique_entries.values():
        grouped.setdefault(entry.get("source", "unknown"), []).append(entry)
    for source_entries in grouped.values():
        source_entries.sort(key=rank, reverse=True)

    sources = sorted(grouped)
    quota = limit // len(sources) if sources else 0
    selected = []
    selected_links = set()
    for source in sources:
        for entry in grouped[source][:quota]:
            if entry["link"] not in selected_links:
                selected.append(entry)
                selected_links.add(entry["link"])

    remaining = sorted(
        (
            entry for entry in unique_entries.values()
            if entry["link"] not in selected_links
        ),
        key=rank,
        reverse=True,
    )
    selected.extend(remaining[:limit - len(selected)])
    selected.sort(key=lambda entry: (entry["published"], entry["link"]), reverse=True)
    return selected


def get_ai_settings():
    """Azure OpenAI の接続先とデプロイ名を環境変数から取得する"""
    endpoint = os.environ.get("AZURE_OPENAI_ENDPOINT", "").strip().rstrip("/")
    if not endpoint:
        raise RuntimeError("AZURE_OPENAI_ENDPOINT が設定されていません")
    deployment = os.environ.get("AZURE_OPENAI_DEPLOYMENT", "").strip() or DEFAULT_DEPLOYMENT
    return endpoint, deployment


def create_token_provider():
    """Entra ID（GitHub Actions では OIDC ログイン）のトークンを返す関数を作る"""
    from azure.identity import DefaultAzureCredential, get_bearer_token_provider

    return get_bearer_token_provider(DefaultAzureCredential(), COGNITIVE_SERVICES_SCOPE)


def create_client(api_key):
    """Azure OpenAI v1 エンドポイント向けのクライアントを作る"""
    endpoint, _ = get_ai_settings()
    return OpenAI(base_url=f"{endpoint}/openai/v1/", api_key=api_key)


def complete(client, prompt):
    """推論モデル向けのパラメーターでチャット補完を呼び出す"""
    _, deployment = get_ai_settings()
    response = client.chat.completions.create(
        model=deployment,
        messages=[{"role": "user", "content": prompt}],
        max_completion_tokens=MAX_OUTPUT_TOKENS,
        reasoning_effort=REASONING_EFFORT,
    )
    if isinstance(response, str) or not getattr(response, "choices", None):
        raise ValueError(f"AI応答の形式が不正です: {str(response)[:200]}")
    choice = response.choices[0]
    if getattr(choice, "finish_reason", None) == "length":
        raise ValueError("AI応答が出力トークン上限に達しました")
    return choice.message.content


def generate_with_ai(entries, start_date, end_date, api_key):
    """Azure OpenAI で日本語記事を生成"""
    client = create_client(api_key)

    period = f"{start_date.strftime('%Y年%m月%d日')}〜{end_date.strftime('%Y年%m月%d日')}"
    selected_entries = select_ai_entries(
        entries,
        limit=min(MAX_ARTICLES, AI_INPUT_LIMIT),
    )
    news_items = []
    for entry in selected_entries:
        metadata = [entry.get("source", "Azure")]
        if entry.get("status"):
            metadata.append(entry["status"])
        if entry.get("tags"):
            tags = entry["tags"] if isinstance(entry["tags"], list) else [entry["tags"]]
            metadata.extend(str(tag) for tag in tags)
        news_items.append(
            f"- [{entry['title']}]({entry['link']}) "
            f"({entry['published']} / {', '.join(metadata)})\n"
            f"  {entry['summary']}"
        )
    news_text = "\n".join(news_items)

    prompt = f"""あなたはAzureの技術情報を日本語でまとめる専門ブログライターです。
以下の{period}のAzure公式情報を元に、日本語のAzureウィークリーニュース記事を作成してください。

## 収集した情報
{news_text}

## 出力要件
- 紹介文、見出し、要約は必ず日本語で書く。英語の元記事情報は日本語に翻訳し、英語の文章をそのまま転載しない（製品名・固有名詞・元記事タイトル・URLを除く）
- Hugo Markdown形式で本文のみ出力（front matterと記事タイトルの「# 」見出しは含めず、「## 」見出しから始める）
- 冒頭に「今週のハイライト」を箇条書きで3〜5件まとめる
- 続いてカテゴリ別（AI・機械学習、コンピューティング、セキュリティ、開発ツール、その他）に整理
- 各ニュースを2〜3文で日本語要約し、元記事リンクを必ず付ける
- 各ニュースの見出しは元タイトルを日本語に翻訳し、要約対象は最大{MAX_ARTICLES}件までとする
- エンジニア向けの簡潔・実用的な文体で書く
"""

    return complete(client, prompt)


def translate_titles_with_ai(entries, api_key):
    """一覧掲載用タイトルをAIで日本語に翻訳する"""
    client = create_client(api_key)
    translated = []
    for offset in range(0, len(entries), TITLE_TRANSLATION_BATCH_SIZE):
        batch = entries[offset:offset + TITLE_TRANSLATION_BATCH_SIZE]
        titles = json.dumps([entry["title"] for entry in batch], ensure_ascii=False)
        content = complete(
            client,
            "次のAzureニュースのタイトルを日本語に翻訳してください。"
            "製品名などの固有名詞は維持してください。"
            "入力と同じ順序・件数の日本語タイトルだけをJSON配列で返し、"
            "説明やMarkdownは付けないでください。\n"
            f"{titles}",
        )
        try:
            batch_titles = json.loads(content)
        except (TypeError, json.JSONDecodeError) as e:
            raise ValueError(f"タイトル翻訳結果が不正です: {e}") from e
        if (
            not isinstance(batch_titles, list)
            or len(batch_titles) != len(batch)
            or any(not isinstance(title, str) or not title.strip() for title in batch_titles)
        ):
            raise ValueError("タイトル翻訳の件数または形式が不正です")
        translated.extend(title.strip() for title in batch_titles)
    return translated


def strip_leading_h1(text):
    """ページタイトルと重複する先頭の H1 見出しを取り除く"""
    if not text:
        return text
    lines = text.lstrip().splitlines()
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
    return "\n".join(lines).lstrip("\n")


def generate_article_body(entries, start_date, end_date, api_key):
    """要約記事と、要約対象外タイトルの日本語リンク一覧を組み立てる"""
    prioritized = select_ai_entries(entries, limit=MAX_ARTICLES)
    summarized_links = {normalize_url(entry["link"]) for entry in prioritized}
    remaining = [
        entry for entry in entries
        if normalize_url(entry["link"]) not in summarized_links
    ]

    summary = strip_leading_h1(generate_with_ai(prioritized, start_date, end_date, api_key))
    if not summary or not summary.strip():
        raise ValueError("AI生成結果が空です")

    if remaining:
        titles = translate_titles_with_ai(remaining, api_key)
        lines = ["", "## その他の更新", ""]
        for entry, title in zip(remaining, titles):
            lines.append(
                f"- [{title}]({entry['link']}) "
                f"（公開日: {entry['published']}）"
            )
        summary += "\n" + "\n".join(lines)
    return summary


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

    try:
        entries = fetch_entries(start, end)
    except Exception as e:
        print(f"Warning: ニュース取得失敗 ({type(e).__name__}: {e})")
        if overwrite:
            print(f"再生成スキップ（ニュース取得失敗）: {filepath}")
            return
        raise RuntimeError(f"ニュース取得失敗: {e}") from e
    print(f"  {len(entries)}件 <- Azure Blog / Azure Updates")

    # 重複除去（リンクで判定）して新しい順に並べる
    seen: set[str] = set()
    unique = []
    for e in entries:
        if e["link"] not in seen:
            seen.add(e["link"])
            unique.append(e)
    unique.sort(key=lambda e: (e["published"], e["link"], e["title"]), reverse=True)
    print(f"取得完了: {len(unique)}件（重複除去後）")

    if overwrite and not unique:
        print(f"再生成スキップ（対象期間のニュースなし）: {filepath}")
        return

    if not unique:
        print(f"スキップ（対象期間のニュースなし）: {filepath}")
        return

    try:
        print("Azure OpenAI で記事生成中...")
        body = generate_article_body(unique, start, end, token)
        print("AI生成完了")
    except Exception as e:
        print(f"Warning: AI生成失敗 ({type(e).__name__}: {e})")
        if overwrite:
            print(f"再生成スキップ（AI生成失敗）: {filepath}")
            return
        raise RuntimeError(f"AI生成失敗: {e}") from e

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


def generate_normal_post(today, token):
    """直近30日の未掲載記事を既存の実行週記事に追加する"""
    start, end = get_week_range(today)
    filepath = f"content/posts/azure-weekly-{start.strftime('%Y-%m-%d')}.md"
    cutoff_date = today - datetime.timedelta(days=RECENT_DAYS)
    try:
        entries = (
            fetch_blog_entries(cutoff_date, today)
            + fetch_updates_rss_entries(cutoff_date, today)
        )
    except Exception as e:
        raise RuntimeError(f"ニュース取得失敗: {e}") from e

    posted_links = extract_posted_links()
    unpublished = filter_unpublished_entries(entries, posted_links, cutoff_date, today)
    print(f"直近30日の未掲載ニュース: {len(unpublished)}件")
    if not unpublished:
        print(f"スキップ（新しい未掲載記事なし）: {filepath}")
        return None

    try:
        body = generate_article_body(unpublished, cutoff_date, today, token)
    except Exception as e:
        print(f"Warning: AI生成失敗 ({type(e).__name__}: {e})")
        raise RuntimeError(f"AI生成失敗: {e}") from e

    if os.path.exists(filepath):
        with open(filepath, "a", encoding="utf-8") as post:
            post.write(f"\n\n---\n\n## 追加更新（{today.isoformat()}）\n\n{body}\n")
        print(f"記事に未掲載分を追加: {filepath}")
    else:
        _, content = build_post(body, start, end)
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as post:
            post.write(content)
        print(f"記事作成: {filepath}")
    return filepath


def main():
    try:
        get_ai_settings()
        token = create_token_provider()
    except Exception as e:
        print(f"Error: Azure OpenAI の設定に失敗しました: {e}", file=sys.stderr)
        sys.exit(1)

    regenerate_recent = os.environ.get("REGENERATE_RECENT") == "true"
    try:
        if regenerate_recent:
            week_ranges = get_recent_week_ranges()
            print(f"直近3か月の記事を再生成: {len(week_ranges)}週")
            for start, end in week_ranges:
                print(f"対象期間: {start} 〜 {end}")
                generate_post(start, end, token, overwrite=True)
            return

        filepath = generate_normal_post(datetime.date.today(), token)
        gha_output = os.environ.get("GITHUB_OUTPUT")
        if gha_output and filepath:
            with open(gha_output, "a", encoding="utf-8") as output:
                output.write(f"filepath={filepath}\n")
    except Exception as e:
        print(f"Error: ニュース記事生成に失敗しました: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
