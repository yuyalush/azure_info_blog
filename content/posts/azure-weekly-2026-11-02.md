---
title: "Azureウィークリーニュース（2026年11月02日〜2026年11月08日）"
date: 2026-11-09
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "2026年11月02日〜2026年11月08日のAzure最新情報をまとめてお届けします。"
---
## 今週のハイライト

- Azure Front Doorで、ハイブリッド型の耐量子TLS鍵交換ポリシーが一般提供されました。
- Azure Site RecoveryのAzure Local対応と、VM Scale Setsのフレキシブル オーケストレーション対応が一般提供されました。
- Azure Database for PostgreSQLの安定版REST APIが公開され、保守管理やネットワーク移行などの機能が拡充されました。
- Azure Service Bus Premiumで、パーティション分割名前空間のgeo-replicationが一般提供されました。
- Azure Fluid Relayは2027年6月2日に提供終了予定です。利用中の場合は移行計画の確認が必要です。

## AI・機械学習

### falとの連携でMicrosoft FoundryのマルチモーダルAI体験を拡張

Microsoftとfalの連携により、Microsoft Foundryで動画生成機能が拡張されます。開発者は、創作的なアイデアを企業向けアプリケーションに組み込むための選択肢を得られます。  
[記事を読む](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/building-the-next-generation-of-multimodal-ai-experiences-with-fal-in-microsoft-/4570032)

### AIエージェントを単発プロジェクトではなく継続的な取り組みとして運用する

