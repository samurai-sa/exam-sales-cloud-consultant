# dataai.json / dataai2.json 検証結果（選択肢作り直し後の再検証）

確認: 59問（DA-001〜DA-034、DA2-001〜DA2-025） / 修正: 6問（選択肢修正1、choiceNotes修正4、解説修正2、重複あり） / 削除: なし / 正答変更: なし

| 問題ID | 種別 | 理由 | 根拠URL |
|---|---|---|---|
| DA-022 | 選択肢修正 | 誤答「スコアを条件にしたリード割り当てルール」は、Einstein リードスコアを割り当てルールの条件に使えるかを公式情報で確認できなかった。確認できる操作（高スコアのリードをキューに移して優先対応させる）に置き換えた。誤答である理由（スコアの理由は示されない）は変わらない | https://trailhead.salesforce.com/modules/ai_sales/units/ai_sales_leads |
| DA-004 | 解説修正 | 解説の「許可または禁止」を、選択肢と重複ルール画面の表記「許可／ブロック」にそろえた | https://trailhead.salesforce.com/content/learn/modules/sales_admin_duplicate_management/sales_admin_duplicate_management_unit_2 |
| DA2-003 | choiceNotes修正 | 「重複ルールは同じオブジェクト内の重複を検出する機能」は不正確。一致ルールは別の1オブジェクト（例: リードと取引先責任者）とも比較できる。オブジェクトの範囲には触れず、「保存時に重複を検出する機能で、親子を紐付けない」という説明に改めた | https://resources.docs.salesforce.com/224/latest/en-us/sfdc/pdf/salesforce_data_quality_duplicate_prevention.pdf |
| DA2-008 | choiceNotes修正 | Bulk API（1.0）では並列処理が既定で、ロック競合の対策はシリアルモードである。この点が伝わるように補足した | https://developer.salesforce.com/docs/atlas.en-us.api_asynch.meta/api_asynch/asynch_api_planning_guidelines.htm |
| DA2-017 | choiceNotes修正・解説修正 | Einstein 会話インサイトは Spring '26 で「会話インテリジェンス（Conversation Intelligence）」に名称変更された（機能は変わらない）。選択肢は旧名のまま残し、注記と解説に新しい名称を追記した | https://trailhead.salesforce.com/ja/content/learn/modules/einstein-conversation-insights-for-sales-quick-look/get-to-know-einstein-conversation-insights-for-sales |
| DA-030 | choiceNotes修正 | DA2-017 と同じ名称変更を、誤答（Einstein Conversation Insights）の注記に追記した | 同上 |

優先確認IDの結果（修正なし分）:
- DA-017: マルチ通貨では、1つの製品に通貨ごとの価格表エントリを持てる。また、商談に追加できるのは商談と同じ通貨のエントリだけである。誤答「円用とドル用の製品を分ける」の注記は正しい。
- DA-014: 削除から15日以内であれば、ごみ箱から元のIDのまま復元できる。データエクスポートサービスは週次・月次のエクスポートを予約できる。Salesforce のデータ復旧サービスは有償で、最後の手段という位置付けである。3日前の削除なら依頼は不要なので、誤答の注記は正しい。
- DA-028: エージェントアクションにできるフローは自動起動フロー（トリガーなし）だけである（Trailhead「Learn How to Make Agent-Ready Flows」）。レコードトリガーフロー、スケジュールトリガーフロー、Apex トリガーはアクションにできない。解説は正しい。https://trailhead.salesforce.com/content/learn/modules/agent-customization-with-flows/learn-how-to-make-agent-ready-flows
- DA-029: Agentforce Lead Nurturing（旧 SDR）は Winter '27 で Agentforce Engagement に名称変更された。前回の検証で確認した公式リリースノート（release=264）と SalesforceBen の Winter '27 記事で裏付けた。選択肢と解説はこの名称と一致している。https://www.salesforceben.com/sales-cloud-top-7-salesforce-winter-27-features/
- DA2-012: 監査項目は作成時にしか設定できず、更新では変更できない。https://help.salesforce.com/HTViewSolution?id=000171151

その他の問題は、正解、誤答、choiceNotes、解説に問題を見つけなかった。check_bias.py の結果: 構造エラー 0、要修正 0、正答が最長 19%、正答が最短 28%、長さ比 0.99。

## 未確認・懸念点
- DA-022（旧誤答）: Einstein リードスコアをリード割り当てルールの条件に使えるかは、公式情報で確認できなかった。選択肢を置き換えたため、問題には影響しない。
- DA-029 / DA-030: Agentforce Engagement の正式表記は help.salesforce.com を直接取得できず、二次情報で裏付けた。Spring '26 の release-in-a-box には「Now Engagement (formerly Lead Nurturing)」という表記もあり、表記が揺れている。
- DA2-017: 試験が旧名（Einstein Conversation Insights）で出題される可能性があるため、選択肢の名称は変更しなかった。
- DA2-021 / DA2-022: 新しい Agentforce Builder では、トピックの「分類の説明」「範囲」の項目構成が変わっている可能性がある。問題が名称そのものを問うものではないため、そのまま残した。
- DA-002: データローダの CLI による定期実行は、従来 Windows 前提の構成だった。現行バージョンの対応 OS は確認していない（誤答の判定には影響しない）。
- DA2-008: 「並列処理が既定で、ロック競合の対策はシリアルモード」は Bulk API の一般的な指針として記載した。根拠URLのページはこの検証では取得していない。
