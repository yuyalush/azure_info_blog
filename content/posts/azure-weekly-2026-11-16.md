---
title: "Azureウィークリーニュース（2026年11月16日〜2026年11月22日）"
date: 2026-11-23
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "2026年11月16日〜2026年11月22日のAzure最新情報をまとめてお届けします。"
---
## 今週のハイライト

- Microsoft Ignite 2026に合わせ、AzureのAI基盤、エージェント開発、コンピューティングに関する新機能が多数発表されました。
- Azure Compute Galleryで削除済みイメージのソフト削除が一般提供となり、保持期間中の復旧や利用が可能になりました。
- Azure Backupで、同一テナント内の別サブスクリプションにあるRecovery Servicesコンテナーを使ったVMバックアップが一般提供されました。
- Azure Linux 4.0、Ebsv6・Ebdsv6 VM、AKSのIntel TDX対応など、基盤となるコンピューティング機能が拡充されました。
- Azure Functions OpenAI拡張機能は2027年4月20日にサポート終了予定です。利用中の場合は、用途に応じたSDKへの移行計画を確認してください。

## AI・機械学習

### Foundry CanvasとVS Codeでガバナンスポリシーのガイダンスが一般提供

Microsoft Foundryのガバナンスガイダンスが、Foundry CanvasとVisual Studio Code向けFoundry Toolkitで利用可能になりました。エージェントの種類、モデル、ツールボックス、ガードレールに関するポリシーを確認でき、警告や対処方法を通じてポリシーへの適合を支援します。  
[公式情報](https://azure.microsoft.com/updates?id=581463)

### Microsoft Ignite 2026：AI向けに設計されたAzureの新機能

Microsoft Ignite 2026で、AIを大規模に実行するためのAzureの新機能が発表されました。コンピューティング、ストレージ、ネットワークなど各レイヤーの機能強化により、自社で基盤全体を構築・運用する負担を抑えながらAIを展開できます。  
[公式ブログ](https://azure.microsoft.com/en-us/blog/microsoft-ignite-2026-whats-new-in-azure-the-platform-purpose-built-for-ai/)

### MicrosoftとOracleが企業業務にエージェント型AIを導入

MicrosoftとOracleの新たな連携により、AIエージェントがOracleの重要な業務データを活用して推論できるようになります。企業データを使ったエージェント活用を検討する際は、対象となる業務データや既存システムとの連携方法を確認してください。  
[公式ブログ](https://azure.microsoft.com/en-us/blog/microsoft-and-oracle-bring-agentic-ai-into-flow-of-enterprise-work/)

### 新しいMicrosoft IQを発表

Microsoft IQは、組織固有の知識やコンテキストをエージェントで活用するためのエンタープライズ向けコンテキスト管理基盤です。モデルそのものだけでなく、組織が持つ情報をエージェントの応答や業務に反映することを目指しています。  
[公式ブログ](https://azure.microsoft.com/en-us/blog/introducing-the-new-microsoft-iq-putting-your-organizations-intelligence-to-work-in-every-agent/)

### Azure Catalystのエージェント型モダナイゼーションとAI基盤の新機能

Microsoft Ignite 2026では、モデル、シリコン、クラウド基盤を組み合わせたAIインフラの新機能が紹介されました。隔離実行、ネットワーク、コンテキスト管理、推論効率などの改善により、エージェントの速度やセキュリティ、運用コストの向上を目指します。  
[公式ブログ](https://azure.microsoft.com/en-us/blog/introducing-azure-catalyst-agentic-modernization-and-new-ai-infrastructure-innovations/)

### Microsoft Foundryに継続的な改善機能が登場

Microsoft Foundryでは、エージェントを評価・最適化し、継続的に改善するための機能が紹介されました。改善のプロセスにチームが関与できるため、運用状況を確認しながらエージェントの品質向上を進められます。  
[公式ブログ](https://azure.microsoft.com/en-us/blog/continuous-improvement-comes-to-microsoft-foundry/)

## コンピューティング

### Azure Compute Galleryでソフト削除が一般提供

Azure Compute Galleryで、誤って削除したイメージバージョンを復旧できるソフト削除が一般提供されました。保持期間は7〜365日で設定でき、対象イメージは保持期間中もデプロイに利用できます（APIバージョン `2026-03-03`）。  
[公式情報](https://azure.microsoft.com/updates?id=581907)

### Azure BackupでAzure VMのサブスクリプション間バックアップが一般提供

Azure Backupで、同一テナント内の別サブスクリプションにあるRecovery Servicesコンテナーを使ってAzure VMを保護できるようになりました。バックアップ管理を集約しやすくなり、複数サブスクリプションにまたがる運用やガバナンスを簡素化できます。  
[公式情報](https://azure.microsoft.com/updates?id=581048)

### IBM Spectrum LSFとAzure Compute Fleetの連携が一般提供

IBM Spectrum LSF Resource Connector for Azure Compute Fleetにより、ワークロードの需要に応じてコンピューティング容量を確保・解放できます。オンプレミスのLSF環境をAzureに拡張したり、クラウド上でLSF管理のHPCクラスターを運用したりする際に、既存のジョブ投入手順を維持できます。  
[公式情報](https://azure.microsoft.com/updates?id=581259)

### Azure Linux 4.0が一般提供

Azure向けに設計されたMicrosoftのLinuxディストリビューション、Azure Linux 4.0がAzure VMとVM Scale Setsで一般提供されました。Linuxカーネル6.18 LTS、dnf5、glibc 2.42、OpenSSL 3.5、Python 3.14などを採用し、Azure上のコンピューティングやストレージに最適化されています。  
[公式情報](https://azure.microsoft.com/updates?id=581165)

### Azure Ebsv6およびEbdsv6 VMが一般提供

第5世代Intel XeonプロセッサーとAzure Boostを搭載したEbsv6・Ebdsv6 VMが一般提供されました。リモートストレージの性能を重視したシリーズで、リレーショナルデータベース、インメモリ分析、データウェアハウスなどのI/O負荷が高い用途に適しています。  
[公式情報](https://azure.microsoft.com/updates?id=581160)

### AKSのConfidential VMノードプールでIntel TDXに対応

AKSのConfidential VMノードプールで、従来のAMD SEV-SNPに加えてIntel Trust Domain Extensions（TDX）が利用可能になりました。VM SKUに応じて適切なConfidential VMイメージが自動選択されるため、Intel TDXを標準とする環境でも機密性を備えたワークロードをAKSで実行できます。  
[公式情報](https://azure.microsoft.com/updates?id=581130)

### Azure Infrastructure Resiliency Managerが一般提供

Azure Infrastructure Resiliency Managerにより、Azure上のアプリケーションの回復性を一元的に評価・強化できるようになりました。ゾーン冗長構成のテンプレート、Service Groupsによる大規模評価、コスト影響を踏まえた推奨事項、回復性のドリフト検出などを利用できます。  
[公式情報](https://azure.microsoft.com/updates?id=580748)

### Azure Cobalt 200 VMが利用可能に

Azure Cobalt 200 VMは、クラウドネイティブアプリケーション、データベース、開発ツール、エージェント型AIワークロード向けに、性能と効率の向上を提供します。対象ワークロードの要件に照らし、既存VMとの性能やコストを比較して導入を検討できます。  
[公式ブログ](https://azure.microsoft.com/en-us/blog/azure-cobalt-200-vms-now-available-proven-on-real-workloads-and-built-for-the-agentic-era/)

## セキュリティ

### Sovereign Control PanelからData Guardianを確認可能に

Sovereign Control PanelからData Guardianを確認できるようになりました。Data Guardianは、EUデータ境界内の対象本番システムに対するMicrosoftエンジニアのリモートアクセスについて、監督性を高める機能です。なお、Sovereign Control Panelはパブリックプレビューとして提供されています。  
[公式情報](https://azure.microsoft.com/updates?id=581226)

## 開発ツール

### Azure Functions OpenAI拡張機能のサポートが2027年4月20日に終了

Azure Functions OpenAI拡張機能のサポートは、2027年4月20日に終了する予定です。期限までに、用途に応じてOpenAI、Microsoft Foundry、Azure AI Searchの各SDKへ移行してください。  
[公式情報](https://azure.microsoft.com/updates?id=579952)

## その他

### Azure HorizonDBでAzure Policyに対応

Azure HorizonDB向けの組み込みAzure Policyにより、必要な構成がない場合に、クラスターの診断設定をLog Analyticsワークスペースへ自動展開できます。なお、更新情報の説明では本機能はプレビューとして案内されているため、利用時は提供状況を確認してください。  
[公式情報](https://azure.microsoft.com/updates?id=581180)

### Azure HorizonDBのシステム管理メンテナンス期間

Azure HorizonDBで、計画されたサービスアップグレードをシステム側が自動実行するメンテナンス機能が追加されました。利用者がメンテナンススケジュールを構成・管理する負担を減らし、クラスターを最新かつ安全な状態に保ちやすくなります。  
[公式情報](https://azure.microsoft.com/updates?id=581170)

### Azure Database for MySQLでサーバー名の変更が一般提供

Azure Database for MySQLで、既存サーバーを再作成したりデータを移行したりせずに、サーバー名を変更できるようになりました。アプリケーションの停止を抑えながらホスト名を更新できるため、命名規則の整理や環境再編に活用できます。  
[公式情報](https://azure.microsoft.com/updates?id=581140)

### Azure Monitor Health Modelsが一般提供

Azure Monitor Health Modelsが一般提供され、メトリック、ログ、依存関係のシグナルを集約して、ワークロードの状態を単一のヘルス状態として表現できるようになりました。アラートのノイズを抑え、インシデント対応の迅速化やサービス信頼性の向上に役立ちます。  
[公式情報](https://azure.microsoft.com/updates?id=580261)

## その他の更新

- [パブリック プレビュー: VS Code 用 Foundry Toolkit での Microsoft Copilot ハーネスのサポート](https://azure.microsoft.com/updates?id=581468) （公開日: 2026-11-21）
- [パブリック プレビュー: Azure Firewall for Containers](https://azure.microsoft.com/updates?id=581963) （公開日: 2026-11-20）
- [パブリック プレビュー: Microsoft Foundry での複数ターン評価](https://azure.microsoft.com/updates?id=581746) （公開日: 2026-11-20）
- [パブリック プレビュー: Microsoft Foundry でのプログラムトレーニング](https://azure.microsoft.com/updates?id=581713) （公開日: 2026-11-20）
- [発表: Microsoft Marketplace の複数当事者間プライベート オファーの提供地域をマレーシアとサウジアラビアに拡大](https://azure.microsoft.com/updates?id=580700) （公開日: 2026-11-20）
- [パブリック プレビュー: Azure VM のゾーン回復性](https://azure.microsoft.com/updates?id=581254) （公開日: 2026-11-19）
- [パブリック プレビュー: Azure Database for PostgreSQL の Database Agent](https://azure.microsoft.com/updates?id=579579) （公開日: 2026-11-19）
- [パブリック プレビュー: Azure Database for PostgreSQL の PostgreSQL 19](https://azure.microsoft.com/updates?id=574587) （公開日: 2026-11-19）
- [発表: Azure Government の新しい Azure Databricks がベータ版に](https://azure.microsoft.com/updates?id=581645) （公開日: 2026-11-18）
- [パブリック プレビュー: Azure Front Door Premium WAF の AI ボット ルールセット](https://azure.microsoft.com/updates?id=581604) （公開日: 2026-11-18）
- [パブリック プレビュー: Azure Disk Storage のイミュータブル スナップショット](https://azure.microsoft.com/updates?id=581503) （公開日: 2026-11-18）
- [発表: NVMe ディスク向け Azure Boost の可観測性](https://azure.microsoft.com/updates?id=581227) （公開日: 2026-11-18）
- [パブリック プレビュー: Modernize CLI による AI 活用型アプリケーションおよびデータベースのモダン化](https://azure.microsoft.com/updates?id=579943) （公開日: 2026-11-18）
- [パブリック プレビュー: Azure Elastic SAN 次世代版](https://azure.microsoft.com/updates?id=581634) （公開日: 2026-11-17）
- [プライベート プレビュー: 第 6 世代 AMD EPYC™（「Venice」）プロセッサーを搭載した Azure DH/EHasv8 VM](https://azure.microsoft.com/updates?id=581308) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure API Management Application](https://azure.microsoft.com/updates?id=581277) （公開日: 2026-11-17）
- [パブリック プレビュー: VM イメージ向け Azure Artifact Validation](https://azure.microsoft.com/updates?id=581249) （公開日: 2026-11-17）
- [パブリック プレビュー: VM の適応型配置](https://azure.microsoft.com/updates?id=581244) （公開日: 2026-11-17）
- [発表: Production Touch Ledger（PTL）評価レポート](https://azure.microsoft.com/updates?id=581221) （公開日: 2026-11-17）
- [パブリック プレビュー: Sovereign Control Panel](https://azure.microsoft.com/updates?id=581220) （公開日: 2026-11-17）
- [限定プレビュー: Oracle 向け Azure Workload Center と Azure Copilot Run Oracle Agent](https://azure.microsoft.com/updates?id=581214) （公開日: 2026-11-17）
- [限定プレビュー: SAP 向け Azure Workload Center と Azure Copilot Run SAP Agent](https://azure.microsoft.com/updates?id=581209) （公開日: 2026-11-17）
- [プライベート プレビュー: 第 5 世代 AMD EPYC プロセッサー搭載の Azure Confidential VM（DCasv7 および ECasv7 シリーズ）](https://azure.microsoft.com/updates?id=581199) （公開日: 2026-11-17）
- [プライベート プレビュー: Project Nova](https://azure.microsoft.com/updates?id=581193) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure DDoS Protection の平常時テレメトリ](https://azure.microsoft.com/updates?id=581175) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Compute Spot plus](https://azure.microsoft.com/updates?id=581145) （公開日: 2026-11-17）
- [パブリック プレビュー: Windows Server 2028](https://azure.microsoft.com/updates?id=581135) （公開日: 2026-11-17）
- [パブリック プレビュー: AKS での OS ディスク暗号化に対応した Confidential VM](https://azure.microsoft.com/updates?id=581125) （公開日: 2026-11-17）
- [パブリック プレビュー: Pod Sandboxing の kata-vm-isolation-v2 ランタイム クラス](https://azure.microsoft.com/updates?id=581120) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure SRE Agent での AWS および Google Cloud のネイティブ サポート](https://azure.microsoft.com/updates?id=580975) （公開日: 2026-11-17）
- [パブリック プレビュー: リンク グループによる ExpressRoute Direct 接続の拡張](https://azure.microsoft.com/updates?id=580926) （公開日: 2026-11-17）
- [パブリック プレビュー: Pod snapshot クラスター拡張機能](https://azure.microsoft.com/updates?id=580921) （公開日: 2026-11-17）
- [パブリック プレビュー: Agent Sandbox クラスター拡張機能](https://azure.microsoft.com/updates?id=580916) （公開日: 2026-11-17）
- [パブリック プレビュー: NAT Gateway v2 IP に対する Azure DDoS Protection のサポート](https://azure.microsoft.com/updates?id=580862) （公開日: 2026-11-17）
- [一般提供開始: Azure DDoS Protection のカスタム ポリシー](https://azure.microsoft.com/updates?id=580852) （公開日: 2026-11-17）
- [プライベート プレビュー: Azure SRE Agent の Slack 統合](https://azure.microsoft.com/updates?id=580768) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure SRE Agent 向け Microsoft Entra Agent ID と Agent 365](https://azure.microsoft.com/updates?id=580763) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure SRE Agent での Agent-to-Agent（A2A）プロトコルのサポート](https://azure.microsoft.com/updates?id=580758) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure SRE Agent の Microsoft Teams 統合](https://azure.microsoft.com/updates?id=580753) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Bastion の RDP および SSH ビジョン](https://azure.microsoft.com/updates?id=580699) （公開日: 2026-11-17）
- [パブリックプレビュー: Azure Firewall Premium向けAI Securityアドオン](https://azure.microsoft.com/updates?id=580694) （公開日: 2026-11-17）
- [パブリックプレビュー: Azure Adaptive Virtual Patching](https://azure.microsoft.com/updates?id=580689) （公開日: 2026-11-17）
- [パブリックプレビュー: AIエージェント間の通信を保護するAgent Grid](https://azure.microsoft.com/updates?id=580684) （公開日: 2026-11-17）
- [限定プレビュー: Azure向けCompute templates](https://azure.microsoft.com/updates?id=580624) （公開日: 2026-11-17）
- [パブリックプレビュー: Azure Logic Appsの新しい統合、ハイブリッドデプロイ、可観測性機能](https://azure.microsoft.com/updates?id=580589) （公開日: 2026-11-17）
- [パブリックプレビュー: Logic Apps Automationの開発者エクスペリエンスの強化](https://azure.microsoft.com/updates?id=580559) （公開日: 2026-11-17）
- [パブリックプレビュー: Logic Apps AutomationのManaged AI Models](https://azure.microsoft.com/updates?id=580554) （公開日: 2026-11-17）
- [パブリックプレビュー: Logic Apps Automationの仮想ネットワーク統合](https://azure.microsoft.com/updates?id=580549) （公開日: 2026-11-17）
- [パブリックプレビュー: Logic Apps Automationに新たに組み込まれたAzure自動化コネクタ](https://azure.microsoft.com/updates?id=580544) （公開日: 2026-11-17）
- [パブリックプレビュー: Azure Logic Apps Automationの意思決定アクション](https://azure.microsoft.com/updates?id=580539) （公開日: 2026-11-17）
- [パブリックプレビュー: Azure Application Gateway v2向け次世代のエラスティックアーキテクチャ](https://azure.microsoft.com/updates?id=580428) （公開日: 2026-11-17）
- [パブリックプレビュー: Azure Application Gatewayの高度な負荷分散](https://azure.microsoft.com/updates?id=580423) （公開日: 2026-11-17）
- [パブリックプレビュー: Azure Application Gateway向け一元化されたユーザー認証とJWT検証](https://azure.microsoft.com/updates?id=580418) （公開日: 2026-11-17）
- [パブリックプレビュー: Azure BlobとData Lake Storage向けセッションベース認証](https://azure.microsoft.com/updates?id=580306) （公開日: 2026-11-17）
- [パブリックプレビュー: Azure MonitorのトレースとTrace Analytics](https://azure.microsoft.com/updates?id=580184) （公開日: 2026-11-17）
- [一般提供開始: ホステッドコントロールプレーンを備えたAzure Red Hat OpenShift](https://azure.microsoft.com/updates?id=580136) （公開日: 2026-11-17）
- [パブリックプレビュー: コンテキスト対応Copilotを備えたSQL向けDatabase Agent](https://azure.microsoft.com/updates?id=580091) （公開日: 2026-11-17）
- [一般提供開始: Azure AI Gateway](https://azure.microsoft.com/updates?id=580080) （公開日: 2026-11-17）
- [一般提供開始: Microsoft Agent 365とAzure API ManagementおよびAzure AI Gatewayの統合](https://azure.microsoft.com/updates?id=580055) （公開日: 2026-11-17）
- [一般提供開始: Azure API Management Premium v2](https://azure.microsoft.com/updates?id=580046) （公開日: 2026-11-17）
- [一般提供開始: Azure Connector Namespace](https://azure.microsoft.com/updates?id=580041) （公開日: 2026-11-17）
- [一般提供開始: Azure API ManagementのUnified Model API](https://azure.microsoft.com/updates?id=580036) （公開日: 2026-11-17）
- [一般提供開始: Azure HorizonDBとAzure Advisorの統合](https://azure.microsoft.com/updates?id=579938) （公開日: 2026-11-17）
- [一般提供開始: アラートによるAzure HorizonDBの監視](https://azure.microsoft.com/updates?id=579933) （公開日: 2026-11-17）
- [一般提供開始: Azure HorizonDBの監査](https://azure.microsoft.com/updates?id=579928) （公開日: 2026-11-17）
- [一般提供開始: Azure Multicloud Interconnectの新しいクラウドサービスプロバイダー対応](https://azure.microsoft.com/updates?id=579766) （公開日: 2026-11-17）
- [一般提供開始: Work IQのビジネスアプリケーション向けMicrosoft Foundryサポート](https://azure.microsoft.com/updates?id=579680) （公開日: 2026-11-17）
- [パブリックプレビュー: SQL Server Management StudioでのAzure SQL Databaseコンテナーのプロビジョニング](https://azure.microsoft.com/updates?id=579665) （公開日: 2026-11-17）
- [一般提供開始: Azure HorizonDBでのApache AGEグラフクエリとデータ取り込みのパフォーマンス向上](https://azure.microsoft.com/updates?id=579660) （公開日: 2026-11-17）
- [パブリックプレビュー: Azure Application Gatewayのコンフィデンシャルコンピューティング対応](https://azure.microsoft.com/updates?id=579649) （公開日: 2026-11-17）
- [一般提供開始: Database Hubのリアルタイムパフォーマンスダッシュボード](https://azure.microsoft.com/updates?id=579644) （公開日: 2026-11-17）
- [パブリックプレビュー: Azure Database Migration Service (DMS)を使用したAzure Database for PostgreSQLからAzure HorizonDBへの移行](https://azure.microsoft.com/updates?id=579612) （公開日: 2026-11-17）
- [パブリックプレビュー: Azure Database Migration Serviceを使用したOracleデータベースからAzure Database for PostgreSQLへの移行](https://azure.microsoft.com/updates?id=579607) （公開日: 2026-11-17）
- [パブリックプレビュー: Azure HorizonDBのAIパイプラインでナレッジグラフを構築](https://azure.microsoft.com/updates?id=579602) （公開日: 2026-11-17）
- [一般提供開始: Azure Database for PostgreSQL向けIntelおよびAMD v5ディスクレス階層](https://azure.microsoft.com/updates?id=579595) （公開日: 2026-11-17）
- [一般提供開始: Azure Database for PostgreSQL向け一時ディスク搭載IntelおよびAMD v6](https://azure.microsoft.com/updates?id=579590) （公開日: 2026-11-17）
- [一般提供開始: Azure Database for PostgreSQL向けCobalt 200コンピューティング](https://azure.microsoft.com/updates?id=579585) （公開日: 2026-11-17）
- [一般提供開始: Azure HorizonDBの汎用Log Analytics統合](https://azure.microsoft.com/updates?id=579574) （公開日: 2026-11-17）
- [パブリックプレビュー: PostgreSQLサーバーからAzure HorizonDBへの移行](https://azure.microsoft.com/updates?id=579564) （公開日: 2026-11-17）
- [パブリックプレビュー: Azure HorizonDBでのカスタマー管理キーによる保存データの暗号化](https://azure.microsoft.com/updates?id=579540) （公開日: 2026-11-17）
- [一般提供開始: Azure SQL Database の透過的なデータ暗号化 (TDE) AES キー](https://azure.microsoft.com/updates?id=579531) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure サブスクリプションやクレジットカードなしで、Azure SQL Database コンテナーをローカルで使用して開発](https://azure.microsoft.com/updates?id=579525) （公開日: 2026-11-17）
- [一般提供開始: Azure Functions のマネージド コネクタ](https://azure.microsoft.com/updates?id=579440) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Connector Namespace のホスト型 MCP で、独自のイメージと Cosmos DB MCP サーバーを使用](https://azure.microsoft.com/updates?id=579435) （公開日: 2026-11-17）
- [一般提供開始: Azure HorizonDB](https://azure.microsoft.com/updates?id=579388) （公開日: 2026-11-17）
- [一般提供開始: Azure Key Vault Premium の対称キー](https://azure.microsoft.com/updates?id=579374) （公開日: 2026-11-17）
- [パブリック プレビュー: HDD 上の Azure Files NFS 共有](https://azure.microsoft.com/updates?id=579369) （公開日: 2026-11-17）
- [パブリック プレビュー: 2026 年 11 月中旬の Azure SQL の更新](https://azure.microsoft.com/updates?id=579359) （公開日: 2026-11-17）
- [一般提供開始: Azure DocumentDB の柔軟性—任意のノードからクエリを実行](https://azure.microsoft.com/updates?id=579354) （公開日: 2026-11-17）
- [一般提供開始: Azure DocumentDB クラスターのほぼ瞬時のプロビジョニング](https://azure.microsoft.com/updates?id=579349) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Application Gateway の高度なルーティング規則](https://azure.microsoft.com/updates?id=579324) （公開日: 2026-11-17）
- [パブリック プレビュー: AI 支援による Oracle から PostgreSQL へのアプリケーション コード移行](https://azure.microsoft.com/updates?id=579231) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Database Migration Service を使用した Oracle データベースの Azure HorizonDB への移行](https://azure.microsoft.com/updates?id=579226) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure SQL DB Hyperscale のデータベース間クエリ](https://azure.microsoft.com/updates?id=579221) （公開日: 2026-11-17）
- [一般提供開始: Microsoft Fabric の Database Hub](https://azure.microsoft.com/updates?id=579216) （公開日: 2026-11-17）
- [パブリック プレビュー: ネットワーク セキュリティ境界の境界リンク（境界間）](https://azure.microsoft.com/updates?id=579206) （公開日: 2026-11-17）
- [パブリック プレビュー: ネットワーク セキュリティ境界の受信規則用サービス タグ](https://azure.microsoft.com/updates?id=579201) （公開日: 2026-11-17）
- [一般提供開始: Azure Cosmos DB 用 Azure Backup](https://azure.microsoft.com/updates?id=579147) （公開日: 2026-11-17）
- [一般提供開始: Azure Government および中国リージョンでの Smart Tier（Azure Blob および Data Lake Storage）](https://azure.microsoft.com/updates?id=579040) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Blob Storage の Turbo Tier](https://azure.microsoft.com/updates?id=579031) （公開日: 2026-11-17）
- [パブリック プレビュー: Visual Studio Code 用 MSSQL 拡張機能—ローカルからクラウドへのデプロイ ウィザード](https://azure.microsoft.com/updates?id=579014) （公開日: 2026-11-17）
- [パブリック プレビュー: Visual Studio Code 用 MSSQL 拡張機能—Azure SQL Database コンテナーのプロビジョニング](https://azure.microsoft.com/updates?id=579009) （公開日: 2026-11-17）
- [パブリック プレビュー: Visual Studio Code 用 MSSQL 拡張機能のパフォーマンス ダッシュボード](https://azure.microsoft.com/updates?id=579004) （公開日: 2026-11-17）
- [一般提供開始: Microsoft SQL 製品全体であいまい文字列照合が利用可能に](https://azure.microsoft.com/updates?id=578998) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Functions durable task scheduler のタスク キュー](https://azure.microsoft.com/updates?id=578989) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Functions Network Troubleshooter v2](https://azure.microsoft.com/updates?id=578980) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Functions Flex Consumption でコンテナーを介した OS レベルの依存関係をサポート](https://azure.microsoft.com/updates?id=578975) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Functions のホスト型スキルおよびエージェント バインディング](https://azure.microsoft.com/updates?id=578845) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure App Service の geo 冗長性](https://azure.microsoft.com/updates?id=578839) （公開日: 2026-11-17）
- [一般提供開始: Microsoft Agent Framework 用 Durable Task 拡張機能](https://azure.microsoft.com/updates?id=578829) （公開日: 2026-11-17）
- [一般提供開始: Azure Functions durable task scheduler のプライベート エンドポイント](https://azure.microsoft.com/updates?id=578824) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure App Service Builder](https://azure.microsoft.com/updates?id=578817) （公開日: 2026-11-17）
- [一般提供開始: Azure Functions Flex Consumption での Golang サポート](https://azure.microsoft.com/updates?id=578812) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Functions で Node.js 26 をサポート](https://azure.microsoft.com/updates?id=578807) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Functions で Python 3.15 をサポート](https://azure.microsoft.com/updates?id=578802) （公開日: 2026-11-17）
- [パブリック プレビュー: Network Watcher の規則に関する推奨事項](https://azure.microsoft.com/updates?id=578797) （公開日: 2026-11-17）
- [パブリック プレビュー: Network Watcher の Private Link サポート](https://azure.microsoft.com/updates?id=578792) （公開日: 2026-11-17）
- [パブリック プレビュー: networkInterfaceIP フィールドで拡充された Network Watcher VNet フロー ログ](https://azure.microsoft.com/updates?id=578787) （公開日: 2026-11-17）
- [一般提供開始: Azure Functions durable task scheduler のカスタマー マネージド キー](https://azure.microsoft.com/updates?id=578768) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Functions durable task scheduler のネイティブ災害復旧](https://azure.microsoft.com/updates?id=578762) （公開日: 2026-11-17）
- [パブリック プレビュー: Go 用 Durable Task SDK](https://azure.microsoft.com/updates?id=578748) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Network Watcher – 接続モニター テストでのリソースの正常性とトポロジ](https://azure.microsoft.com/updates?id=578623) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Network Watcher – 接続アナライザー](https://azure.microsoft.com/updates?id=578617) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Network Watcher – 接続モニターの自動作成](https://azure.microsoft.com/updates?id=578611) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Network Watcher – 接続トラブルシューティング結果の AI による要約](https://azure.microsoft.com/updates?id=578602) （公開日: 2026-11-17）
- [パブリック プレビュー: Ubuntu 26.04 LTS での SQL Server 2025 のサポート](https://azure.microsoft.com/updates?id=578579) （公開日: 2026-11-17）
- [一般提供: 2026 年 11 月中旬の Azure SQL の更新](https://azure.microsoft.com/updates?id=578471) （公開日: 2026-11-17）
- [一般提供: 2026 年 11 月中旬の Azure SQL Managed Instance の更新](https://azure.microsoft.com/updates?id=578465) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Cosmos DB 拡張機能 for VS Code の AI 支援データ モデラーとその他の更新](https://azure.microsoft.com/updates?id=578444) （公開日: 2026-11-17）
- [一般提供: Azure Cosmos DB Shell](https://azure.microsoft.com/updates?id=578439) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Cosmos DB のマネージド MCP サーバー](https://azure.microsoft.com/updates?id=578434) （公開日: 2026-11-17）
- [一般提供: Azure HorizonDB が 15 のリージョンで利用可能に](https://azure.microsoft.com/updates?id=578314) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure DocumentDB のデータベースとコレクションに対するきめ細かなロールベースのアクセス制御](https://azure.microsoft.com/updates?id=578262) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Local 上の DocumentDB](https://azure.microsoft.com/updates?id=578255) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Arc 対応 DocumentDB](https://azure.microsoft.com/updates?id=578242) （公開日: 2026-11-17）
- [一般提供: VS Code 用 DocumentDB 拡張機能](https://azure.microsoft.com/updates?id=578237) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure DocumentDB の全文検索](https://azure.microsoft.com/updates?id=578232) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Network Watcher – パケット キャプチャの分析情報](https://azure.microsoft.com/updates?id=578172) （公開日: 2026-11-17）
- [一般提供: Rust 用 Azure Cosmos DB SDK](https://azure.microsoft.com/updates?id=578054) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Cosmos DB での埋め込み生成](https://azure.microsoft.com/updates?id=578049) （公開日: 2026-11-17）
- [一般提供: Azure Cosmos DB 用 Azure Backup](https://azure.microsoft.com/updates?id=578044) （公開日: 2026-11-17）
- [一般提供: Azure SQL Managed Instance のゾーン冗長 Next-gen GP ティア](https://azure.microsoft.com/updates?id=578033) （公開日: 2026-11-17）
- [一般提供: 複数データベースの可用性グループに対する Azure SQL Managed Instance リンクのサポート](https://azure.microsoft.com/updates?id=578028) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Managed Redis のシャード レベル メトリック](https://azure.microsoft.com/updates?id=577599) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Managed Redis の Redis 8](https://azure.microsoft.com/updates?id=577594) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Managed Redis の IP フィルタリング](https://azure.microsoft.com/updates?id=577589) （公開日: 2026-11-17）
- [一般提供: Azure Cache for Redis から Azure Managed Redis への移行ツール](https://azure.microsoft.com/updates?id=577579) （公開日: 2026-11-17）
- [パブリック プレビュー: Azure Managed Redis エージェント キット](https://azure.microsoft.com/updates?id=577568) （公開日: 2026-11-17）
- [一般提供: Azure Managed Redis のキー空間通知](https://azure.microsoft.com/updates?id=577558) （公開日: 2026-11-17）
- [一般提供: Azure Managed Redis のデータベース統合ガイダンス](https://azure.microsoft.com/updates?id=577553) （公開日: 2026-11-17）
- [一般提供: Azure Cosmos DB の全文検索 BM25 スコア プロジェクション](https://azure.microsoft.com/updates?id=577531) （公開日: 2026-11-17）
- [一般提供: Azure Cosmos DB のセマンティック リランカー](https://azure.microsoft.com/updates?id=577520) （公開日: 2026-11-17）
- [パブリック プレビュー: Premium SSD v2 上の Azure Database for MySQL](https://azure.microsoft.com/updates?id=577515) （公開日: 2026-11-17）
- [一般提供: Azure HorizonDB の Microsoft Entra 認証](https://azure.microsoft.com/updates?id=575111) （公開日: 2026-11-17）
- [一般提供: Azure HorizonDB のユーザー割り当てマネージド ID](https://azure.microsoft.com/updates?id=575069) （公開日: 2026-11-17）
- [一般提供: Azure HorizonDB の geo 冗長バックアップと復元](https://azure.microsoft.com/updates?id=574168) （公開日: 2026-11-17）
- [一般提供: Azure HorizonDB でバックアップ保持期間を 1 ～ 35 日にカスタマイズ](https://azure.microsoft.com/updates?id=574163) （公開日: 2026-11-17）
- [一般提供: Azure HorizonDB クラスターのプライベート エンドポイント サポート](https://azure.microsoft.com/updates?id=574153) （公開日: 2026-11-17）
- [パブリック プレビュー: Windows Trusted Launch](https://azure.microsoft.com/updates?id=572591) （公開日: 2026-11-17）
- [一般提供: Azure Cosmos DB のスループット バケット](https://azure.microsoft.com/updates?id=571488) （公開日: 2026-11-17）
- [限定プレビュー: Azure HorizonDBでのAIモデル管理](https://azure.microsoft.com/updates?id=563097) （公開日: 2026-11-17）