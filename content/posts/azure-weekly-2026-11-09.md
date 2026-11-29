---
title: "Azureウィークリーニュース（2026年11月09日〜2026年11月15日）"
date: 2026-11-16
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "2026年11月09日〜2026年11月15日のAzure最新情報をまとめてお届けします。"
---
## 今週のハイライト

- Azure Front Door Premiumで、相互TLS認証が一般提供となり、JWT検証とWAFのレート制限グループ化がパブリックプレビューに入りました。
- Azure Front Doorでは、エッジアクションが一般提供となったほか、gRPCサポートがパブリックプレビューで利用可能になりました。
- AKS上のAIワークロード向けに、Azure Blob StorageのデータをローカルNVMeディスクにキャッシュする分散アクセラレーターがプレビュー公開されました。
- Azure Data Shareは2029年11月12日に廃止予定です。対象のデータ共有ワークロードは、Microsoft Fabricなどへの移行を検討してください。
- Azure Functionsで.NET 11のサポートが一般提供となりました。

## AI・機械学習

### AKS向けクラウドストレージ分散アクセラレーターがパブリックプレビュー

AKSクラスター内で動作する分散読み取りキャッシュ「Distributed accelerator for cloud storage（DACS）」が、AIワークロード向けにプレビュー公開されました。各ノードのローカルNVMeディスクにAzure Blob Storageの頻繁に読み込まれるデータをキャッシュし、推論時のモデル読み込みや繰り返しのデータ読み込みを高速化します。  
[元記事](https://azure.microsoft.com/updates?id=578454)

## コンピューティング

### Azure Functionsで.NET 11のサポートが一般提供

Azure Functionsで.NET 11を対象としたアプリを、分離ワーカーモデルで開発・実行できるようになりました。.NET 11のランタイム性能改善やAPI、開発ツールを活用できます。  
[元記事](https://azure.microsoft.com/updates?id=578773)

## セキュリティ

### Azure Front Doorの相互TLS認証が一般提供

Azure Front Door Premiumで、クライアント証明書を使う相互TLS（mTLS）認証が一般提供されました。証明書の要求・検証方法として4つのモードを選択でき、B2B、IoT、金融サービス、エンタープライズなどのアプリケーションやAPIの保護に利用できます。  
[元記事](https://azure.microsoft.com/updates?id=577678)

### Azure Front Door Auth PolicyによるJWT検証がパブリックプレビュー

Azure Front Door PremiumのAuth Policyで、Microsoft Entra IDが発行したベアラートークンを検証できる機能がプレビュー公開されました。プロファイル、ドメイン、ルートにポリシーを関連付けることで、APIやWebアプリケーションにリクエストが届く前にエッジで認証を確認できます。  
[元記事](https://azure.microsoft.com/updates?id=577673)

### Azure Front Door Premium WAFのレート制限グループ化がパブリックプレビュー

Azure Front Door PremiumのWAFで、レート制限ルールのリクエストを複数の条件でグループ化する機能がプレビュー公開されました。クライアントIPごとのカウントだけでは分散攻撃を検出しにくい場合に、追加のグループ化条件を使って制限を適用できます。  
[元記事](https://azure.microsoft.com/updates?id=580155)

## 開発ツール

### Static Web Appsで.NET 8および.NET 9のサポートが終了

Azure Static Web AppsのマネージドFunctions APIでは、.NET 8と.NET 9のサポートが2026年11月10日に終了しました。アプリは引き続き動作しますが、対象ランタイムへのセキュリティ更新とサポートは提供されなくなるため、.NET 10への移行が必要です。  
[元記事](https://azure.microsoft.com/updates?id=575106)

## その他

### Azure Data Shareが2029年11月12日に廃止予定

Azure Data Shareは2029年11月12日に廃止される予定です。スナップショット共有やインプレース共有を利用するデータ提供者、受信者、アプリケーションは、Microsoft Fabricの外部データ共有、クロステナント委任ショートカット、IQ共有、またはデータソースに適した共有方法への移行を計画してください。  
[元記事](https://azure.microsoft.com/updates?id=578818)

### Azure Monitorワークスペースの取り込み制限自動スケーリングがパブリックプレビュー

Azure Monitorワークスペース（AMW）で、利用状況に応じてワークスペースごとの取り込み上限を自動調整する機能がプレビュー公開されました。メトリック量の増加に合わせた上限引き上げや、利用状況に応じた引き下げを行い、手動での上限管理を減らせます。  
[元記事](https://azure.microsoft.com/updates?id=578207)

### Azure SQL Managed Instanceのパフォーマンス監視がパブリックプレビュー

Azure SQL Managed Instance向けに、Microsoftが管理するパフォーマンス監視機能がプレビュー公開されました。独自スクリプトや分散した監視ツールの管理、複数のManaged Instanceにまたがる分析情報の手動照合を減らすことを目的としています。  
[元記事](https://azure.microsoft.com/updates?id=574158)

### Azure Route ServerのIPv4/IPv6デュアルスタック対応がパブリックプレビュー

Azure Route ServerでIPv4とIPv6の両方を扱うデュアルスタックモードがプレビュー公開され、対応するハイブリッド接続で両アドレスファミリーのルート交換が可能になりました。既存のIPv4接続はそのまま利用でき、ルートマップを適用しながらIPv6ルーティングを段階的に導入できます。  
[元記事](https://azure.microsoft.com/updates?id=579746)

### Azure Front DoorでgRPCサポートがパブリックプレビュー

Azure Front Door StandardおよびPremiumで、gRPCアプリケーションを配信する機能がプレビュー公開されました。HTTP/2とHTTPSを利用するクライアントからの通信に対応し、サービスやメソッド単位のルーティング、正常なオリジンへのトラフィック分散が可能です。  
[元記事](https://azure.microsoft.com/updates?id=579383)

### Azure Front Doorのエッジアクションが一般提供

Azure Front Doorのエッジアクションが一般提供となり、クライアントリクエストやレスポンスの処理中に軽量なJavaScript関数を実行できるようになりました。ユーザーに近いエッジでリアルタイムの判断を行い、オリジン側のインフラを複雑にせずにパフォーマンスやセキュリティ、アプリケーションの柔軟性を高められます。  
[元記事](https://azure.microsoft.com/updates?id=579310)

### Azure File SyncによるArc対応Windows Serverのモダナイズがパブリックプレビュー

Arc対応Windows ServerをAzure File Syncに登録するための、Azureポータル上のガイド付き操作がプレビュー公開されました。エージェントのインストールやサーバー登録から同期設定までを進められ、既存のローカルファイルサーバーの利用感を保ちながら、Azure Filesとのハイブリッド利用やデータ移行を支援します。  
[元記事](https://azure.microsoft.com/updates?id=579854)