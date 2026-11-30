---
title: "Azureウィークリーニュース（2026年11月23日〜2026年11月29日）"
date: 2026-11-30
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "2026年11月23日〜2026年11月29日のAzure最新情報をまとめてお届けします。"
---
## 今週のハイライト

- Microsoft Foundryで、エージェントの運用管理や改善に役立つ機能が複数プレビュー公開されました。
- Foundry IQのファイル知識ソースと、Azure Storageのアクセス許可を利用した検索結果の制御が一般提供になりました。
- Azure Firewallのワイルドカード対応と、Azure Front Door／Application GatewayのWAF Insightsが一般提供になりました。
- Azure FunctionsでのJava 8、11、17のサポートは、2027年9月1日に終了する予定です。

## AI・機械学習

### Foundry Agent Serviceで独自ゲートウェイを使ってMCPツールを管理（パブリックプレビュー）

MCPツールへの通信を、組織が管理する既存のAI GatewayまたはAzure API Management経由にできます。ゲートウェイ側でMCPルートを設定し、そのエンドポイントをAgent Serviceに指定して利用します。  
[元記事](https://azure.microsoft.com/updates?id=581498)

### Foundry Agent Serviceで分析結果からエージェントを最適化（パブリックプレビュー）

プロンプトエージェントのトレースから得られた対象インサイトを起点に、指示文や関数呼び出しツールの説明を変更した候補を作成し、評価できます。調査で見つけた課題を、改善案の検証につなげやすくなります。  
[元記事](https://azure.microsoft.com/updates?id=581483)

### Foundry Agent Serviceでホステッドエージェントの外向き通信先を一元管理（パブリックプレビュー）

Azure Policyを使って、ホステッドエージェントが接続できる外部の宛先を管理できます。エージェント作成者は、準拠する送信ポリシーをエージェントのバージョン作成前に設定し、外向きリクエストを制御します。  
[元記事](https://azure.microsoft.com/updates?id=581328)

### Microsoft Foundryでモデルとエージェントの利用コストを制御（パブリックプレビュー）

Foundryのリソースまたはプロジェクトに、支出額やトークン数の予算を設定できます。設定したしきい値に達した際は、Azure Event Gridで通知するか、新しいリクエストをブロックできます。  
[元記事](https://azure.microsoft.com/updates?id=581323)

### Azure Document IntelligenceとContent Understanding向けのAzure Developer CLI拡張（パブリックプレビュー）

Microsoft Foundryで、Azure Developer CLIの`azd ai cu`コマンドを使って文書を分析できます。分析結果はMarkdownまたはJSON形式で保存できます。  
[元記事](https://azure.microsoft.com/updates?id=581318)

### Foundry Agent ServiceでホステッドエージェントのネイティブA2Aパススルー（パブリックプレビュー）

Agent2Agent（A2A）リクエストをResponsesプロトコルに変換せず、そのままエージェントへ転送できるようになります。既存のA2Aエージェントを、プロトコル変換レイヤーなしでAgent Serviceに接続できます。  
[元記事](https://azure.microsoft.com/updates?id=581313)

### Azure Storageのアクセス許可をAzure AI SearchとFoundry IQで利用（一般提供）

Azure AI SearchとFoundry IQで、対応するAzure Storageのアクセス許可を使って検索結果へのアクセスを制御できるようになりました。ユーザーごとの権限に応じたコンテンツを検索アプリケーションやAIエージェントに返せるため、アクセス制御の重複実装を減らせます。  
[元記事](https://azure.microsoft.com/updates?id=581303)

### AI Gatewayでモデルルーターを利用（パブリックプレビュー）

AI Gatewayの自動モデル選択で、Microsoft Foundryのモデルルーターを使って、モデルエイリアス配下のモデルをリクエストごとに評価できます。ゲートウェイは評価結果とエイリアスの優先順位・重みを組み合わせて、リクエスト先のモデルを選びます。  
[元記事](https://azure.microsoft.com/updates?id=581398)

### Microsoft FoundryのモデルルーターがResponses APIに対応（一般提供）

モデルルーターを、リソースエンドポイントとプロジェクトエンドポイントの両方でResponses APIから利用できるようになりました。モデルにモデルルーターのデプロイ名を指定すると、Responses APIを使うアプリケーションに自動モデル選択を組み込めます。  
[元記事](https://azure.microsoft.com/updates?id=581393)

### Foundry IQでファイル知識ソースを利用（一般提供）

ファイルをFoundry IQの管理対象知識ソースに直接アップロードできるようになりました。Foundry IQがファイルを処理・インデックス化するため、検索用にストレージアカウントや定期実行のインデクサーを別途用意せずに、ナレッジベースから検索できます。  
[元記事](https://azure.microsoft.com/updates?id=581368)

### Microsoft Foundryでエージェントのインサイトを利用（一般提供）

エージェントのトレースを分析し、繰り返し発生する傾向や関連する問題をインサイトとして確認できます。インサイトと根拠となるトレースを調べ、Agent Optimizerで改善案を試すことで、よく発生する失敗の調査と優先順位付けに役立ちます。  
[元記事](https://azure.microsoft.com/updates?id=581363)

### Azure SpeechのHD V3音声でスタイルと指示を制御（パブリックプレビュー）

Foundry ToolsのAzure Speechで、HD V3音声の話し方をスタイルや指示によって調整できるようになりました。音声エージェントやナレーションなどで、音声表現を制御する際に利用できます。  
[元記事](https://azure.microsoft.com/updates?id=581353)

### Azure AI Content Safetyの一部機能を2027年4月30日に廃止

Azure AI Content Safetyのプレビュー機能のうち、マルチモーダル分析、カスタムカテゴリ（迅速設定）、一部の接続・非接続コンテナーなどが廃止対象です。該当機能を利用している場合は、廃止日までに利用状況を確認し、代替手段への移行を計画してください。  
[元記事](https://azure.microsoft.com/updates?id=577474)

## コンピューティング

### Azure FunctionsでJava 8、11、17のサポートを2027年9月1日に終了

Azure FunctionsにおけるJava 8、11、17のサポートは、2027年9月1日に終了します。対象アプリは引き続き実行できますが、セキュリティ更新とカスタマーサービスの提供が終了するため、サポート対象のJavaバージョンへの移行を進めてください。  
[元記事](https://azure.microsoft.com/updates?id=568586)

## セキュリティ

### Azure Firewallのネットワークルールでワイルドカードドメインに対応（一般提供）

Azure Firewallのネットワークルールで、`*.contoso.com`のようなワイルドカードを使ったFQDN指定が一般提供になりました。複数のサブドメインを対象にするルールを簡潔に記述し、宛先の管理を効率化できます。  
[元記事](https://azure.microsoft.com/updates?id=582030)

### Azure Front Door向けWAF Insights（一般提供）

Azure Front DoorのWAFポリシーに組み込まれたダッシュボードで、WAFのログとメトリックをまとめて確認できるようになりました。ブロックされたリクエストなどを調査し、WAFの動作を把握するのに役立ちます。  
[元記事](https://azure.microsoft.com/updates?id=579285)

### Azure Application Gateway向けWAF Insights（一般提供）

Azure Application GatewayのWAFポリシーでも、ログとメトリックを統合したWAF Insightsが一般提供になりました。組み込みのダッシュボードからブロックされたリクエストなどを確認し、問題の調査を進められます。  
[元記事](https://azure.microsoft.com/updates?id=579280)

## 開発ツール

### Foundry Toolkit for VS Codeで独自のコンテナーレジストリからエージェントをデプロイ（一般提供）

Foundry Toolkit for Visual Studio Codeから、顧客が管理するコンテナーレジストリの事前構築済みイメージを使ってホステッドエージェントをデプロイできるようになりました。Azure Container Registry以外のレジストリも対象で、Foundryプロジェクトに対応するレジストリ接続を選択して利用します。  
[元記事](https://azure.microsoft.com/updates?id=581478)

## その他

### Azure Virtual NetworkでECMP次ホップを利用（パブリックプレビュー）

Azure Virtual NetworkでEqual-Cost Multi-Path（ECMP）ルーティングがパブリックプレビューになりました。1つのユーザー定義ルート（UDR）で複数のネットワークアプライアンスへトラフィックを分散でき、次ホップは2〜16個まで構成できます。  
[元記事](https://azure.microsoft.com/updates?id=582326)

### Azure Site RecoveryがUltra Diskのゾーン間災害復旧に対応（一般提供）

Azure Site Recoveryで、Azure Ultra Diskを使用する仮想マシンのゾーン間災害復旧（Zonal DR）が一般提供になりました。パフォーマンス要件の高い仮想マシンをAvailability Zone間で複製し、ゾーン障害時に別のゾーンへ復旧できます。  
[元記事](https://azure.microsoft.com/updates?id=582171)

## その他の更新

- [[プレビュー] パブリック プレビュー: Microsoft Foundry のモデル ルーターでモデル デプロイを使用する](https://azure.microsoft.com/updates?id=581388) （公開日: 2026-11-23）
- [[プレビュー] パブリック プレビュー: Microsoft Foundry のモデル ルーターで Messages API を使用する](https://azure.microsoft.com/updates?id=581383) （公開日: 2026-11-23）
- [[プレビュー] パブリック プレビュー: Microsoft Foundry でデプロイなしでモデル ルーターを呼び出す](https://azure.microsoft.com/updates?id=581378) （公開日: 2026-11-23）
- [[プレビュー] パブリック プレビュー: Microsoft Foundry のエージェント評価で人による注釈を使用する](https://azure.microsoft.com/updates?id=581358) （公開日: 2026-11-23）
- [[プレビュー] パブリック プレビュー: Foundry IQ の IQ Retriever Zero](https://azure.microsoft.com/updates?id=581343) （公開日: 2026-11-23）
- [[プレビュー] パブリック プレビュー: Microsoft Foundry のガードレール エクスペリエンスの更新](https://azure.microsoft.com/updates?id=581338) （公開日: 2026-11-23）
- [[プレビュー] パブリック プレビュー: Foundry IQ の Enterprise Knowledge Graph](https://azure.microsoft.com/updates?id=581333) （公開日: 2026-11-23）
- [[プレビュー] パブリック プレビュー: Azure Database for PostgreSQL の拡張バースト可能レベル (Basv2)](https://azure.microsoft.com/updates?id=574535) （公開日: 2026-11-23）