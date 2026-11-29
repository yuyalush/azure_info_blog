---
title: "Azureウィークリーニュース（2026年10月26日〜2026年11月01日）"
date: 2026-11-02
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "2026年10月26日〜2026年11月01日のAzure最新情報をまとめてお届けします。"
---
## 今週のハイライト

- Azure Front Door Premiumで、HTTPレイヤーのDDoS対策と、プロファイル・ルート単位のWAFポリシーが一般提供されました。
- Azure Backupのクロステナント復元がパブリックプレビューになり、別のAzureテナントへのVM復元が可能になります。
- Azure MCP Server 3.0が一般提供され、Terraformやバックアップなどを扱うツールが拡充されました。
- Azure SQL Databaseで、データベース単位のマネージドIDを使う機能がパブリックプレビューになりました。
- Azure Storageアカウントのリージョン別クォータが、既定の250から最大1,000に引き上げられました。

## AI・機械学習

### Foundry Agent ServiceにMicrosoft Copilotハーネスが登場

Foundry Agent Serviceで、Microsoft Copilotハーネスのパブリックプレビューが始まりました。エージェントの構築や利用に関する詳細は、[公式ブログ](https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry/)を確認してください。

### FoundryのClaudeモデルでコスト管理とタグ付けに対応

Microsoft FoundryのClaudeモデルがAzure Cost Managementに統合され、一般提供されました。Foundryの他の利用料金と合わせてコストを把握でき、タグを使った費用の配賦や分析にも役立ちます。[詳細はこちら](https://azure.microsoft.com/updates?id=577260)。

## コンピューティング

### Azure Confidential VMの移行向け大容量OSディスク暗号化が一般提供

Azure Confidential VMへの移行シナリオで、大容量OSディスク暗号化（LOSDE）が一般提供されました。移行中にOSディスクを機密ディスク暗号化で保護できるため、ディスクサイズの制約を受けにくくなります。[詳細はこちら](https://azure.microsoft.com/updates?id=578850)。

### Container Appsのログ出力先をAzure Monitorへ移行

Azure Container Appsでは、Log Analyticsをログ出力先にする方式がレガシー扱いとなりました。既存環境は引き続き動作しますが、HTTP Data Collector APIに関する背景も踏まえ、Azure Monitorへの移行計画が推奨されています。[詳細はこちら](https://azure.microsoft.com/updates?id=577689)。

## セキュリティ

### Azure Front Door Premium WAFのHTTP DDoSルールセットが一般提供

Azure Front Door PremiumのWAF向けHTTP DDoSルールセットが一般提供されました。学習・検知に基づく適応型のレイヤー7保護を利用でき、固定的なIP制限やレート制限だけでは対応しにくい攻撃への備えを強化できます。[詳細はこちら](https://azure.microsoft.com/updates?id=578681)。

### Azure Backupのクロステナント復元がパブリックプレビュー

Azure VMのバックアップを、別のAzureテナントに復元するクロステナント復元（CTR）がパブリックプレビューになりました。既存のバックアップコピーを利用して独立した復旧経路を確保できるため、バックアップデータを別途複製・管理せずにサイバーレジリエンスを高められます。[詳細はこちら](https://azure.microsoft.com/updates?id=577117)。

### Azure Cloud HSMでハードウェア監査ログを提供

Azure Cloud HSMのハードウェア監査ログにより、ハードウェアを起点とする検証可能な証跡を活用できるようになりました。セキュリティ監視、コンプライアンス報告、フォレンジック調査に役立ちます。[公式ブログ](https://azure.microsoft.com/en-us/blog/azure-cloud-hsm-hardware-audit-logging-verifiable-audit-trails-for-security-and-compliance/)で詳細を確認できます。

### Azure Front Door Premiumでプロファイル・ルート単位のWAFポリシーが一般提供

Azure Front Door PremiumのWAFポリシーを、ドメイン単位だけでなくプロファイルやルート単位でも適用できるようになりました。プロファイル全体に共通の保護を設定しつつ、個別ルートには異なる制御を適用できます。[詳細はこちら](https://azure.microsoft.com/updates?id=578153)。

### Network WatcherのVNetフローログでフィルター設定が一般提供

Azure Network WatcherのVNetフローログで、IPアドレス、ポート、プロトコル、暗号化状態、フロー状態、通信方向などを条件に記録対象を絞り込めるようになりました。監視やトラブルシューティングに必要な通信を選択して記録できます。[詳細はこちら](https://azure.microsoft.com/updates?id=577782)。

## 開発ツール

### Azure MCP Server 3.0が一般提供

Azure MCP Server 3.0が一般提供され、Model Context Protocol（MCP）を通じてAIエージェントや開発ツールからAzureを利用する機能が拡張されました。TerraformのドキュメントやAzure Verified Modules、リソースのエクスポート、ポリシー検証に加え、Azure BackupやAzure Site Recovery関連のツールも含まれます。[詳細はこちら](https://azure.microsoft.com/updates?id=578662)。

### Azure SQL Databaseでデータベース単位のマネージドIDをプレビュー

Azure SQL Databaseで、データベース単位のマネージドIDを使った外部データへのアクセスがパブリックプレビューになりました。ユーザー割り当てマネージドIDをデータベースごとに設定し、SASトークンを保存せずにAzure Blob StorageやAzure Data Lake Storage Gen2のデータを外部テーブルや`OPENROWSET`から参照できます。[詳細はこちら](https://azure.microsoft.com/updates?id=577491)。

## その他

### Marketplaceのプライベートオファー購入手順を簡素化

Microsoft Marketplaceの対象プライベートオファーで、購入手順が簡素化され、従来必要だったオファーの承諾と購入を別々に行う手間が軽減されました。柔軟な請求や個別の契約期間など、組織に合わせた条件での購入を支援します。[詳細はこちら](https://azure.microsoft.com/updates?id=576547)。

### Azure Blob Storageアカウントのリージョン別上限を引き上げ

サブスクリプションあたりのリージョン別ストレージアカウント上限が一般提供され、標準エンドポイントのアカウントを最大1,000個まで作成できるようになりました。従来の既定値250から増やす場合は、Azure portal、Azure CLI、またはAzure PowerShellからクォータの引き上げを申請できます。[詳細はこちら](https://azure.microsoft.com/updates?id=578358)。

### アジャイルな貯留層モデリングで不確実性分析を拡張

地下データの増加や複雑化に対応するため、貯留層モデリングを通じて不確実性を意思決定につなげる取り組みが紹介されました。データをより迅速かつ連携して扱う方法について、[公式ブログ](https://azure.microsoft.com/en-us/blog/scale-reservoir-uncertainty-analysis-with-agile-reservoir-modeling/)で解説されています。