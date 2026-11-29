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
        ├─① Azure Blog RSSとAzure Updates APIから公式情報を取得
        │     - Azure Blog: https://azure.microsoft.com/en-us/blog/feed/ （pagedで過去記事を取得）
        │     - Azure Updates: https://www.microsoft.com/releasecommunications/api/v2/azure （ODataページング）
        ├─② GitHub Models API（openai/gpt-4.1-mini）で日本語記事を自動生成（最大20件）
        │     ※ モデルAPI利用不可時は収集データを日本語テンプレートで整形（フォールバック）
        ├─③ Hugo Markdown形式で記事ファイルを生成
        │     → content/posts/azure-weekly-YYYY-MM-DD.md
        ├─④ リポジトリへコミット・プッシュ
        └─⑤ Hugo ビルド → GitHub Pages デプロイ
```

モデルは、`gpt-4o-mini` より指示追従・推論性能が向上したGPT-4.1 miniを選び、日本語翻訳・要約の品質を高めます。小型モデルを週1回だけ利用し、出力を最大4,000トークンに制限して利用量を抑えます。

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
| AI記事生成 | [GitHub Models](https://github.com/marketplace/models) (openai/gpt-4.1-mini) |
| 言語 | 日本語 |
