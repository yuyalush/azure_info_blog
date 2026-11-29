---
title: "Azureウィークリーニュース（2026年09月07日〜2026年09月13日）"
date: 2026-09-14
draft: false
tags:
  - "Azure"
  - "週次ニュース"
  - "アップデート"
categories:
  - "週次ニュース"
description: "2026年09月07日〜2026年09月13日のAzure最新情報をまとめてお届けします。"
---
## 今週のハイライト

- Azure Copilot トラブルシューティング エージェントが一般提供され、Azure portal から運用上の問題を調査・解決しやすくなりました。
- Azure Functions Flex Consumption で、TLS/SSL 証明書とエンドツーエンド TLS 暗号化が一般提供されました。
- Azure Ephemeral OS Disk のフル キャッシュが一般提供され、OS ディスクの I/O 性能とストレージ障害への耐性が向上します。
- Azure Storage Mover で、オンプレミスの SMB ファイル共有をエージェントなしで Azure Files に移行する機能がパブリック プレビューになりました。
- AKS の Azure Linux with OS Guard は、2026年12月10日にサポート終了予定です。移行先として Azure Container Linux が案内されています。

## AI・機械学習

### Azure Copilot トラブルシューティング エージェントが一般提供

[Azure Copilot トラブルシューティング エージェントが一般提供](https://azure.microsoft.com/updates?id=570980)

Azure Copilot に組み込まれたトラブルシューティング エージェントが一般提供されました。Azure Copilot と Azure portal の「サポート + トラブルシューティング」から利用でき、問題の検出から解決までの調査を支援します。

### AI エージェントのガバナンスでコストを管理し、投資対効果を示す

[AI エージェント最適化の経済性：ガバナンスによるコスト管理と投資対効果の証明](https://azure.microsoft.com/en-us/blog/the-economics-of-agent-optimization-how-ai-agent-governance-controls-cost-and-proves-roi/)

Microsoft Foundry で AI エージェントのコストを最適化し、投資として管理するための考え方を紹介しています。エージェントのガバナンス制御や成果の測定を通じて、コスト管理と投資対効果の説明につなげる方法を解説しています。

### 適応的なアプローチで科学的発見を促進する

[ベンチマークを超えて：適応的なアプローチが科学的発見を促進する](https://azure.microsoft.com/en-us/blog/beyond-the-benchmark-how-an-adaptive-approach-drives-scientific-discovery/)

研究開発におけるエージェント型 AI の活用を取り上げ、複数の仮説を検討し、証拠に基づいて検証しながら進める方法を紹介しています。一度の回答を得るだけでなく、結果から学び、新しい情報に応じて探究の進め方を調整することが重要です。

## コンピューティング

### Azure Ephemeral OS Disk のフル キャッシュが一般提供

[VM と VMSS 向け Azure Ephemeral OS Disk のフル キャッシュが一般提供](https://azure.microsoft.com/updates?id=570551)

新しい仮想マシンと Virtual Machine Scale Sets で、OS イメージ全体をローカル ストレージにキャッシュする機能が一般提供されました。キャッシュ完了後はリモート ストレージからの読み取りが不要になり、低ミリ秒の応答時間や最大10倍の I/O 性能向上、ストレージの一時的な中断に対する耐性が期待できます。

### AKS の Azure Linux with OS Guard がサポート終了へ

[廃止予定：Azure Kubernetes Service の Azure Linux with OS Guard](https://azure.microsoft.com/updates?id=571257)

Azure Kubernetes Service における Azure Linux with OS Guard（プレビュー）のサポートは、2026年12月10日に終了します。同日以降、新しいノードプールを作成できず、対象ノードプール向けの新しいノード イメージやセキュリティ パッチも提供されなくなるため、後継として案内されている Azure Container Linux への移行を計画してください。

### Azure のゾーン冗長設計をコンポーネントごとに検討する

[ゾーンは2つか3つか：ゾーン障害に強い Azure ワークロードの設計指針](https://azure.microsoft.com/en-us/blog/two-zones-or-three-a-design-framework-for-zone-resilient-azure-workloads/)

ワークロード全体に一律のゾーン数を適用するのではなく、各コンポーネントがどの障害に耐える必要があるかを基準に設計する方法を解説しています。サービス側で提供されるゾーン冗長性を活用し、3つ目の障害ドメインが必要なコンポーネントに絞って3ゾーン構成を検討します。

### インフラストラクチャのレジリエンスはモダナイズから

[インフラストラクチャのレジリエンスの未来はモダナイズから始まる](https://azure.microsoft.com/en-us/blog/the-future-of-infrastructure-resiliency-starts-with-modernization/)

重要な業務を継続するには、障害や中断に耐えられるインフラストラクチャへの信頼が欠かせないと説明しています。モダナイズをレジリエンス向上につなげるための考え方を紹介しています。

### Microsoft がコンテナー管理分野でリーダーに選出

[Microsoft、2026年 Gartner® Magic Quadrant™ のコンテナー管理分野でリーダーに選出](https://azure.microsoft.com/en-us/blog/microsoft-named-a-leader-in-the-2026-gartner-magic-quadrant-for-container-management/)

Microsoft が、2026年の Gartner® Magic Quadrant™ のコンテナー管理分野でリーダーに選出されたことを発表しました。AKS、Azure Arc、Azure Container Apps を活用し、AI ワークロードやハイブリッド ワークロードを大規模に実行する方法にも触れています。

## セキュリティ

### Azure Functions Flex Consumption で TLS/SSL 証明書とエンドツーエンド TLS が一般提供

[Azure Functions Flex Consumption の TLS/SSL 証明書とエンドツーエンド TLS 暗号化が一般提供](https://azure.microsoft.com/updates?id=570940)

Flex Consumption で、アプリ単位の証明書管理モデルを使った TLS/SSL 証明書のサポートが一般提供されました。各アプリで秘密鍵付き証明書（.pfx）を最大3つ、公開証明書（.cer）を最大3つ保持でき、カスタム ドメインやクライアント証明書認証、相互 TLS などに利用できます。

### Azure Storage のユーザーに紐づくユーザー委任 SAS が一般提供

[Azure Storage のユーザーに紐づくユーザー委任 SAS が一般提供](https://azure.microsoft.com/updates?id=569241)

ユーザー委任 SAS の柔軟性と Microsoft Entra ID によるユーザー単位のアクセス制御を組み合わせた機能が、全リージョンで一般提供されました。SAS トークンを委任元のユーザーに結び付けることで、Azure Storage へのアクセスをより細かく管理できます。

## 開発ツール

### Azure Developer CLI の拡張機能フレームワークが一般提供

[Azure Developer CLI（azd）の拡張機能フレームワークが一般提供](https://azure.microsoft.com/updates?id=570881)

Azure Developer CLI（azd）に独自の機能を追加する拡張機能フレームワークが一般提供されました。組織やパートナーは、独自ツールの統合や開発・デプロイ作業の自動化などを行う拡張機能を構築し、配布できます。

### Playwright Workspaces が3つのリージョンで一般提供

[Playwright Workspaces がオーストラリア東部、日本東部、スイス北部で一般提供](https://azure.microsoft.com/updates?id=570919)

Azure App Testing の Playwright Workspaces が、オーストラリア東部、日本東部、スイス北部で一般提供されました。クラウド上のブラウザーを使った Playwright のエンドツーエンド テストを並列実行でき、トレース、動画、スクリーンショットなどのデバッグ情報や CI/CD 連携も利用できます。

## その他

### オンプレミスの SMB ファイル共有をエージェントなしで Azure Files に移行

[プレビュー：オンプレミスの SMB ファイル共有から Azure Files（SMB）へのエージェントレス移行](https://azure.microsoft.com/updates?id=570910)

Azure Storage Mover で、オンプレミスの Windows Server や NAS の SMB 共有から Azure Files へ、移行エージェントを配置せずにデータを移行する機能がパブリック プレビューになりました。既存のプライベート接続を通じて Storage Mover が SMB 共有に接続するため、オンプレミスのエージェントの導入・登録・保守を減らせます。