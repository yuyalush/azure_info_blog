---
title: "Azureウィークリーニュース（2026年09月14日〜2026年09月20日）"
date: 2026-09-21
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "2026年09月14日〜2026年09月20日のAzure最新情報をまとめてお届けします。"
---
## 今週のハイライト

- Microsoft Foundry エージェントの組織内での有効化・無効化や、Microsoft 365 Copilot／Teamsへの公開が一般提供になりました。
- Azure Database for PostgreSQLでPostgreSQL 18のサポートが一般提供となり、レプリケーション状態を監視するメトリックも追加されました。
- Azure Virtual Network Managerの大規模メッシュ接続が一般提供となり、1つの構成で最大3,000の仮想ネットワークを接続できます。
- Azure Application GatewayでHTTP/3 over QUICのパブリックプレビューが始まりました。
- SAP向けコンテナーイメージは2026年10月14日に削除予定です。利用中の場合は、サポート対象のSAPエージェントへの移行を計画してください。

## AI・機械学習

### Microsoft Foundryエージェントの有効化・無効化が一般提供

Microsoft Foundryエージェントを、Microsoft Admin CenterのAgent 365ガバナンス画面から有効化・無効化できるようになりました。開発者に依頼せず、組織内でエージェントを利用可能にするかどうかを管理できます。  
[元記事](https://azure.microsoft.com/updates?id=571826)

### Microsoft Foundryのホステッドエージェント向けネットワーク送信制御が一般提供

Foundry Agent Serviceのホステッドエージェントで、通信先を許可・拒否したり、通信先を書き換えたりするルールを設定できるようになりました。監査モードでは拒否対象の通信を記録しつつブロックしませんが、書き換えルールは適用されます。ヘッダー変換ルールはプレビューで、監査モードでも有効です。  
[元記事](https://azure.microsoft.com/updates?id=571821)

### Microsoft FoundryエージェントのMicrosoft 365 Copilot／Teamsへの公開が一般提供

Foundryで開発したエージェントを、Microsoft 365 CopilotやTeamsへ直接公開できるようになりました。個別のデプロイパイプラインやボット登録、アプリマニフェストを用意する手間を減らし、利用者への展開を簡素化できます。  
[元記事](https://azure.microsoft.com/updates?id=571816)

### Foundry Agent ServiceのFoundry Routinesがパブリックプレビュー

公開済みエージェントを、スケジュールや業務イベントをきっかけに自動実行するFoundry Routinesがプレビューになりました。外部のワークフローやキューなどを組み合わせる構成を簡素化し、エージェントの実行を管理できます。  
[元記事](https://azure.microsoft.com/updates?id=563536)

## コンピューティング

### SAP向けMdsv4／Msv4シリーズ仮想マシンがパブリックプレビュー

第6世代Intel Xeon Scalableプロセッサーを搭載した、メモリ最適化型のMdsv4およびMsv4シリーズがプレビューになりました。SAPを含むメモリ集約型・ミッションクリティカルなワークロード向けに、性能や拡張性、信頼性の向上を目指しています。  
[元記事](https://azure.microsoft.com/updates?id=571530)

### Azure Red Hat OpenShiftのホステッドコントロールプレーンがパブリックプレビュー

Azure Red Hat OpenShiftの新しいデプロイ विकल्पとして、コントロールプレーンをワーカーノードから分離し、マネージドサービスとして実行する方式がプレビューになりました。アプリケーションを実行するノードと制御プレーンの運用を分離し、OpenShift環境の近代化を支援します。  
[元記事](https://azure.microsoft.com/updates?id=571621)

### Windows AppのAzure Virtual Desktop向け新エンドポイントを発表

2026年10月初旬から、Windows AppはAzure Virtual Desktopへのクライアント側通信に3つの新しいワイルドカードFQDNを使用する予定です。端末側でネットワーク通信を制限している場合は、利用開始前にこれらの接続先を許可してください。  
[元記事](https://azure.microsoft.com/updates?id=571360)

## セキュリティ

### Azure Payments HSM v2がパブリックプレビュー

決済処理、認証情報の発行、PIN処理、鍵管理などに対応する、単一テナント型の高可用性Payment HSMサービスがプレビューになりました。基盤の可用性やライフサイクル運用をMicrosoftが担いながら、顧客は分離されたHSMクラスターに対する管理者権限を保持できます。  
[元記事](https://azure.microsoft.com/updates?id=570509)

## 開発ツール

### Azure Database for PostgreSQL向けPostgreSQLスキルとMCPプラグインがパブリックプレビュー

PostgreSQLやAzure Database for PostgreSQLに関する知識を、対応するAIコーディングアシスタントで活用できるプラグインがプレビューになりました。MCPサーバーを通じてデータベースの情報を確認し、クエリ実行や変更適用などの操作を支援します。  
[元記事](https://azure.microsoft.com/updates?id=569664)

## その他

### Azure Database for PostgreSQLエラスティッククラスターでPostgreSQL 18が一般提供

Azure Database for PostgreSQLエラスティッククラスターで、PostgreSQL 18を利用できるようになりました。分散型の大規模ワークロードで、PostgreSQL 18の機能や改善を活用できます。  
[元記事](https://azure.microsoft.com/updates?id=571047)

### Azure Database for PostgreSQLのトラブルシューティングガイドを拡充

Flexible Server向けに、CPUやメモリ、IOPS、一時ファイル使用量、自動バキュームに関するトラブルシューティングガイドが拡充されました。調査手順に沿って原因を特定し、パフォーマンス問題の解決に役立てられます。  
[元記事](https://azure.microsoft.com/updates?id=571042)

### PostgreSQL Flexible Serverに論理レプリケーションスロットの同期状態メトリックを追加

Azure Database for PostgreSQL Flexible Serverで、論理レプリケーションスロットの同期状態を示すAzure Monitorメトリックが利用可能になりました。同期済み、追いつき中、不明の状態を確認でき、レプリケーションの健全性やスロットの準備状況を把握できます。  
[元記事](https://azure.microsoft.com/updates?id=568414)

### Azure Virtual Network Managerの大規模メッシュが一般提供

Azure Virtual Network Managerの接続グループを利用した大規模メッシュ接続が一般提供になりました。対象リージョンでは、既定で1つのメッシュ接続構成に最大3,000の仮想ネットワークを接続できます。  
[元記事](https://azure.microsoft.com/updates?id=571572)

### SAPコンテナーイメージを2026年10月14日に削除予定

コンテナー化されたSAPデータコネクターは2026年9月14日に退役し、現在はサポートおよび保守の対象外です。コンテナーイメージは10月14日に削除されるため、その後は新規取得や再デプロイ、スケール、障害復旧などに利用できません。サポート対象のSAPエージェントへの移行を進めてください。  
[元記事](https://azure.microsoft.com/updates?id=571342)

### Azure SQLの2026年9月中旬アップデート

Azure SQL論理サーバーのソフト削除機能がプレビューになりました。論理サーバーを削除しても、設定した保持期間内であれば自分で復元でき、誤削除からの復旧に役立ちます。  
[元記事](https://azure.microsoft.com/updates?id=571056)

### 分散ハイブリッドインフラストラクチャ分野でMicrosoftがリーダーに選出

Gartnerの2026年分散ハイブリッドインフラストラクチャ分野の評価で、Microsoftがリーダーに選出されたと発表されました。ブログでは、統合された単一製品アーキテクチャや、ハイパーコンバージド型と分離型の双方に対応する柔軟性などが紹介されています。  
[元記事](https://azure.microsoft.com/en-us/blog/microsoft-recognized-as-a-leader-in-the-2026-gartner-magic-quadrant-for-distributed-hybrid-infrastructure/)

### Azure Application GatewayでHTTP/3 over QUICがパブリックプレビュー

Azure Application Gatewayで、QUICを利用するHTTP/3によるフロントエンド接続がプレビューになりました。接続確立の高速化や遅延の低減、通信の回復性向上が期待でき、低遅延が重要なWebアプリケーションやAPIで活用できます。  
[元記事](https://azure.microsoft.com/updates?id=571123)