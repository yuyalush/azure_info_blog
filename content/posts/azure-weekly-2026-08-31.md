---
title: "Azureウィークリーニュース（2026年08月31日〜2026年09月06日）"
date: 2026-09-07
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "2026年08月31日〜2026年09月06日のAzure最新情報をまとめてお届けします。"
---
## 今週のハイライト

- Azure Multicloud Interconnectのパブリックプレビューが開始され、AzureとAWS間のプライベート接続をマネージドサービスで構成できるようになりました。
- AKSではAzure Linuxの機密VM、Artifact Streaming、Windows Server 2025が一般提供となり、セキュリティとコンテナー起動の改善が進みました。
- Azure MonitorのAuxiliaryログプランで、対応テーブルの拡大やプラン切り替え、Azure Government・中国リージョンへの対応が一般提供されました。
- Azure FirewallのSNATルート自動学習や、Defender for CloudのAzure Container Apps対応が一般提供となりました。
- Microsoft FoundryではGPT-6 Astraの提供が始まり、企業向けAIエージェントのコンテキスト設計によるコスト最適化も紹介されました。

## AI・機械学習

### GPT-6 AstraがMicrosoft Foundryで一般提供開始

OpenAIの新しいフロンティアモデルGPT-6 Astraが、Microsoft Foundryの限定アクセスプログラムを通じて提供開始となりました。参加する顧客から順次利用可能になる予定です。[元記事](https://azure.microsoft.com/en-us/blog/gpt-6-astra-frontier-intelligence-for-work-now-generally-available-in-microsoft-foundry/)

### 企業のAI変革にはエンドツーエンドのプラットフォームが重要

AIを本番環境に導入するには、モデルだけでなく、インフラ、データ、アプリケーション、開発ツールを連携させることが重要だと解説しています。Azureがこれらを一体的に提供するプラットフォームとして、企業のAI活用を支える点を紹介しています。[元記事](https://azure.microsoft.com/en-us/blog/enterprise-ai-transformation-relies-on-the-end-to-end-platform-azure-was-built-for-this-moment/)

### 企業向けAIエージェントのコンテキスト設計とコスト最適化

AIのコスト最適化では、モデルの選定に加えて、知識検索、ツール選択、メモリなどのコンテキスト設計が重要です。Microsoft Foundryを活用し、エージェントの応答品質とコスト効率を大規模に改善する考え方を紹介しています。[元記事](https://azure.microsoft.com/en-us/blog/the-economics-of-agent-optimization-context-engineering-for-enterprise-ai-agents/)

### MicrosoftのマーケティングチームがAIで専門知識を拡張

Microsoftのマーケティングチームが、AIを活用して専門知識を組織内に広げる取り組みを紹介しています。市場や技術の変化に迅速に対応するための、AI活用の事例として参考になります。[元記事](https://azure.microsoft.com/en-us/blog/inside-microsofts-marketing-team-scaling-expertise-with-ai/)

## コンピューティング

### Azure Linux向け機密VMが一般提供

AKSでAzure Linuxを利用する機密VM（CVM）が一般提供となり、機密性の高いコンテナー ワークロードを保護されたノードプールで実行できるようになりました。対応するAzure Linux 3とCVM対応VMサイズを使ってノードプールを作成でき、アプリケーションのコード変更を伴わずに移行できます。[元記事](https://azure.microsoft.com/updates?id=570100)

### AKSのArtifact Streamingが一般提供

Azure Container RegistryのArtifact Streamingを使うことで、コンテナーイメージ全体の取得完了を待たずにAKS上でワークロードを起動できます。イメージの展開待ちを短縮し、クラスターでのワークロード起動やスケールを効率化できます。[元記事](https://azure.microsoft.com/updates?id=570095)

### AKSでWindows Server 2025が一般提供

AKSでWindows Server 2025のサポートが一般提供となりました。Stable ABI、Generation 2 VMの既定化、containerd 2.0、FIPSの既定有効化などが含まれ、Windowsベースのワークロードを新しい基盤へ移行する際の選択肢になります。[元記事](https://azure.microsoft.com/updates?id=570090)

### Azure VMのディスク単位の回復性がパブリックプレビュー

Azure VMでは、接続されたマネージドディスクへのアクセスが長時間失われると、従来はディスク接続の回復後にVMを自動再起動していました。今回プレビューとなったディスク単位の回復性では、一時的なディスク喪失を許容できるアプリケーション向けに別の動作を選択できます。[元記事](https://azure.microsoft.com/updates?id=569711)

## セキュリティ

### Azure Front Doorのプロファイル・ルート単位WAFポリシーがプレビュー

Azure Front DoorのWAFポリシーを、プロファイル単位とルート単位で関連付けられる機能がパブリックプレビューとなりました。プロファイル全体に共通の保護を適用しながら、特定のアプリケーション、ドメイン、ルートには個別のポリシーを設定できます。[元記事](https://azure.microsoft.com/updates?id=569804)

### Azure FirewallのSNATルート自動学習が一般提供

Azure Firewallが登録済みおよびプライベートの宛先プレフィックスを定期的に学習し、No-SNAT範囲として自動適用できるようになりました。これにより、SNAT設定の手動管理を簡素化し、通信元の元のIPアドレスを維持しやすくなります。[元記事](https://azure.microsoft.com/updates?id=570474)

### Defender for CloudがAzure Container Appsのセキュリティ態勢管理に対応

Microsoft Defender for CloudのServerless Containers Postureで、Azure Container Apps環境を扱えるようになりました。ID、ネットワーク、コンテナーやイメージなどのリスクを、既存のワークフローから確認できます。[元記事](https://azure.microsoft.com/updates?id=570282)

### Microsoftの物理セキュリティ部門がAzure ArcとAzure Virtual Desktopで運用を拡大

Microsoftの物理セキュリティエンジニアリングチームが、Azure ArcとAzure Virtual Desktopを活用してハイブリッド環境の運用を簡素化した事例です。可視性の向上と、グローバル規模でのセキュリティ運用の拡張方法を紹介しています。[元記事](https://azure.microsoft.com/en-us/blog/how-microsofts-physical-security-engineering-team-scaled-hybrid-operations-with-azure-arc-and-azure-virtual-desktop/)

## 開発ツール

### Azure Copilot Observability AgentがBasic・Auxiliaryテーブルプランに対応

Azure MonitorのAI運用支援機能であるAzure Copilot Observability Agentが、BasicおよびAuxiliaryテーブルプランのログを対話型分析や詳細調査で扱えるようになりました。コンテナーの標準出力・標準エラー、監査ログ、ノードのsyslogなどを低コストのプランに移しつつ、エージェントによる分析に活用できます。[元記事](https://azure.microsoft.com/updates?id=570250)

## その他

### Azure Virtual Network Manager IPAMの対応リージョンを拡大

Azure Virtual Network ManagerのIPアドレス管理（IPAM）が、米国政府リージョンのVirginia、Texas、Arizona、および中国のNorth 3、East 3で一般提供となりました。IPアドレスの計画と割り当てを一元化し、重複しないアドレスの自動割り当てを支援します。[元記事](https://azure.microsoft.com/updates?id=570557)

### Azure Database for MySQLのリーダーエンドポイントがプレビュー

Azure Database for MySQL - Flexible Serverで、複数のレプリカを利用する場合のリーダーエンドポイントがパブリックプレビューとなりました。読み取り専用の接続を複数レプリカへ自動分散し、アプリケーション側の接続管理を簡素化できます。[元記事](https://azure.microsoft.com/updates?id=569653)

### Azure MonitorのAuxiliaryログプランでテーブル対応とプラン切り替えが一般提供

Azure Monitor LogsのAuxiliaryテーブルプランで、一部の標準Azureテーブルが利用可能になり、DCRベースのカスタムテーブルに加えて対応範囲が広がりました。また、テーブルのプラン切り替えも一般提供され、保持頻度やクエリ頻度に応じたログコストの調整に役立ちます。[元記事](https://azure.microsoft.com/updates?id=569904)

### Azure MonitorのAuxiliaryログプランがAzure Governmentと中国で一般提供

大量で詳細なログを、コンプライアンスや監査目的で低コストに取り込み・保持するAuxiliaryログプランが、Azure Government（Fairfax）と中国のリージョンで一般提供となりました。ソブリンクラウド環境でも、ログ保管コストを抑える選択肢が利用できます。[元記事](https://azure.microsoft.com/updates?id=569899)

### Microsoft Marketplaceで発注書のマッピングが利用可能に

Microsoft Marketplaceの購入額を発注書に対応付け、請求書の費用を社内の会計要件に沿って整理できるようになりました。発注書別の補足請求ビューを利用できるほか、請求後最大3か月まで費用の割り当てを変更できます。[元記事](https://azure.microsoft.com/updates?id=569700)

### Azure Multicloud Interconnectがプレビュー

Azureと対応する他クラウド間のプライベート接続を提供する、マネージドサービスのパブリックプレビューが始まりました。最初の接続先としてAWSがサポートされ、複数クラウドに分散したアプリケーションやデータ、AIワークロードの接続を簡素化します。[元記事](https://azure.microsoft.com/updates?id=570364)

### AzureとAWSをつなぐAzure Multicloud Interconnectを発表

Azure Multicloud Interconnectは、AzureとAWS間のプライベート接続を、クラウドネイティブなネットワーク体験で実現するサービスです。オープンな相互運用標準を基盤とし、マルチクラウドやAIワークロードに伴う運用の複雑さを軽減します。[元記事](https://azure.microsoft.com/en-us/blog/introducing-azure-multicloud-interconnect-for-aws/)