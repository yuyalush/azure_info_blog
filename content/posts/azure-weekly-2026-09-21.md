---
title: "Azureウィークリーニュース（2026年09月21日〜2026年09月27日）"
date: 2026-09-28
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "2026年09月21日〜2026年09月27日のAzure最新情報をまとめてお届けします。"
---
## 今週のハイライト

- Microsoft FoundryでGPT-6シリーズやClaude Opus 5.5が紹介され、AIエージェント向けのモデル選択肢が広がりました。
- AKSのFlex Nodesがパブリックプレビューとなり、ハイブリッドやエッジのコンピューティング資源をAzure上のAKSコントロールプレーンに接続できるようになります。
- VM復元ポイントのInstant Accessが一般提供され、対象ディスクの復元開始を早められるようになりました。
- Azure FunctionsではPowerShell 7.6のサポートが一般提供されました。一方、.NET 8／9やPowerShell 7.4などのサポート終了が告知されています。
- Azure HorizonDBでPostgreSQL 18のパブリックプレビューが始まりました。

## AI・機械学習

### Microsoft FoundryにGPT-6 Astra、Sol、Lunaが登場

Microsoft Foundryで、GPT-6 Astra、Sol、Lunaが紹介されました。AIエージェントや複雑なワークフロー、大量処理に向けたモデルの選択肢として、用途に応じた活用が期待されます。  
[元記事（英語）](https://azure.microsoft.com/en-us/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/)

### 長時間のコーディングや知識作業に対応するClaude Opus 5.5

Claude Opus 5.5がMicrosoft Foundryで利用可能になりました。コードベースにまたがる機能開発や複雑な問題の調査、多数の資料の統合など、複数段階にわたる作業への活用が紹介されています。  
[元記事（英語）](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/claude-opus-5-5-comes-to-microsoft-foundry-for-long-running-coding-and-knowledge/4558051)

### モデルの選択肢や音声エージェント、継続的な最適化でエージェント開発を加速

Azureのブログでは、モデル選択肢の拡大、音声エージェント、継続的な最適化を通じて、AIエージェントをより速く提供するための取り組みが紹介されました。モデルの進化に合わせて、アプリケーション全体を作り直さずに活用し続ける考え方が示されています。  
[元記事（英語）](https://azure.microsoft.com/en-us/blog/ship-agents-faster-with-expanded-model-choice-voice-agents-and-continuous-optimization/)

### エージェントを前提としたプラットフォーム設計

AIを既存システムに追加するだけでなく、エージェントが業務を担うことを前提にソフトウェアを設計する考え方が紹介されました。エージェント中心のプラットフォームでは、従来とは異なる設計上の判断が必要になると説明されています。  
[元記事（英語）](https://azure.microsoft.com/en-us/blog/designing-agent-first-platforms-what-changes-when-agents-do-the-work/)

## コンピューティング

### AKS向けFlex Nodesがパブリックプレビュー

Flex Nodesは、ハイブリッド環境やエッジ環境のコンピューティング資源を、Azure上のAKSコントロールプレーンに接続するための展開オプションです。完全なKubernetesクラスターを個別に運用するのではなく、遅延、規制、主権要件に応じて計算資源を管理・保護しながら、一貫したKubernetes管理を目指せます。  
[公式情報](https://azure.microsoft.com/updates?id=571919)

### VM復元ポイントのInstant Accessが一般提供

Premium v2またはUltraディスクをデータディスクとして使用するVMのアプリケーション整合性復元ポイントで、Instant Accessが一般提供されました。スナップショット作成後、バックグラウンドのデータ複製が完了する前からディスクの復元を開始できるため、復旧目標時間の短縮につながります。  
[公式情報](https://azure.microsoft.com/updates?id=572573)

## セキュリティ

### Azure Sphere OS 26.09が一般提供

Azure Sphere OS 26.09がRetailフィードで提供されました。OSのみの更新でSDKの更新はなく、インターネットに接続されたデバイスにはクラウド経由で配信されます。今回のリリースでは、基盤となるLinuxカーネルが5.10系から6.1系に移行します。  
[公式情報](https://azure.microsoft.com/updates?id=572579)

### .NET 8／9のサポートは2026年11月10日に終了

Azure Functionsにおける.NET 8および.NET 9のサポートは、2026年11月10日に終了する予定です。対象のFunction Appは動作を続けますが、以降はセキュリティ更新やサポートが提供されないため、期限までに.NET 10への移行が必要です。  
[公式情報](https://azure.microsoft.com/updates?id=572838)

### PowerShell 7.4のサポートは2026年11月10日に終了

Azure FunctionsにおけるPowerShell 7.4のサポートも、2026年11月10日に終了します。引き続きセキュリティ更新とサポートを受けるには、期限までにPowerShell 7.6へ移行してください。  
[公式情報](https://azure.microsoft.com/updates?id=572770)

### Node.js 22のサポートは2027年4月30日に終了

Azure FunctionsにおけるNode.js 22のサポートは、2027年4月30日に終了する予定です。サポート終了後はセキュリティ更新やサポートが提供されなくなるため、Node.js 24への移行を計画してください。  
[公式情報](https://azure.microsoft.com/updates?id=572771)

## 開発ツール

### VS CodeでAzureアプリ構築を支援するCopilot体験がプレビュー

GitHub Copilotを使い、アイデアからAzureアプリのデプロイまでを段階的に進めるガイド付き体験がプレビューとして発表されました。自由形式のチャットだけに頼らず、構造化されたワークフローでアプリ構築を進められることを目指しています。  
[公式情報](https://azure.microsoft.com/updates?id=572214)

### Azure FunctionsでPowerShell 7.6のサポートが一般提供

Azure FunctionsでPowerShell 7.6が一般提供され、ローカルで開発したアプリをFunctionsの各プランにデプロイできるようになりました。PowerShell 7.4のサポート終了も告知されているため、対象アプリのランタイム更新を検討してください。  
[公式情報](https://azure.microsoft.com/updates?id=572219)

## その他

### Azure HorizonDBでPostgreSQL 18をパブリックプレビュー

フルマネージドのPostgreSQL互換クラウドデータベースであるAzure HorizonDBで、PostgreSQL 18のサポートがパブリックプレビューになりました。スケーラブルで高性能なワークロード向けのデータベースとして、プレビュー環境で新バージョンを評価できます。  
[公式情報](https://azure.microsoft.com/updates?id=573048)

### Azure Communication Servicesの一部単独サービスが2028年9月30日に終了

Azure Communication Services（ACS）の複数の単独サービスが、2028年9月30日に廃止される予定です。対象としてEmail、SMS、WhatsAppを利用したAdvanced Messaging、Chat、Teams向けChat、Meeting Interop、Rooms、Number Managementが挙げられています。  
[公式情報](https://azure.microsoft.com/updates?id=557117)

### アーキテクチャ図だけではレジリエンスを維持できない

Azureのブログでは、レジリエンスを一度構築して終わるプロジェクトとして扱うのではなく、継続的に維持する性質として捉える考え方が紹介されました。設計図上の構成だけでなく、運用を通じて回復力を保つことの重要性が示されています。  
[元記事（英語）](https://azure.microsoft.com/en-us/blog/your-architecture-diagram-is-not-your-resilience/)