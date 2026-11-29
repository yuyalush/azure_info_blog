---
title: "Azureウィークリーニュース（2026年09月28日〜2026年10月04日）"
date: 2026-10-05
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "2026年09月28日〜2026年10月04日のAzure最新情報をまとめてお届けします。"
---
## 今週のハイライト

- Azure VMでは複数シリーズの退役が発表・実施されました。対象VMを利用中の場合は、移行先の検討とスケジュール確認が必要です。
- Azure NetApp Filesで、クールアクセス利用時のQoS改善と大容量ボリュームの高性能モードが一般提供されました。
- SQL Server on Azure Localが一般提供され、Azureへの常時接続が難しい環境向けの選択肢も拡充されました。
- SQL関連では、移行支援用のAIエージェントスキルやSSMSのデータベースDevOps機能などが一般提供されました。

## AI・機械学習

### FabConとSQLCon 2026：Copilotとエージェントを支えるデータ基盤を構築
FabConおよびSQLCon Barcelona 2026で、Microsoft FabricとSQLに関する新機能が発表されました。CopilotやAIエージェントの活用を支える、信頼性の高いデータ基盤の構築がテーマです。  
[発表内容を読む](https://azure.microsoft.com/en-us/blog/fabcon-and-sqlcon-2026-in-barcelona-building-the-data-foundation-for-microsoft-copilot-and-agents/)

### SQLの評価・移行・検証を支援するエージェントスキルが一般提供
SQL ServerからAzureへの移行を支援する、再利用可能なAI活用型スキルが一般提供されました。移行元の評価や移行先の選定、実行後の検証までを支援し、手作業を減らせます。  
[詳細を見る](https://azure.microsoft.com/updates?id=571899)

## コンピューティング

### DCsv3およびDCdsv3シリーズVMの退役を発表
DCsv3およびDCdsv3シリーズのLinux、Windows、Dedicated Host VMは、2029年10月31日に退役します。対象VMを利用している場合は、業務要件に応じて後継のDCasv6、DCadsv6、DCesv6、DCedsv6シリーズなどへの移行を計画してください。  
[詳細を見る](https://azure.microsoft.com/updates?id=569592)

### NVv4シリーズVMが退役
NVv4シリーズの対象VMは2026年9月30日に退役しました。残存するVMは割り当て解除され、利用できなくなるとともに課金も停止します。  
[詳細を見る](https://azure.microsoft.com/updates?id=573415)

### NVv3シリーズVMが退役
NVv3シリーズの対象VMは2026年9月30日に退役しました。残存するVMは割り当て解除され、サービスレベル契約とサポートの対象外となります。  
[詳細を見る](https://azure.microsoft.com/updates?id=573414)

### Dv3、Dsv3、Ev3、Esv3シリーズVMの退役を発表
パブリッククラウドのDv3、Dsv3、Ev3、Esv3シリーズVMは、2029年11月15日に退役する予定です。対象VMを本番環境で利用している場合は、アプリケーションへの影響を確認し、余裕をもって移行計画を立ててください。  
[詳細を見る](https://azure.microsoft.com/updates?id=572346)

### Lasv5およびLaosv5ストレージ最適化VMが一般提供
第5世代AMD EPYCプロセッサー（Turin）を搭載したLasv5およびLaosv5シリーズが一般提供されました。2〜160 vCPUのサイズを選択でき、vCPUあたり8GiBのメモリと720GBのローカルNVMeディスク容量を備えます。  
[詳細を見る](https://azure.microsoft.com/updates?id=572630)

### Azure VMのライフサイクル管理を強化
Azure VMのライフサイクルポリシーにより、VMシリーズの移行や退役に関する情報を、より予測しやすい形で提供する取り組みが紹介されました。利用中のVMのライフサイクルを把握し、計画的な移行に役立てられます。  
[記事を読む](https://azure.microsoft.com/en-us/blog/enhancing-microsoft-azure-virtual-machine-lifecycle/)

### Azureハードウェアのライフサイクル全体を管理
Microsoftは、効率的なシステムやCircular Centersを活用し、データセンターのハードウェアをより長く有効利用する取り組みを紹介しました。大規模なクラウド基盤における、ハードウェアのライフサイクル管理と資源効率の向上がテーマです。  
[記事を読む](https://azure.microsoft.com/en-us/blog/responsible-infrastructure-at-hyperscale-managing-the-full-lifecycle-of-azure-hardware/)

### Functions on Azure Container Apps V1の退役を発表
Functions on Azure Container Apps V1は、2027年9月29日に退役する予定です。対象アプリは退役後に実行やイベント処理ができなくなるため、期限までにV2ホスティングモデルへの移行を進めてください。  
[詳細を見る](https://azure.microsoft.com/updates?id=570800)

## セキュリティ

### PostgreSQL Flexible Serverがクロステナントの顧客管理キーに対応
Azure Database for PostgreSQL Flexible Serverで、サーバーとは異なるMicrosoft EntraテナントにあるAzure Key VaultまたはAzure Managed HSMのキーを利用できるようになりました。データベース運用と暗号化キーの所有を分離したいSaaS事業者やISVに適しています。  
[詳細を見る](https://azure.microsoft.com/updates?id=571783)

## 開発ツール

### Visual Studio Code向けSQL Formatterが一般提供
Visual Studio Code上でSQLスクリプトを整形できるSQL Formatterが一般提供されました。書式設定をカスタマイズできるため、チームやプロジェクトのコーディングスタイルに合わせてSQLを統一できます。  
[詳細を見る](https://azure.microsoft.com/updates?id=571872)

### SSMSでSQLプロジェクトを使ったデータベースDevOpsが一般提供
SSMSでMicrosoft.Build.Sqlプロジェクトを利用し、データベース変更の実装や管理、共同作業を行えるようになりました。テーブルやストアドプロシージャなどのスキーマをローカルで定義し、データベース開発のサイクルに活用できます。  
[詳細を見る](https://azure.microsoft.com/updates?id=571852)

### Azure SQLの2026年9月後半の更新
Azure SQL Database Hyperscale Premiumシリーズに160および192 vCoreの選択肢が追加され、最大コンピューティング容量が拡大しました。また、自動インデックス圧縮によるストレージ使用量の削減など、複数の機能強化が行われています。  
[詳細を見る](https://azure.microsoft.com/updates?id=571643)

## その他

### Azure NetApp Filesのクールアクセス機能強化が一般提供
Azure NetApp FilesのPremiumおよびUltraサービスレベルで、クールアクセスを有効にした場合のQoSが改善されました。データのクール層への移動に応じてスループットを自動調整し、ホットデータの性能を保ちながらコスト最適化を支援します。  
[詳細を見る](https://azure.microsoft.com/updates?id=573032)

### Azure NetApp Filesの大容量ボリューム向けブレークスルーモードが一般提供
大容量ボリューム向けのブレークスルーモードにより、HPCやEDAなど高い性能と拡張性を求めるワークロードをサポートします。ワークロード特性に応じて最大2PiBのボリュームと最大80GiB/sのスループットを利用できます。  
[詳細を見る](https://azure.microsoft.com/updates?id=573027)

### SQL Server on Azure Localが一般提供
SQL Server on Azure Localが一般提供され、データの配置やインフラストラクチャ、接続性を管理しながら、Azure Local上でSQL Serverを運用できるようになりました。オンプレミスやエッジなど、データを置く場所を維持しながら環境を近代化したい場合に利用できます。  
[記事を読む](https://www.microsoft.com/en-us/sql-server/blog/2026/09/28/sql-server-on-azure-local-is-now-generally-available/)

### Azure Localの接続モードでSQL Serverサポートが一般提供
Azure Localの接続モードでSQL Serverを利用し、Azure Arcを通じて集中管理やガバナンス、監視、セキュリティ、ライセンス管理を活用できるようになりました。オンプレミス、エッジ、クラウドで一貫したハイブリッド運用を目指す環境に適しています。  
[詳細を見る](https://azure.microsoft.com/updates?id=571841)

### Azure Localの非接続環境向けSQL Serverが一般提供
Azure Local Disconnected Operations（ALDO）により、Azureへの継続的な接続が難しい環境でもSQL Serverを運用できるようになりました。インターネット接続が制限された環境や、セキュリティ要件の厳しい環境での利用を想定しています。  
[詳細を見る](https://azure.microsoft.com/updates?id=571836)

### Azure Arc対応SQL Serverがイタリア北部で利用可能に
Azure Arc対応SQL Serverがイタリア北部リージョンで利用可能になりました。SQL ServerインスタンスをAzure Arcに接続し、Azureベースのインベントリ管理、ガバナンス、セキュリティ、評価、ライセンス管理を利用できます。  
[詳細を見る](https://azure.microsoft.com/updates?id=570763)

## その他の更新

- [公開プレビュー：Azure Database for PostgreSQL elastic clusters のメジャーバージョンアップグレード（MVU）](https://azure.microsoft.com/updates?id=571504) （公開日: 2026-10-02）
- [発表：GitHub Copilot 向け Azure canvases](https://azure.microsoft.com/updates?id=573385) （公開日: 2026-09-30）
- [公開プレビュー：AKS での Ubuntu 26.04 サポート](https://azure.microsoft.com/updates?id=573214) （公開日: 2026-09-30）
- [公開プレビュー：Azure Virtual Machines 上の SQL Server の SQL パフォーマンス監視](https://azure.microsoft.com/updates?id=571894) （公開日: 2026-09-30）
- [公開プレビュー：Azure NetApp Files 向け Microsoft Entra Kerberos 認証](https://azure.microsoft.com/updates?id=573041) （公開日: 2026-09-29）
- [公開プレビュー：Microsoft SQL Agent Skills](https://azure.microsoft.com/updates?id=573003) （公開日: 2026-09-29）
- [公開プレビュー：Azure Database for PostgreSQL 向け長期保有（LTR）v2](https://azure.microsoft.com/updates?id=571914) （公開日: 2026-09-29）
- [公開プレビュー：Azure Database for PostgreSQL Ultra Disk](https://azure.microsoft.com/updates?id=571909) （公開日: 2026-09-29）
- [公開プレビュー：Azure Arc 対応 SQL Server のパフォーマンス監視](https://azure.microsoft.com/updates?id=571904) （公開日: 2026-09-29）
- [公開プレビュー：Azure SQL Database の SQL パフォーマンス監視](https://azure.microsoft.com/updates?id=571867) （公開日: 2026-09-29）
- [公開プレビュー：Azure SQL Database Hyperscale Serverless の自動一時停止と自動再開](https://azure.microsoft.com/updates?id=571857) （公開日: 2026-09-29）
- [公開プレビュー：2026 年 9 月下旬の Azure SQL 更新](https://azure.microsoft.com/updates?id=571846) （公開日: 2026-09-29）
- [公開プレビュー：Linux 上の SQL Server Azure VM 向けスクリプトベースのデプロイ](https://azure.microsoft.com/updates?id=571810) （公開日: 2026-09-29）
- [公開プレビュー：Hyperscale を含む Azure Arc から Azure SQL Database への直接移行](https://azure.microsoft.com/updates?id=571795) （公開日: 2026-09-29）
- [公開プレビュー：Virtual Machine Scale Sets の自動ゾーン配置](https://azure.microsoft.com/updates?id=571075) （公開日: 2026-09-29）
- [一般提供開始：Germany West Central での Azure Arc 対応 SQL Server](https://azure.microsoft.com/updates?id=570696) （公開日: 2026-09-29）
- [廃止：Azure Arc 対応 System Center Virtual Machine Manager は 2029 年 9 月 30 日に廃止されます](https://azure.microsoft.com/updates?id=570283) （公開日: 2026-09-29）
- [廃止：Microsoft HPC Pack](https://azure.microsoft.com/updates?id=570046) （公開日: 2026-09-29）
- [廃止：Azure IoT Central は 2029 年 9 月 20 日に廃止されます](https://azure.microsoft.com/updates?id=569914) （公開日: 2026-09-29）
- [公開プレビュー：Azure SQL Dev Hub](https://azure.microsoft.com/updates?id=572998) （公開日: 2026-09-28）
- [一般提供開始：Luxembourg - Azure Extended Zones](https://azure.microsoft.com/updates?id=572968) （公開日: 2026-09-28）
- [一般提供開始：Azure SQL のベクトル検索とベクトルインデックス](https://azure.microsoft.com/updates?id=571800) （公開日: 2026-09-28）
- [一般提供開始：2026 年 9 月下旬の Azure SQL Managed Instance 更新](https://azure.microsoft.com/updates?id=571632) （公開日: 2026-09-28）