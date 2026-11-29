---
title: "Azureウィークリーニュース（2026年10月12日〜2026年10月18日）"
date: 2026-10-19
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "2026年10月12日〜2026年10月18日のAzure最新情報をまとめてお届けします。"
---
## 今週のハイライト

- Azure Databricksのサーバーレスコンピュートから、VNet内のプライベートリソースへ接続するためのゲートウェイがパブリックプレビューになりました。
- Managed HSMの外部キー管理とAzure Cloud HSMのハードウェア監査ログが一般提供され、キー管理や監査の選択肢が広がりました。
- Virtual Machine Scale Setsの自動ゾーンバランスと、Azure Site RecoveryによるAzure Arc対応Windowsサーバーの保護が一般提供されました。
- Azure Filesのリージョン間コピーと同期がプレビューになり、データ移行や事業継続に向けた運用を支援します。

## AI・機械学習

### エンタープライズ導入におけるオープンウェイトモデルのリスク管理
オープンウェイトモデルの選択肢が広がるなか、企業がモデルを構築・カスタマイズ・デプロイする際に考慮すべきリスクを取り上げています。モデルの活用を進めるうえで、導入後の管理も含めたリスク評価が重要です。  
[記事を読む](https://www.microsoft.com/en-us/security/blog/2026/10/16/managing-open-weight-model-risk-in-enterprise-deployments/)

### 次世代AIに向けたクラウドネイティブ基盤の進化
Azureが、アプリケーションやエージェントの構築、実行、最適化を大規模に支えるクラウドネイティブ基盤の進化を紹介しています。AIワークロードの拡大を見据え、実行環境の基盤づくりを検討する際の参考になります。  
[記事を読む](https://azure.microsoft.com/en-us/blog/evolving-the-cloud-native-foundation-for-the-next-generation-of-ai/)

### フロンティア時代のインフラ：業界連携によるインテリジェンスの拡大
大規模モデルの開発だけでなく、実用的な成果につながるインテリジェンスの提供へとAIの焦点が移りつつあると解説しています。業界を横断した協業が、次世代AIインフラの発展を支えるという視点を示しています。  
[記事を読む](https://azure.microsoft.com/en-us/blog/infrastructure-for-the-frontier-era-scaling-intelligence-through-open-industry-collaboration/)

### Azure Maia 300のアーキテクチャを詳しく解説
Azure Maia 300を、クラウド規模のエージェント推論に対応する単一のプラットフォームとして紹介しています。推論ワークロードの拡大を見据えたAzureのハードウェア設計を知ることができます。  
[記事を読む](https://azure.microsoft.com/en-us/blog/deep-dive-into-azure-maia-300-architecture/)

## コンピューティング

### Virtual Machine Scale Setsの自動ゾーンバランスが一般提供
可用性ゾーンにまたがってデプロイされたスケールセットを継続的に監視し、ゾーン間のインスタンス数に偏りが生じた場合に自動で再配置します。インスタンスの削除前に新しいインスタンスを作成する方式により、単一ゾーンの障害がアプリケーションへ与える影響を抑えるのに役立ちます。  
[更新情報](https://azure.microsoft.com/updates?id=576334)

### Azure Arc対応Windows VMware／物理サーバーのSite Recoveryサポートが一般提供
Azure Site Recoveryで、Azure Arcに接続されたWindows VMware仮想マシンとオンプレミスの物理サーバーを保護できるようになりました。災害復旧にSite Recoveryを使いながら、Azure Arcによるガバナンス、インベントリ、監視、管理も継続できます。  
[更新情報](https://azure.microsoft.com/updates?id=576214)

### Microsoftが2026年版Gartnerサーバー仮想化プラットフォームのリーダーに選出
Microsoftは、2026年版のGartner Magic Quadrant for Server Virtualization Platformsでリーダーに選出されたと発表しました。AzureとAzure Arcによる運用の一貫性、およびHyper-Vによるインフラの一貫性を紹介しています。  
[記事を読む](https://azure.microsoft.com/en-us/blog/microsoft-named-a-leader-in-the-2026-gartner-magic-quadrant-for-server-virtualization-platforms/)

## セキュリティ

### Azure Key Vault Managed HSMの外部キー管理が一般提供
Azure Key Vault Managed HSMの外部キー管理が、すべてのAzureパブリックリージョンで一般提供されました。物理的なキー暗号化キーの管理を自組織で維持したい場合に、顧客が運用するMicrosoftインフラ外のHSMに保持したキーを、対応するAzureサービスのカスタマー管理キーとして利用できます。  
[更新情報](https://azure.microsoft.com/updates?id=574296)

### Azure Cloud HSMのハードウェア監査ログが一般提供
Azure Cloud HSMで、対応するHSM管理操作についてハードウェア生成の監査記録を取得できるようになりました。人が読み取れる記録に加え、HSM署名付きのバイナリ監査データ、署名、証明書を利用でき、監視やコンプライアンス報告、フォレンジック調査に役立ちます。  
[更新情報](https://azure.microsoft.com/updates?id=576377)

### オープンソースのIntegrated HSM技術でハードウェアセキュリティを強化
Microsoftが、オープンソースのIntegrated HSM技術や協業を通じてハードウェアセキュリティを進める取り組みを紹介しています。暗号鍵の保護に関する技術動向を把握したい場合に参考となる内容です。  
[記事を読む](https://azure.microsoft.com/en-us/blog/advancing-hardware-security-with-open-source-integrated-hsm-technology/)

## 開発ツール

### Azure DatabricksのPrivate network gatewayがパブリックプレビュー
Azure Databricksのサーバーレスコンピュートから、VNet内や推移的に接続されたネットワーク上のリソースへ、単一のマネージドゲートウェイを通じて接続できるようになりました。複数のプライベートリソースへのアクセスや、独自のファイアウォールなどを経由した送信通信のルーティングに利用できます。  
[更新情報](https://azure.microsoft.com/updates?id=576556)

## その他

### Azure Filesのリージョン間コピーと同期がパブリックプレビュー
Azure Storage Moverを使い、同一テナント内のストレージアカウント、Azureリージョン、サブスクリプション間でAzure Filesのデータをコピー・同期できるようになりました。増分転送をスケジュールしてセカンダリコピーを維持でき、事業継続、ファイル共有の集約、データ配置の最適化に活用できます。  
[更新情報](https://azure.microsoft.com/updates?id=576542)

### Standard service endpointが一般提供
Azure Private Linkファミリーの新機能として、Azure IaaSワークロードからAzure PaaSサービスへの接続に利用できるStandard service endpointが一般提供されました。従来のサービスエンドポイントにおける管理性やスケール上の制約に対応し、パブリックIPアドレスをネットワーク識別子として利用してNetwork Security Perimeterと連携します。  
[更新情報](https://azure.microsoft.com/updates?id=571025)