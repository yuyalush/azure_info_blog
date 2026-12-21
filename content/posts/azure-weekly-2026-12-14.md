---
title: "Azureウィークリーニュース（2026年12月14日〜2026年12月20日）"
date: 2026-12-21
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "2026年12月14日〜2026年12月20日のAzure最新情報をまとめてお届けします。"
---
## 今週のハイライト

- Azure Databricks のプライベート ネットワーク ゲートウェイが一般提供され、サーバーレス コンピューティングから顧客の仮想ネットワーク内リソースへ接続できるようになりました。
- Azure Database for PostgreSQL のエラスティック クラスターで、変更データ キャプチャ（CDC）がパブリック プレビューになりました。
- Azure SQL Database のジオレプリカで、プライマリとセカンダリの同期遅延を Azure Monitor から確認できるようになりました。
- Azure Database for PostgreSQL で Premium SSD v2 のストレージ自動拡張が一般提供されました。
- Azure ネットワーク セキュリティ境界で、サードパーティー リソース向けの Service Tags による受信ルールが一般提供されました。

## AI・機械学習

### Azure Databricks のプライベート ネットワーク ゲートウェイが一般提供

Azure Databricks のサーバーレス コンピューティングから、顧客の仮想ネットワークや接続先ネットワークのリソースへ接続するための、単一のマネージド ゲートウェイが一般提供されました。ネットワーク接続を集約して管理したい場合に利用できます。  
[元記事](https://azure.microsoft.com/updates?id=583590)

### AIへの投資を価値につなげるインフラストラクチャ

MicrosoftはIgniteで、AIへの投資を管理し、その価値を引き出すためのスタック全体にわたる機能を紹介しました。AIの導入・運用を検討する際は、モデルだけでなく、それを支えるインフラストラクチャも含めて投資を評価することが重要です。  
[元記事](https://azure.microsoft.com/en-us/blog/the-path-from-ai-spend-to-ai-value-runs-through-your-infrastructure/)

## コンピューティング

### MicrosoftとNVIDIAが大規模AIデータセンターを設計する方法

大規模なAIの提供には、用途に合わせたコンピューティング、ネットワーク、データセンター設計が欠かせません。MicrosoftとNVIDIAが、AIの次の段階に向けてこれらの要素をどのように設計しているかを紹介しています。  
[元記事](https://azure.microsoft.com/en-us/blog/inside-the-ai-datacenter-how-microsoft-and-nvidia-engineer-for-scale/)

## セキュリティ

### ネットワーク セキュリティ境界の受信ルールでService Tagsが一般提供

Azureネットワーク セキュリティ境界で、サードパーティー リソース向けにService Tagsを受信ルールとして利用できる機能が一般提供されました。IPアドレスを個別に管理する代わりにService Tagsを使うことで、対象リソースへの受信アクセスをルール化できます。  
[元記事](https://azure.microsoft.com/updates?id=583641)

### モダナイゼーションによるセキュリティ強化

Microsoftは、製品やサービスにおける耐量子暗号（PQC）への移行を加速し、業界と連携して保護に必要な標準の整備を進めています。将来の脅威に備え、暗号技術の更新計画を検討する際の背景情報として確認できます。  
[元記事](https://azure.microsoft.com/en-us/blog/strengthening-security-through-modernization/)

### 検証可能なソブリンティを実現するMicrosoftとIntelの取り組み

AIの普及に伴い、デジタル主権はデータの保管場所だけでなく、ワークロードに対する制御の範囲にも広がっています。Microsoft Sovereign CloudとIntelが、シリコンからクラウドまで各層で制御を適用し、その動作を検証する方法を紹介しています。  
[元記事](https://azure.microsoft.com/en-us/blog/sovereignty-you-can-verify-how-microsoft-and-intel-build-trust-into-every-layer/)

## 開発ツール

### SqlClient移行・更新向けAIスキルが一般提供

GitHub Copilot、Claude Code、Codex、Cursorで利用できるエージェント スキルが提供され、.NETアプリケーションをSystem.Data.SqlClientからMicrosoft.Data.SqlClientへ移行したり、古いMicrosoft.Data.SqlClientを更新したりできます。既存環境の基準を作成し、リリースノートの変更点を対応付けながら移行を支援します。  
[元記事](https://azure.microsoft.com/updates?id=583435)

## その他

### Azure Database for PostgreSQLのエラスティック クラスターでCDCがプレビュー

Azure Database for PostgreSQLのエラスティック クラスターで、変更データ キャプチャ（CDC）がパブリック プレビューになりました。分散PostgreSQLテーブルへの追加・更新・削除を取得してストリーミングできるため、下流システムで差分データを処理する用途に利用できます。  
[元記事](https://azure.microsoft.com/updates?id=571509)

### Azure SQL Databaseのジオレプリカ同期遅延をポータルで確認

Azure Monitorの`replication_lag_seconds`メトリックを使って、セカンダリ データベースがプライマリに対して何秒遅れているかを確認できる機能が一般提供されました。ジオレプリカの状態を監視し、同期状況の把握に役立てられます。  
[元記事](https://azure.microsoft.com/updates?id=583252)

### Premium SSD v2でAzure Database for PostgreSQLのストレージ自動拡張が一般提供

Azure Database for PostgreSQLで、Premium SSD v2を対象とするストレージ自動拡張が一般提供されました。データ量の増加に合わせて容量を拡張できるため、手動でのサイズ変更やワークロードの中断を避けやすくなります。  
[元記事](https://azure.microsoft.com/updates?id=580100)