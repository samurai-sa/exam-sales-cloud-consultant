# practical.json / practical2.json 再検証結果（8aab22d の選択肢・choiceNotes 書き換え後）

確認: 51問（practical 26 / practical2 25）/ 修正: 8問（選択肢修正1、解説・choiceNotes修正7）/ 正答変更: なし / 削除: なし

| 問題ID | 種別 | 理由 | 根拠URL |
|---|---|---|---|
| PA-006 | 選択肢修正（choices[3]・choiceNotes[3]・解説） | 誤答の「キャプチャしたメールはモバイルアプリの活動タイムラインに表示されない」は、公式の制限事項ページで事実と確認できた（"captured emails and events don't appear on the timeline"）。正答になり得てしまうため、確実に誤りの「キャプチャ対象は Salesforce から送信したメールのみで Outlook のメールは対象外」に差し替えた。解説も修正し、Summer '25 以降は Sync Email as Salesforce Activity が既定で有効になる点と、従来方式のキャプチャはモバイルに表示されない点を追記した | https://help.salesforce.com/s/articleView?id=limits_mobile_sf1_productivity.htm&language=en_US&type=5 , https://help.salesforce.com/s/articleView?id=sales.eac_email_activity.htm&language=en_US&type=5 |
| PA-007 | 解説修正（choiceNotes[0]） | 「取り込んだメールは既定では Salesforce のレコードとして保存されない」は誤り。Summer '25 以降に有効化した組織では Sync Email as Salesforce Activity が既定で有効になり、Spring '26 では既存組織にも移行の更新が配布されている。選んだメールだけを記録する要件に合わない、という理由だけにした | https://help.salesforce.com/s/articleView?id=sales.eac_email_activity.htm&language=en_US&type=5 , https://help.salesforce.com/s/articleView?language=en_US&id=release-notes.rn_sales_productivity_eac_migrate_to_sync_email_repeat.htm&release=260&type=5 |
| PA-005 | 解説修正（choiceNotes[0][3]・解説） | 標準の Salesforce モバイルアプリのオフラインキャッシュは、最近アクセスしたレコードを自動で保持する仕組み（誤答の理由は正しい）。ただし、ブリーフケースビルダーでレコードを定義してプライミングするには Salesforce Mobile App Plus などの対応アプリが必要なため、解説に追記した。ブリーフケースの条件の例を「所有者」から、公式で確認できた「現在のユーザー」に変更した。正答は変更なし | https://help.salesforce.com/s/articleView?id=sf.briefcase_builder_overview.htm&language=en_US&type=5 , https://help.salesforce.com/s/articleView?language=en_US&id=xcloud.salesforce_app_plus_offline_recommendations.htm&type=5 , https://developer.salesforce.com/docs/atlas.en-us.salesforce1appadmin.meta/salesforce1appadmin/customize_sf1_offline_view.htm , https://trailhead.salesforce.com/content/learn/modules/offline-briefcase/build-a-briefcase |
| PA-003 | 解説修正（choiceNotes[0]） | 「標準ナビゲーションではリストと詳細の間でページ遷移が発生する」は、Summer '20 以降標準ナビゲーションにも分割ビューがあるため不正確（前回の検証で直した内容に書き換えで戻っていた）。タブ追加では解決しない、という理由に変更した | https://www.salesforce.com/blog/summer-20-release-treasure-features/ |
| PA-022 | 解説修正（choiceNotes[3]） | 「売上予測は日付を指定した過去時点との比較には使えない」は言い過ぎ。売上予測ページには Forecast Changes や Historical Trends のグラフがある。商談ごとの金額・完了予定日を指定日時点と比べる用途には履歴トレンドが適する、という理由に変更した | https://trailhead.salesforce.com/content/learn/modules/sales-forecasting/track-sales-forecast-performance |
| PA2-015 | 解説修正（choiceNotes[2]） | 内容は正しい。検索レイアウトはプロファイル単位で割り当てるもので、レコードタイプ単位では割り当てられない、と根拠を明記した。コンパクトレイアウトをレコードタイプごとに割り当てられること（正答）も確認した | https://developer.salesforce.com/docs/atlas.en-us.api_meta.meta/api_meta/meta_profilesearchlayouts.htm , https://trailhead.salesforce.com/content/learn/modules/lex_customization/lex_customization_compact_layouts |
| PA2-020 | 解説修正（choiceNotes[1]） | 「別のメッセージになる」を具体的に書いた。申請中のレコードでは "This record is currently in an approval process"（ALREADY_IN_PROCESS）になり、「該当する承認プロセスが見つかりません」（NO_APPLICABLE_PROCESS）とは別のエラーになる | https://trailhead.salesforce.com/trailblazer-community/feed/0D54S00000A7qh6SAB , https://developer.salesforce.com/docs/atlas.en-us.salesforce_approvals_cheatsheet.meta/salesforce_approvals_cheatsheet/approvals_checklist.htm |

