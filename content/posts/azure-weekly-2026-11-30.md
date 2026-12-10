---
title: "Azureウィークリーニュース（2026年11月30日〜2026年12月06日）"
date: 2026-12-07
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "2026年11月30日〜2026年12月06日のAzure最新情報をまとめてお届けします。"
---
## 今週のハイライト

- Azure Storage の IPv6 接続がパブリック プレビューとなり、ストレージ アカウントへの専用 IPv6 エンドポイントを利用できるようになりました。
- Azure SQL Database Hyperscale で、地理レプリカを最大4つまで構成できるようになりました。
- Azure Monitor pipeline で、OpenTelemetry データの大規模なマネージド収集がパブリック プレビューとして利用可能になりました。
- Azure Application Gateway で、HTTP応答ヘッダーや既定のエラーページに含まれるゲートウェイ情報を非表示にできるようになりました。

## AI・機械学習

今週、該当する更新はありません。

## コンピューティング

今週、該当する更新はありません。

## セキュリティ

### Azure Application Gatewayでサーバー情報の公開を制御する機能が一般提供

Azure Application Gateway の HTTP応答ヘッダーと既定のエラーページから、ゲートウェイを識別できる情報を非表示にできるようになりました。クライアントに公開するインフラ情報を抑え、セキュリティ要件や組織のポリシーに合わせた設定が可能です。  
[Azure Application Gatewayでサーバー情報の公開を制御する機能が一般提供](https://azure.microsoft.com/updates?id=582734)

### Azure Database for PostgreSQLでPITRバックアップの不変性がパブリック プレビュー

Azure Database for PostgreSQL のポイントインタイム リストア（PITR）バックアップを、設定した保持期間中に削除・変更できないようにする機能がパブリック プレビューになりました。復旧に必要なバックアップを保持し、データ保護を強化できます。  
[Azure Database for PostgreSQLでPITRバックアップの不変性がパブリック プレビュー](https://azure.microsoft.com/updates?id=582185)

## 開発ツール

### Azure Monitor pipelineによるOpenTelemetryデータの大規模なマネージド収集がパブリック プレビュー

Azure Monitor pipeline で、OpenTelemetry（OTel）データを大規模にマネージド収集する機能がパブリック プレビューになりました。収集基盤を自前で運用する負担を抑えながら、共通の計装標準を使ったテレメトリ収集を進められます。  
[Azure Monitor pipelineによるOpenTelemetryデータの大規模なマネージド収集](https://azure.microsoft.com/updates?id=582683)

## その他

### Azure Virtual Networkルーティング アプライアンスで共有容量がパブリック プレビュー

同一リージョン内の複数の Azure Virtual Network ルーティング アプライアンスで、プロビジョニング済みのネットワーク帯域幅を共有できる機能がパブリック プレビューになりました。アプライアンスごとに帯域幅を個別確保する方式に比べ、容量を柔軟に活用できます。  
[Azure Virtual Networkルーティング アプライアンスの共有容量](https://azure.microsoft.com/updates?id=582395)

### Microsoft Ignite 2026で、さまざまな環境に対応するAzureを紹介

Microsoft Ignite 2026のブログ記事では、主権性が求められるデータセンターから工場の現場まで、環境に応じて利用できる Azure の取り組みが紹介されています。接続が限られる環境でも重要な業務を継続できるクラウドおよびAI機能の必要性を取り上げています。  
[Microsoft Ignite 2026：データセンターから工場現場まで、環境に合わせて利用できるAzure](https://azure.microsoft.com/en-us/blog/from-sovereign-datacenters-to-the-factory-floor-azure-on-your-terms-at-microsoft-ignite-2026/)

### Azure Database for MySQL Flexible Serverがインド中南部リージョンで一般提供

Azure Database for MySQL Flexible Server が、新しいインド中南部リージョンで一般提供されました。インド国内のユーザーに近い場所でワークロードを運用でき、データ配置やデータ レジデンシーの選択肢が広がります。  
[Azure Database for MySQL Flexible Serverのインド中南部リージョンでの一般提供](https://azure.microsoft.com/updates?id=582081)

### Azure File Syncの対応リージョンを拡大

Azure File Sync が、オーストラリア中部、オーストラリア中部2、オーストリア東部、チリ中部、デンマーク東部、メキシコ中部で利用可能になりました。オンプレミスの Windows Server から Azure Files へのデータ階層化や、ハイブリッド環境でのファイル共有に活用できます。  
[Azure File Syncの対応リージョン拡大](https://azure.microsoft.com/updates?id=582307)

### Azure StorageのIPv6対応がパブリック プレビュー

Azure Storage で、すべてのパブリック Azure リージョンを対象に IPv6 対応がパブリック プレビューになりました。ストレージ アカウントに専用の IPv6 エンドポイントを設定することで、IPv6対応のアプリケーションやデバイスから、変換ゲートウェイやプロキシを介さずに接続できます。  
[Azure StorageのIPv6対応](https://azure.microsoft.com/updates?id=582247)

### Azure SQL Database Hyperscaleで地理レプリカを最大4つまでサポート

Azure SQL Database Hyperscale で、地理レプリカを最大4つまで構成できるようになりました。ディザスター リカバリー、リージョン間の読み取りスケールアウト、移行などのシナリオで柔軟性が高まります。  
[Hyperscaleで最大4つの地理レプリカをサポート](https://azure.microsoft.com/updates?id=582195)

### Azure Database for MySQLで8.0から8.4へのメジャー バージョン アップグレード検証が一般提供

MySQL 8.0から8.4へのメジャー バージョン アップグレードを開始する前に、互換性の問題を検出する検証機能が追加されました。削除・変更されたサーバー パラメーターや、`mysql_native_password` 認証方式などを事前に確認し、アップグレード中の問題を減らせます。  
[Azure Database for MySQLの8.0から8.4へのメジャー バージョン アップグレード検証](https://azure.microsoft.com/updates?id=582067)

---

## 追加更新（2026-12-10）

## 今週のハイライト

- Azure Database for PostgreSQLで、AI関連拡張機能のPostgreSQL 19対応がパブリックプレビューに。
- Azure App ServiceとAzure Functionsで、耐量子計算機暗号に対応したTLS鍵交換が一般提供開始。
- Azure HorizonDBのリソースをTerraformで管理できるように。
- Azureの台湾北部リージョンが開設され、現地でのデータ保管や低遅延の利用を支援。
- Microsoft Ignite 2026で、AIやクラウドネイティブ、ミッションクリティカルな用途に向けたAzure Storageの新機能を発表。

## AI・機械学習

### Azure Database for PostgreSQLでAI拡張機能スタックのPostgreSQL 19対応がパブリックプレビュー

Azure Database for PostgreSQL Flexible Serverで、PostgreSQL 19向けに`azure_ai`、`pg_diskann`、Apache AGE、`pgvector`のプレビューが始まりました。これらの拡張機能を活用することで、AIモデルとの連携やベクトル検索などに取り組めます。  
[Azure Database for PostgreSQLのAI拡張機能スタックにおけるPostgreSQL 19対応](https://azure.microsoft.com/updates?id=582477)

### Azure Databricksのワークスペースからサポートケースを送信可能に

前提条件を満たすユーザーは、Azure Databricksのワークスペースにあるサポートフォームから、Databricksのサポートケースを直接作成できるようになりました。パブリックプレビューで、現時点ではAzureのグローバルパブリックリージョンが対象です。  
[Azure Databricksのワークスペースからサポートケースを直接送信](https://azure.microsoft.com/updates?id=582502)

## コンピューティング

今週は、コンピューティング分野に分類できる独立した更新はありません。Azure App ServiceとAzure Functionsの耐量子TLS対応については、セキュリティの項目で紹介します。

## セキュリティ

### Azure App ServiceとAzure Functionsで耐量子TLS鍵交換が一般提供開始

Azure App ServiceとAzure Functionsで、耐量子計算機暗号に対応したTLS保護がパブリックAzureで順次提供されています。対応するTLS 1.3クライアントは、従来のX25519と耐量子アルゴリズムML-KEM-768を組み合わせた鍵交換方式を自動的に利用します。  
[Azure App ServiceとAzure Functionsの耐量子TLS鍵交換](https://azure.microsoft.com/updates?id=582748)

## 開発ツール

### Azure HorizonDBのTerraform対応が一般提供開始

Azure ProviderでAzure HorizonDBのネイティブサポートが利用可能になり、Terraformによるリソースのプロビジョニングと管理に対応しました。宣言的なInfrastructure as Codeのワークフローに組み込めます。  
[Azure HorizonDBのTerraform対応](https://azure.microsoft.com/updates?id=578291)

## その他

### 台湾に新しいAzureクラウドリージョンが開設

台湾北部リージョンが一般提供開始となり、台湾の顧客向けに現地のクラウド基盤が提供されます。データの現地保管や低遅延の実現を支援し、デジタルトランスフォーメーションとAI活用を後押しします。  
[台湾の新しいAzureクラウドリージョン](https://azure.microsoft.com/updates?id=582662)

### AIやクラウドネイティブ向けにAzure Storageを強化

Microsoft Ignite 2026で、Azure Blob StorageのTurbo tierやGPU向けのBlob over RDMA、エージェント向けの永続メモリなど、ストレージ関連の機能が発表されました。Azure Elastic SANの次世代版や、クラウドネイティブおよびミッションクリティカルなワークロードに向けたAzure Filesのスケール強化も紹介されています。  
[AI、クラウドネイティブ、ミッションクリティカルなアプリケーションに向けたAzure Storageの進化](https://azure.microsoft.com/en-us/blog/azure-storage-innovations-built-to-evolve-for-ai-cloud-native-and-mission-critical-applications/)
