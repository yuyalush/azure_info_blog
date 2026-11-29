---
title: "Azureウィークリーニュース（2026年10月19日〜2026年10月25日）"
date: 2026-10-26
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "2026年10月19日〜2026年10月25日のAzure最新情報をまとめてお届けします。"
---
## 今週のハイライト

- Azure Backupで、Premium SSD v2およびUltra Diskを使用するVMのファイル・フォルダー単位の復旧が一般提供されました。
- Azure Monitorで高度なプラットフォーム メトリックと、メトリック利用状況の分析機能が一般提供されました。
- Azure Front Door PremiumのWAFカスタムルールで、サービス タグによる送信元IPアドレスの照合が可能になりました。
- Azure Application Gatewayで、Managed HSM内に秘密鍵を保持したままTLS終端を行う機能が一般提供されました。
- Azure DNSとTraffic Managerの連携により、CNAMEを介さないDNSベースの負荷分散が可能になりました。

## AI・機械学習

### 主権を保ったAIのための、エッジからクラウドまでの共通基盤

ワークロードごとに適切な環境を選び、必要な制御を適用しながら一貫性を保つ、主権AIアーキテクチャの考え方が紹介されています。エッジからクラウドまで柔軟に配置するための設計指針として参考になります。  
[記事を読む](https://azure.microsoft.com/en-us/blog/designing-for-sovereign-ai-a-shared-foundation-from-edge-to-cloud/)

## コンピューティング

### Azure BackupでPremium SSD v2およびUltra Diskの項目レベル復旧が一般提供

Premium SSD v2およびUltra Diskを使用するAzure VMで、個別のファイルやフォルダーを復旧できるようになりました。Azure portal、CLI、PowerShellから復旧用の実行ファイルまたはスクリプトを生成できます。  
[更新情報を見る](https://azure.microsoft.com/updates?id=577963)

### Azure Data Lake Storage向けABFS Vectored Readが一般提供

ABFS Vectored Readは、近接するファイル範囲の読み取りをまとめ、非同期に実行することで、ストレージへのリクエスト数やネットワーク往復を減らします。選択的なParquetクエリなどに対応するSparkワークロードでは、設定を有効にすることで利用できます。  
[更新情報を見る](https://azure.microsoft.com/updates?id=577618)

### Azure Cosmos DBの安全なキー ローテーションが一般提供

アカウントキーが最後に使用された時刻を示すメタデータを確認できるようになりました。利用中のキーを把握してからローテーションや無効化を行えるため、認証情報の変更によるサービス停止リスクを抑えやすくなります。  
[更新情報を見る](https://azure.microsoft.com/updates?id=576716)

### Azure Monitorの高度なプラットフォーム メトリックが一般提供

リソースの変化や傾向をより細かく把握するための高度なプラットフォーム メトリックが一般提供されました。Azure portalから有効化でき、対象となるサブスクリプションでは製品内の案内も表示されます。  
[更新情報を見る](https://azure.microsoft.com/updates?id=575329)

### Azure Monitor workspaceのメトリック利用状況分析が一般提供

Azure Monitor workspaceで、メトリックの利用量や傾向、取り込み量の変化を確認できるようになりました。未使用のメトリックを特定し、コストの最適化や容量計画に役立てられます。  
[更新情報を見る](https://azure.microsoft.com/updates?id=577165)

## セキュリティ

### Microsoft Entraで通信事業者を選択する機能を発表

2026年10月30日から、SMSや音声による認証に対応するサードパーティの通信事業者を組織が選択できるようになります。事業者はMicrosoft Security Storeから選び、契約関係は各組織が事業者と直接管理します。  
[更新情報を見る](https://azure.microsoft.com/updates?id=577273)

### Azure Front Door Premium WAFでサービス タグ条件が一般提供

Azure Front Door PremiumのWAFカスタムルールで、リクエストの送信元IPアドレスをサービス タグと照合できるようになりました。サービス タグはAzureサービスのIPアドレス範囲をまとめたもので、アドレスの変更はMicrosoftによって自動的に反映されます。  
[更新情報を見る](https://azure.microsoft.com/updates?id=577156)

### Azure Key Vault Managed HSMを使ったApplication GatewayのKeyless TLSが一般提供

Application Gatewayで、秘密鍵をAzure Key Vault Managed HSMの外に出さずにTLS終端を行えるようになりました。TLSハンドシェイクの署名処理はHSM内で実行され、マネージドIDとロールベースのアクセス制御を利用できます。  
[更新情報を見る](https://azure.microsoft.com/updates?id=577130)

### VNetピアリング経路の無効化がパブリック プレビュー

ルートテーブルを使い、サブネットに適用されるシステム生成のVNetピアリング経路を抑制する機能がプレビューになりました。ピアリング接続自体は維持されるため、大規模なハブアンドスポーク構成でユーザー定義ルートと組み合わせ、通信経路を制御できます。  
[更新情報を見る](https://azure.microsoft.com/updates?id=576242)

### デジタル主権に向けた制御と選択肢の拡充

政府、重要インフラ、規制対象業界などのシステムで、必要な制御を維持しながらテクノロジーを活用する重要性が取り上げられています。組織がデジタル主権を実現するうえでの選択肢と制御の拡充について説明しています。  
[記事を読む](https://blogs.microsoft.com/blog/2026/10/20/advancing-digital-sovereignty-with-greater-control-and-choice/)

## 開発ツール

今週、該当する発表はありません。

## その他

### Azure DNSでTraffic Manager連携によるDNSベースの負荷分散が一般提供

Azure DNSのレコードセットをTraffic Managerプロファイルに直接関連付けられるようになりました。trafficmanager.netを指すCNAMEレコードが不要になり、追加のDNS問い合わせを省略できるほか、DNSSECとの互換性も実現します。  
[更新情報を見る](https://azure.microsoft.com/updates?id=573917)