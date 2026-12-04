# consulting3.json / practical3.json 再検証結果（選択肢作り直し後のファクトチェック）

確認: 59問（CI3-001〜CI3-030、PA3-001〜PA3-030 ※PA3-017 は削除済み）/ 修正: 3問（解説修正2、choiceNotes修正1）/ 正答変更: なし

| 問題ID | 種別 | 理由 | 根拠URL |
|---|---|---|---|
| CI3-025 | 解説修正 | Data Detect は Salesforce Shield の構成要素（Platform Encryption / Event Monitoring / Field Audit Trail / Data Detect の4つ）であることを確認。Field Audit Trail・Data Detect も Shield の構成要素だが今回の要件に該当しないこと、Health Check は Shield ではない標準機能であることを解説で明示し、誤答の理由が「Shield 外だから」と誤解されないようにした。choiceNotes は事実と合っており変更なし | https://www.salesforce.com/platform/shield/ , https://www.salesforce.com/platform/shield/guide/ |
| PA3-030 | 解説修正（choiceNotes[2]） | 「『最近使ったデータ』はタブ（ナビゲーション項目）として追加できない」は公式に確認できなかったため、確認できる理由（ナビゲーションバーの項目は別ページへ移動する）に書き換え。正解のユーティリティバーに標準ユーティリティ「Recent Items（最近使ったデータ）」「Notes（メモ）」を追加できることは確認済み | https://developer.salesforce.com/docs/atlas.en-us.api_console.meta/api_console/sforce_api_console_lightning_utility_popout.htm , https://admin.salesforce.com/blog/2018/utility-bar-end-users-best-friend |
| PA3-029 | 解説修正 | 英語版 Trailhead ユニットは現在も「Sales Cloud Everywhere」（Chrome 拡張機能、閲覧中のページを離れずにレコードを作成・更新）だが、独・西・仏・伊などの言語版では「Agentforce Sales Everywhere」の見出しになっているため、別名を解説に付記。正答は変更なし | https://trailhead.salesforce.com/content/learn/modules/sales-cloud-everywhere-for-sales-teams/learn-about-sales-cloud-everywhere |

## 優先確認項目の結論
- CI3-013: Salesforce Optimizer アプリは Hyperforce 組織で Winter '26、それ以外の組織で Summer '26 に廃止（2025年8月4日以降に作成された組織では利用不可）。誤答の choiceNote「Winter '26 以降順次廃止」と解説は正しく、修正不要 — https://trailhead.salesforce.com/trailblazer-community/feed/0D5KX00000mlut50AA
- CI3-025: 上表のとおり。Event Monitoring のトランザクションセキュリティでレポートエクスポート（ReportEvent）をブロックできる点は従来どおり。
- PA3-029: 上表のとおり。
- PA3-030: 上表のとおり。
- PA3-012: 制御項目は「選択リスト項目（標準・カスタム）またはチェックボックス項目」。複数選択リストは従属項目にはなれるが制御項目にはなれない。数式項目・参照項目は制御項目の対象外。解説・choiceNotes は正しく修正不要 — https://developer.salesforce.com/docs/atlas.en-us.198.0.fundamentals.meta/fundamentals/adg_simple_app_adv_field_dependencies_try_it_out.htm 、https://www.salesforceben.com/field-dependencies-in-salesforce-a-step-by-step-guide

## 確認済みで修正不要とした主な事実
- CI3-014: 削除したカスタム項目は15日間「削除済み項目」から復元可能
- CI3-016: カスタムメタデータ型のレコードは変更セットで展開可能、カスタム設定のレコードはデータ扱いで展開不可
- CI3-018: Sandbox ではメールアドレスに「.invalid」が付き、メール配信は既定で「システムメールのみ」。本番のパスワードはコピーされる
- CI3-023: 個人（Individual）オブジェクトで追跡拒否・消去要求などを管理
- CI3-024: 項目のデータ分類メタデータ（データ所有者、項目の使用状況、データ機密レベル、コンプライアンス分類）
- PA3-006: 一括クイックアクションはリードのリストビューで作成・更新タイプのアクションに対応
- PA3-025: レポートフォルダの閲覧者／編集者／管理者の権限差

## 未確認・懸念点
- CI3-030: 「トピックや指示」は Agentforce Builder の用語。新しい Agentforce Builder では用語が変更されている可能性（例: トピック → サブエージェント）があるが、公式情報で確認していない。問題の正誤には影響しないため未修正。
- CI3-022: Salesforce Data Mask は製品の再編（Data Mask & Seed 等）で名称が変わっている可能性があるが未確認。正誤には影響しない。
- PA3-006: Lightning のリストビューには複数レコードの一括インライン編集もあるが、誤答は「1件ずつ値を変更する」と明記しているため誤答として成立すると判断（一括インライン編集の公式仕様は未確認）。
- PA3-020: 「かんばんで列を分けられるのは選択リスト項目」は一般に知られた仕様だが、公式ページでは未確認。
