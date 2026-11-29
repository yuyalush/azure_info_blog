# ☁️ Azure Tech Blog

Azureに関する最新情報・公式ブログ・注目のGitHubリポジトリをご紹介する技術ブログです。  
[Hugo](https://gohugo.io/) + [PaperMod](https://github.com/adityatelange/hugo-PaperMod) テーマで構築し、GitHub Pages で公開しています。

🌐 **公開URL**: https://yuyalush.github.io/azure_info_blog/

---

## 📂 ディレクトリ構成

```
azure_info_blog/
├── .github/
│   └── workflows/
│       ├── deploy.yml          # mainへのpushで自動ビルド・デプロイ
│       └── weekly-news.yml     # 毎週月曜9:00 JSTにAzureニュースを自動生成・投稿
├── content/
│   └── posts/                  # ブログ記事（Markdown）
├── scripts/
│   └── generate_weekly_news.py # Azure週次ニュース自動生成スクリプト
├── themes/
│   └── PaperMod/               # Hugo テーマ（git submodule）
└── hugo.toml                   # Hugo 設定ファイル
```

---

## 🚀 GitHub Pages 自動デプロイ

`main` ブランチへのプッシュをトリガーに、GitHub Actions が自動でブログをビルド・公開します。

```
main にプッシュ
  └─▶ deploy.yml が起動
        ├─ Hugo でビルド (hugo --minify)
        └─ GitHub Pages へデプロイ
```

**ワークフロー**: [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml)

---

## 📰 Azureウィークリーニュース自動生成

毎週月曜日 **9:00 JST** に GitHub Actions が自動でAzure最新情報をまとめた記事を生成・投稿します。
直近3か月分の再生成は、手動実行で「直近3か月の記事を再生成」を選択した場合のみ行われます。ニュースがない週やAI生成に失敗した週は、既存記事を保持してスキップします。

### 実行フロー

```
毎週月曜 9:00 JST（cron: 0 0 * * 1）
  └─▶ weekly-news.yml が起動
        ├─① 直近30日の未掲載情報を取得
        │     - Azure Blog: https://azure.microsoft.com/en-us/blog/feed/ （pagedで過去記事を取得）
        │     - Azure Updates: https://www.microsoft.com/releasecommunications/api/v2/azure/rss
        ├─② Azure AI Foundry（gpt-6-luna）で日本語記事を自動生成（要約は最大20件、残りは一覧）
        │     └─ 残りの記事はタイトルを日本語に翻訳し「その他の更新」に一覧化
        │     ※ 取得またはAI生成に失敗した場合、英語の記事を公開せずWorkflowを失敗
        ├─③ Hugo Markdown形式で記事ファイルを生成
        │     → content/posts/azure-weekly-YYYY-MM-DD.md
        ├─④ リポジトリへコミット・プッシュ
        └─⑤ Hugo ビルド → GitHub Pages デプロイ
```

記事生成には Azure AI Foundry にデプロイした `gpt-6-luna`（GlobalStandard・従量課金）を使います。GitHub Models は 2026-07-30 に提供終了したため、移行しました。推論モデルのため `max_completion_tokens` と `reasoning_effort: low` で呼び出します（`temperature` は指定できません）。

### Azure との接続（OIDC）

API キーは使わず、GitHub Actions の OIDC で Entra ID にログインし、Azure OpenAI を呼び出します（リソース側でキー認証は無効化済み）。リポジトリの **Variables** に次の値を設定します。

| Variable | 内容 |
|---|---|
| `AZURE_CLIENT_ID` | GitHub Actions 用アプリ登録のクライアント ID |
| `AZURE_TENANT_ID` | テナント ID |
| `AZURE_SUBSCRIPTION_ID` | サブスクリプション ID |
| `AZURE_OPENAI_ENDPOINT` | `https://<リソース名>.cognitiveservices.azure.com` |
| `AZURE_OPENAI_DEPLOYMENT` | デプロイ名（省略時は `gpt-6-luna`） |

アプリ登録には、リポジトリの `environment:github-pages` と `ref:refs/heads/main` のフェデレーション資格情報と、AI リソースへの `Cognitive Services OpenAI User` ロールを付与しています。

ローカルで実行する場合は `az login` したうえで（同じロールが必要）、`AZURE_OPENAI_ENDPOINT` を設定して `python scripts/generate_weekly_news.py` を実行します。

通常実行では、直近30日以内に公開された更新から、既存の `content/posts/*.md` に掲載済みのリンクを除外します。URL照合ではロケール、末尾スラッシュ、不要なクエリ・フラグメントを正規化し、Azure Updatesは `id` で照合します。重要な更新は最大20件まで日本語で要約し、それ以外も日本語タイトルに翻訳して「その他の更新」に掲載します。

手動実行で「直近3か月の記事を再生成」を選択すると、週単位でAzure Updatesの履歴APIとBlogの過去ページを取得して再生成します。0件またはAI生成失敗の週は既存記事を上書きしません。

**ワークフロー**: [`.github/workflows/weekly-news.yml`](.github/workflows/weekly-news.yml)  
**スクリプト**: [`scripts/generate_weekly_news.py`](scripts/generate_weekly_news.py)

### 手動実行

GitHub の **Actions** タブ → **Azure週次ニュース自動生成・公開** → **Run workflow** から手動実行できます。

---

## 🛠️ ローカル開発

### 前提条件

- [Hugo](https://gohugo.io/installation/) (extended版)
- Git

### セットアップ

```bash
git clone --recurse-submodules https://github.com/yuyalush/azure_info_blog.git
cd azure_info_blog
```

### ローカルプレビュー

```bash
hugo server -D
```

ブラウザで http://localhost:1313 を開きます。

### 記事の追加

```bash
hugo new posts/my-article.md
```

`content/posts/my-article.md` が生成されます。`draft: false` に変更すると公開対象になります。

---

## 📝 記事フォーマット

```markdown
---
title: "記事タイトル"
date: 2026-04-06
draft: false
tags:
  - "Azure"
  - "タグ名"
categories:
  - "カテゴリ名"
description: "記事の説明文"
---

本文をここに書きます。
```

---

## ⚙️ 技術スタック

| 項目 | 内容 |
|------|------|
| 静的サイトジェネレーター | [Hugo](https://gohugo.io/) |
| テーマ | [PaperMod](https://github.com/adityatelange/hugo-PaperMod) |
| ホスティング | [GitHub Pages](https://pages.github.com/) |
| CI/CD | [GitHub Actions](https://github.com/features/actions) |
| AI記事生成 | [Azure AI Foundry](https://ai.azure.com/) (gpt-6-luna) |
| 言語 | 日本語 |