AIは個別のプロジェクトとして導入するのではなく、選定・設計・管理を継続する事業上の取り組みとして扱うべきだと解説しています。エージェントを長期的に活用するための考え方を確認できます。  
[記事を読む](https://azure.microsoft.com/en-us/blog/stop-treating-agents-as-one-off-projects-and-start-running-them-as-a-continuous-discipline/)

### 次のAIブレークスルーを支えるプラットフォーム

AIエージェントがより長期的で戦略的なタスクを担うようになるなか、その進化を支えるプラットフォームの役割を紹介しています。今後のAI活用を考えるうえでの背景情報として参照できます。  
[記事を読む](https://www.wired.com/sponsored/story/the-platform-behind-the-next-ai-breakthrough/)

## コンピューティング

### Azure Cobalt 200上でAzureシリコンを設計する：EDAワークロードの検証

Microsoftが、Azure Cobalt 200 VM上で電子設計自動化（EDA）ワークロードを実行した初期性能結果を紹介しています。シミュレーション、検証、静的タイミング解析の高速化と、クラウドインフラによる拡張性が取り上げられています。  
[記事を読む](https://azure.microsoft.com/en-us/blog/designing-azure-silicon-on-azure-silicon-eda-workloads-on-cobalt-200/)

### 障害を予測・検出し、ミッションクリティカルなワークロードの信頼性を強化

Azure Failure Prediction and Detection（AFPD）は、ハードウェア障害を予測し、対象ワークロードを移動するとともに、必要な対応を顧客に通知します。SAP on Azureを含む重要なワークロードで、障害による中断を抑える仕組みを紹介しています。  
[記事を読む](https://azure.microsoft.com/en-us/blog/predicting-and-detecting-failures-how-azure-strengthens-reliability-for-mission-critical-workloads/)

### Premium SSD v2とUltra Disk向けの複数ディスク復元ポイントがパブリックプレビューに

SCSIディスクコントローラーを使用するVMで、Premium SSD v2およびUltra Diskを対象とした複数ディスクのクラッシュ整合性復元ポイントがパブリックプレビューになりました。エージェントレスでVMの復元ポイントを取得でき、これらのディスクを利用する構成にも対応範囲が広がります。  
[更新情報](https://azure.microsoft.com/updates?id=579162)

### VMSSフレキシブル向けAzure Site Recoveryの機能強化が一般提供

フレキシブル オーケストレーションを使用するVirtual Machine Scale Sets上のVMに対し、Azure Site Recoveryの災害復旧機能が強化されました。ターゲット構成に加え、フェールオーバー、再保護、フェールバックまでの復旧手順が改善されています。  
[更新情報](https://azure.microsoft.com/updates?id=578926)

### Azure Local向けAzure Site Recoveryが一般提供

Azure Site RecoveryでAzure LocalのVMを保護し、Azureへレプリケートできるようになりました。Azureポータルから設定でき、対応するWindowsおよびLinux VMの災害復旧をクラウドへ拡張できます。  
[更新情報](https://azure.microsoft.com/updates?id=579111)

## セキュリティ

### Azure Front Doorの耐量子対応TLS鍵交換ポリシーが一般提供

Azure Front DoorでTLS鍵交換ポリシーを構成できるようになり、ハイブリッド型の耐量子鍵交換にも対応しました。Standard、Enhanced、Customのポリシーから、セキュリティ要件とクライアント互換性に応じた設定を選択できます。  
[更新情報](https://azure.microsoft.com/updates?id=577668)

### Azure FirewallのIPv6アプリケーションルールがパブリックプレビューに

Azure Firewallが、IPv6のHTTPおよびHTTPSトラフィックに対するレイヤー7フィルタリングに対応しました。IPv4とIPv6を併用する環境でも、アプリケーションレベルの制御を一貫して適用できます。  
[更新情報](https://azure.microsoft.com/updates?id=579507)

### Azure SQLのPITRバックアップで不変性の保持期間を延長する機能がプレビューに

Azure SQL DatabaseおよびAzure SQL Managed Instanceで、ポイントインタイムリストア（PITR）バックアップの不変性を、既定の最大7日から最大35日まで延長してロックできるようになります。長期間の保持が求められる金融機関などで、バックアップの改ざん防止を強化できます。  
[更新情報](https://azure.microsoft.com/updates?id=579305)

### Microsoft Defender for IoTのOTセキュリティ機能が提供終了予定

Microsoft Defender for IoTのOTセキュリティ機能は、3年間の移行期間を経て2029年10月に提供終了する予定です。この変更はOTセキュリティ機能に限られ、Microsoft Defender for EndpointのEnterprise IoT機能には影響しません。  
[更新情報](https://azure.microsoft.com/updates?id=576255)

## 開発ツール

### Azure Database for PostgreSQLの安定版REST API 2026-10-01が一般提供

Azure Database for PostgreSQL Flexible ServerのREST APIバージョン`2026-10-01`が一般提供されました。保守管理、イミュータブルバックアップ、クロステナントCMKを含むマルチテナント暗号化、FIPS設定、ネットワーク移行、Premium SSD v2などの機能が追加されています。  
[更新情報](https://azure.microsoft.com/updates?id=579300)

### Azure Storage Actionsにタスク更新の自動反映や実行制御などが追加

Azure Storage Actionsで、タスク定義の変更を既存の割り当てへ自動反映する機能や、実行制御、大文字・小文字を区別した一致判定が一般提供されました。Azure Blob StorageおよびData Lake Storageのデータ操作を、より柔軟に自動化できます。  
[更新情報](https://azure.microsoft.com/updates?id=578628)

### Azure SQL Databaseをポータルから再起動できる機能が一般提供

Azureポータルからデータベースの再起動やフェールオーバーを実行できるようになりました。単一データベース、Hyperscaleデータベース、エラスティックプール内のデータベースに対応し、REST API向けのスクリプト作成やサポートへの問い合わせなしで操作できます。  
[更新情報](https://azure.microsoft.com/updates?id=577992)

## その他

### Azure Route ServerのRoute Mapsが一般提供

Azure Route ServerのRoute MapsがAzureパブリッククラウドで一般提供されました。NVA、ExpressRouteゲートウェイ、VPNゲートウェイとのBGPピアリングで送受信するルートを細かく制御し、ハイブリッド接続のルーティングを管理できます。  
[更新情報](https://azure.microsoft.com/updates?id=578966)

### Azure Storage Discoveryで高度な容量分析がパブリックプレビューに

Azure Storage Discoveryで、アクセスパターン、データの経過期間、ストレージ層、オブジェクトサイズの分布、保持状態、バージョン管理などを把握できるようになりました。ストレージ使用量の増加要因を分析し、容量最適化の機会を見つけるのに役立ちます。  
[更新情報](https://azure.microsoft.com/updates?id=578655)

### Azure Service Bus Premiumのパーティション分割名前空間でgeo-replicationが一般提供

Azure Service Bus Premiumで、パーティション分割名前空間のgeo-replicationが一般提供されました。パーティション分割によるスループットの拡張と、メッセージおよびメタデータを別のAzureリージョンへ複製する信頼性を組み合わせられます。  
[更新情報](https://azure.microsoft.com/updates?id=579021)

### PostgreSQL Flexible ServerをVNet統合からプライベートエンドポイント対応構成へ移行可能に

Azure Database for PostgreSQL Flexible Serverで、既存のVNet統合構成を、プライベートエンドポイント対応のネットワーク構成へ変更できる機能が一般提供されました。バックアップは保持されますが、移行中に一時的な影響が発生する可能性があるため、事前の計画が必要です。  
[更新情報](https://azure.microsoft.com/updates?id=574541)

### Azure Fluid Relayが2027年6月2日に提供終了予定

Azure Fluid Relayは2027年6月2日に提供終了となり、その後はサービスを利用できなくなります。Fluid Framework自体はオープンソースとして引き続き利用でき、代替としてセルフホスト型のFluidサービスが案内されています。  
[更新情報](https://azure.microsoft.com/updates?id=570498)

## その他の更新

- [パブリック プレビュー：Application Gateway for Containers のプライベート イン​​グレス](https://azure.microsoft.com/updates?id=576393) （公開日: 2026-11-03）
- [パブリック プレビュー：Application Gateway for Containers の MCP ゲートウェイ](https://azure.microsoft.com/updates?id=576388) （公開日: 2026-11-03）
- [パブリック プレビュー：Application Gateway for Containers の JWT 検証](https://azure.microsoft.com/updates?id=576382) （公開日: 2026-11-03）
- [Azure Migrate を使用したオンプレミス NAS 共有の検出と評価が利用可能になりました](https://azure.microsoft.com/updates?id=577975) （公開日: 2026-11-02）