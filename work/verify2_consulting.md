# consulting.json / consulting2.json 再検証結果（選択肢作り直し後）

確認: 53問（CI-001〜CI-028、CI2-001〜CI2-025） / 修正: 4問（choiceNotes修正3、解説修正1）/ 正解の変更: なし

| 問題ID | 種別 | 理由 | 根拠URL |
|---|---|---|---|
| CI-016 | 解説修正 | 送信メッセージがレコードトリガーフロー（保存後）のアクションとして送信できること（Winter '22 以降）と、再送が最大24時間であることを明記。正解（フロー＋送信メッセージ）は妥当 | https://admin.salesforce.com/blog/2021/learn-moar-in-winter-22-with-flow-enhancements / https://developer.salesforce.com/docs/atlas.en-us.api.meta/api/sforce_api_om_outboundmessaging.htm |
| CI2-019 | choiceNotes修正（[3]） | 「廃止予定で新規作成できず」は2026年時点で古い。Winter '23 以降は新規作成不可、2025年12月31日でサポート終了済みに修正 | https://admin.salesforce.com/blog/2021/go-with-the-flow-whats-happening-with-workflow-rules-and-process-builder / https://www.salesforceben.com/salesforce-announces-end-of-support-for-workflow-rules-process-builder |
| CI2-021 | choiceNotes修正（[3]） | 「承認申請ボタンには入力画面がない」は不正確（申請時にコメントは入力できる）。コメント程度で条件による入力切替やチェック結果表示ができない、に修正 | https://help.salesforce.com/s/articleView?id=platform.approvals_submit.htm&type=5 |
| CI2-024 | choiceNotes修正（[4]） | Apex の Database.insertAsync による外部オブジェクトの非同期書き込み（BackgroundOperation）があるため、「ERP停止中は処理できない」と一律に言い切らず、画面・フローからの書き込みは ERP へ直接送られ停止中は失敗し、イベント駆動の疎結合にもならない、に修正 | https://developer.salesforce.com/docs/atlas.en-us.apexcode.meta/apexcode/apex_connector_external_objects_writeable.htm |

## 確認済みで修正不要とした主な事実（優先確認分）
- CI2-017: Apex の addError(フィールド) でも項目横にエラーを出せるが、入力規則（エラー表示場所＝項目）で宣言的に実現できるため、宣言的ツール優先の原則で正解[1]は妥当。ページレイアウトはフェーズで切り替わらない（レコードタイプ・プロファイル単位）。
- CI-016: HTTP コールアクションは REST（External Services ベース）向けで、組み込みの自動再試行はない — https://admin.salesforce.com/blog/2023/integrations-are-easier-than-ever-with-flow-http-callouts
- CI-026: Chatter Free は CRM レコード・カスタムオブジェクトにアクセス不可。Customer Community は外部ユーザー向けライセンス。Salesforce Platform ライセンスはカスタムアプリと取引先・取引先責任者を利用でき、リード・商談は不可。
- CI-014: データインポートウィザードは5万件まで・商談非対応。CI-019: sObject Collections は1回200件。CI-022: 共有ルールのアクセスレベルは参照のみ/参照・更新のみ。CI2-008: ミュート権限セットは1グループ1つ。CI2-011: Partial Copy は最大5GB・1オブジェクト1万件。

## 未確認・懸念点
- CI-016: 送信メッセージのフローアクション導入時期（Winter '22）は公式リリースノート本文ではなく admin.salesforce.com ブログで確認。
- CI2-019: プロセスビルダーの新規作成ブロック時期は資料により Winter '23 / Summer '23 と揺れがある（ワークフロールールは Winter '23 で確定）。選択肢の正誤には影響しない。
- CI-026: Platform ライセンスと Sales Cloud の価格差・Customer Community の社員利用不可は公式ページ（JS描画）で本文確認できず、一般知識に基づく。
- CI2-010[4]: Salesforce to Salesforce は新規組織で提供が終了している可能性があるが、選択肢の正誤（1組織で運用する前提に反する）には影響しないため未修正。
- CI-022 解説の「制限ルールは取引先非対応」は前回検証（verify_consulting.md）に依拠し、今回は再確認していない。