修正後の `python3 work/check_bias.py -v data/practical.json data/practical2.json` の結果は、構造エラー 0、要修正 0。正答が最長 15%、正答が最短 34%、長さ比 0.97。

## 確認済みで修正不要とした主な事実
- PA2-019: 代理承認は、ユーザーレコードの代理承認者と、承認ステップの「承認者の代理承認者もこの要求を承認できる」の組み合わせで設定する。申請済みの承認待ちは、プロセスを変更しても自動では移らない（移すには再割り当てや承認申請の一括移送が必要）。
- PA2-007: 動的ダッシュボードの上限は EE 5、UE/PE 10、DE 3（公式チートシート）。https://resources.docs.salesforce.com/210/latest/en-us/sfdc/pdf/salesforce_dynamic_dashboards_cheatsheet.pdf
- PA2-009: ダッシュボードフィルタの値は1フィルタあたり最大50（公式チートシート）。https://resources.docs.salesforce.com/206/latest/en-us/sfdc/pdf/salesforce_dashboard_filters_cheatsheet.pdf

## 未確認・懸念点
- PA2-019: 承認ステップで代理承認者による承認を許可しなかったのに、代理承認者が承認できたという報告がコミュニティにある（https://trailhead.salesforce.com/ko/trailblazer-community/feed/0D54V00007akTvWSAU 、原因は不明）。公式の設定手順どおりの正答は変更していないが、解説の「どちらかが欠けると副部長は承認できません」が常に成り立つかは確認できていない。また、API 68.0 で ApprovalDelegation オブジェクト（フロー承認向けと思われる）が追加されている。
- PA2-019: 「申請済みの承認待ちは副部長に移らない」は、公式ヘルプでは直接確認できていない。承認申請の一括移送や再割り当てアクションが存在することから推定した。
- PA2-020: 「申請者が許可されていない場合も同じエラーになる」はコミュニティの情報のみ。公式ヘルプは取得できなかった。
- PA-006: Sync Email as Salesforce Activity で活動として保存されたメールがモバイルアプリのタイムラインに表示されるかは確認できていない（公式の制限事項ページは「キャプチャしたメールは表示されない」とだけ書いている）。差し替えた誤答はこの点に依存しない。
- PA-005: 標準の Salesforce モバイルアプリだけでブリーフケースのプライミングが使えるのか、Mobile App Plus が必須なのかは、公式の対応アプリ一覧（"Mobile Apps Compatible with Briefcases"）を取得できず確定できなかった。解説は「Mobile App Plus などの対応アプリ・ライセンスが必要」という表現にとどめた。
- PA2-005: 条件付き書式がサマリー・マトリックス形式のみで使える点は、二次情報としか一致していない（前回から継続）。
- 名称: 「Einstein 活動キャプチャ」「Sales Engagement」は、2026年時点でも製品ヘルプ上は同じ名前で使われている。PA-007 の誤答に出てくる Lightning Sync は、Winter '21 から新規の提供が終わっている（選択肢が誤りであることに変わりはないため、そのまま残した）。
