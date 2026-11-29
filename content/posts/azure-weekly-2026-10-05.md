---
title: "Azureウィークリーニュース（2026年10月05日〜2026年10月11日）"
date: 2026-10-12
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "2026年10月05日〜2026年10月11日のAzure最新情報をまとめてお届けします。"
---
## 今週のハイライト

- AKSの管理対象NAT GatewayでStandardV2が一般提供され、ゾーン冗長性、帯域幅、IPv6対応が強化されました。
- Azure Application GatewayとAzure Front DoorのWAFで、誤検知を抑える例外設定が一般提供されました。
- Microsoft Agent 365とAzure API Managementの連携がパブリックプレビューとなり、MCPサーバーやツールの可視化・アクセス制御を支援します。
- Azure Deployment EnvironmentsやMicrosoft Dev Boxなど、複数サービスの終了が発表されました。対象サービスを利用中の場合は移行計画の確認が必要です。
- Anyscale on Azureが一般提供され、AKS上でRayを使った分散Pythonワークロードを実行できるようになりました。

## AI・機械学習

### Anyscale on Azureが一般提供

Anyscale on Azureを使うと、AKSクラスター上でRayによる分散Pythonワークロードを実行できます。既存のAzureサービスと連携するマネージドプラットフォームです。  
[元記事](https://azure.microsoft.com/updates?id=573744)

### インフラストラクチャのライフサイクルにおけるAI活用

設計、調達から運用まで、インフラストラクチャのライフサイクル全体でAIを活用する取り組みが紹介されています。個々の作業を効率化するだけでなく、運用から学習する仕組みを構築するという視点が示されています。  
[元記事](https://azure.microsoft.com/en-us/blog/ai-transformation-across-the-infrastructure-lifecycle-from-supply-chain-to-fleet-operations/)

### Microsoftが2026年Gartner® Magic Quadrant™の産業向けAIoTプラットフォーム部門でリーダーに選出

Microsoftが、Global Industrial AIoT Platforms部門の2026年Gartner® Magic Quadrant™でリーダーに選出されたことが発表されました。産業分野でのAIoTプラットフォームに関する評価です。  
[元記事](https://azure.microsoft.com/en-us/blog/microsoft-named-a-leader-in-the-2026-gartner-magic-quadrant-for-global-industrial-aiot-platforms/)

## コンピューティング

### AKS向けマネージドStandardV2 NAT Gatewayが一般提供

AKS管理の仮想ネットワークを使用するクラスターで、StandardV2 NAT GatewayをAKSがプロビジョニング・管理できるようになりました。対応リージョンで`managedNATGateway`の送信タイプを使う新規クラスターでは、StandardV2が既定のSKUとなり、ゾーン冗長性、帯域幅・スループットの向上、IPv6に対応します。  
[元記事](https://azure.microsoft.com/updates?id=574430)

### East US 3でAzure Database for PostgreSQLフレキシブル サーバーが一般提供

Azure Database for PostgreSQLフレキシブル サーバーを、East US 3リージョンにデプロイできるようになりました。リージョン要件に合わせて、データベースの配置先を選択できます。  
[元記事](https://azure.microsoft.com/updates?id=573691)

### AKS on bare metalのUbuntu対応がパブリックプレビュー

AKS on bare metalでUbuntuを利用する機能がパブリックプレビューになりました。オンプレミスのハードウェアを直接活用できるため、AIワークロードでローカルデータやGPU、ドライバー、ランタイムを柔軟に扱いたい場合に役立ちます。  
[元記事](https://azure.microsoft.com/updates?id=573782)

### Azure Deployment Environmentsの終了を発表

Azure Deployment Environmentsは2027年2月22日に終了します。終了に先立ち、2026年9月14日からサービスの終了プロセスが始まると案内されています。利用中の環境、テンプレート、ワークフローを確認し、移行を計画してください。  
[元記事](https://azure.microsoft.com/updates?id=567934)

### Microsoft Dev Boxの終了を発表

Microsoft Dev Boxは2028年9月18日に終了する予定です。Dev Boxはメンテナンスモードにあり、開発者向けクラウド環境への投資はWindows 365に重点が移っています。既存環境のサポート期間や移行先を確認してください。  
[元記事](https://azure.microsoft.com/updates?id=567933)

### Azure App Service on Azure Stack Hubの終了を発表

Azure App Service on Azure Stack Hubは2029年9月30日に終了します。2026年9月30日以降、新規インストールはサポートされず、新機能や製品リリースも提供されません。既存のサポート対象デプロイは終了日まで利用・アップグレードできますが、移行計画を始める必要があります。  
[元記事](https://azure.microsoft.com/updates?id=568178)

## セキュリティ

### Application GatewayとAzure Front DoorのWAF例外機能が一般提供

Azure Application GatewayとAzure Front DoorのWAFで、例外設定が一般提供されました。安全なリクエストが誤ってブロックされる場合に、既存の除外設定を補完して検査対象を調整できます。  
[元記事](https://azure.microsoft.com/updates?id=574343)

### Application Gateway WAFのIPv6対応がパブリックプレビュー

Application Gateway WAFで、IPv6トラフィックの検査と適用がパブリックプレビューになりました。IPv4とIPv6を併用するデュアルスタック環境で、WAFによる保護を適用できます。  
[元記事](https://azure.microsoft.com/updates?id=573861)

### Azure Arc対応Kubernetes向けKey Vault Secrets Provider Extensionの終了

Azure Arc対応Kubernetes向けAzure Key Vault Secrets Provider Extensionは、2027年10月9日に終了します。現在利用している場合は、同等のシークレット取得・同期機能を提供するAzure Key Vault Secret Store Extensionへの移行を計画してください。  
[元記事](https://azure.microsoft.com/updates?id=570313)

### Always Encrypted with Intel SGX Enclavesの終了

Azure SQL DatabaseのAlways Encrypted with Intel SGX Enclavesは、SGX対応DCシリーズの提供終了に伴い、2027年10月31日に終了します。移行先として、ハードウェアに依存しないVBSエンクレーブ、またはConfidential VM上のSQL Serverが案内されています。  
[元記事](https://azure.microsoft.com/updates?id=569236)

### AKSポッドのプラットフォームメトリックからポッド名ディメンションを廃止

AKSの「ポッドのフェーズ別数」と「Ready状態のポッド数」のメトリックでは、2027年9月30日からポッド名ディメンションが廃止され、集計ポッドカウンターに移行します。メトリック名と集計数は引き続き利用できますが、ポッド単位のディメンションに依存する監視設定を見直してください。  
[元記事](https://azure.microsoft.com/updates?id=570232)

## 開発ツール

### Microsoft Agent 365とAzure API Managementの連携がパブリックプレビュー

Microsoft Agent 365とAzure API Managementの連携により、API ManagementのゲートウェイやMCPサーバーをAgent 365で検出し、ツールの一覧を一元管理できます。中央でのガバナンスと実行時のアクセス制御を結び付ける機能です。  
[元記事](https://azure.microsoft.com/updates?id=574204)

### SQL Server on LinuxでBulk adminロールが一般提供

SQL Server 2025 CU9およびSQL Server 2022 CU27から、Linux上のSQL Serverで`bulkadmin`固定サーバーロールと`ADMINISTER BULK OPERATIONS`権限が利用できます。`BULK INSERT`や`OPENROWSET(BULK...)`を、`sysadmin`ロールを付与せずに実行でき、最小権限の運用に役立ちます。  
[元記事](https://azure.microsoft.com/updates?id=573443)

### App ServiceでのJava 8、11、17のサポート終了を発表

Azure App ServiceでホストするアプリにおけるJava 8、11、17のサポートは、2027年9月1日に終了します。アプリ自体は動作を続けますが、以降はセキュリティ更新とカスタマーサポートが提供されないため、Java 25へのアップグレードを検討してください。  
[元記事](https://azure.microsoft.com/updates?id=568585)

## その他

### 香港でMicrosoft Marketplaceの複数当事者向けプライベート オファーを提供

Microsoft Marketplaceの複数当事者向けプライベート オファーが香港に拡大しました。パートナーを通じてサードパーティのクラウド・AIソリューションを調達でき、ソフトウェア企業はパートナーの顧客基盤を活用して市場を広げられます。  
[元記事](https://azure.microsoft.com/updates?id=571831)

### OneLake Catalog検索でテーブルを個別に検索可能に

2026年10月15日から、Microsoft Fabricの検索結果に、セマンティックモデル、レイクハウス、ミラーリングされたデータベース内のテーブルが個別に表示されます。テーブル名や説明、列名の完全一致で検索でき、Fabricのグローバル検索やOneLake Catalog、Search APIなどが対象です。  
[元記事](https://azure.microsoft.com/updates?id=573875)

### Azure BleuでSQL Server on Azure Virtual Machinesが一般提供

SQL Server on Azure Virtual MachinesをAzure Bleuで利用できるようになりました。フランスのソブリンクラウド環境でSQL Serverをデプロイ・管理し、データ所在地や主権に関する要件に対応できます。  
[元記事](https://azure.microsoft.com/updates?id=571499)

## その他の更新

- [パブリック プレビュー: PostgreSQL flexible server および elastic cluster (v2) 向け Azure Backup](https://azure.microsoft.com/updates?id=573425) （公開日: 2026-10-05）
- [パブリック プレビュー: Azure HorizonDB がさらに多くのリージョンに拡大](https://azure.microsoft.com/updates?id=572940) （公開日: 2026-10-05）