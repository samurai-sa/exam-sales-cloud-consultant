# ai3.json / data3.json 再校閲結果（8aab22d の選択肢・注記）

確認: 55問（AI3-001〜030、DM3-001〜025）／修正: 4問（AI3-013, AI3-026, DM3-004, DM3-014）。答え・問題文・選択肢数の変更なし。

| 問題ID | 種別 | 理由 | 根拠URL |
|---|---|---|---|
| AI3-013 | 選択肢修正（2,3）・解説追記 | 2025年以降、@RestResource（Apex REST）と @AuraEnabled のメソッドは、OpenAPI ドキュメントを生成して API カタログに登録すればエージェントアクションにできる（Apex REST は TDX'25 でベータ、AuraEnabled は Winter '26 でベータ）。そのため「エージェントアクションには使えない」とした誤答2・3は、もう一つの正答として通ってしまう。誤答を「@future メソッドで戻り値を返す」（@future は void しか返せない）と「Visualforce コントローラの URL を登録する」に差し替えた。解説には Apex REST／AuraEnabled の経路を補足した。 | https://developer.salesforce.com/docs/ai/agentforce/guide/agent-apex.html / https://developer.salesforce.com/docs/ai/agentforce/guide/agent-auraenabled-generate-spec.html / https://developer.salesforce.com/blogs/2025/09/auraenabled-apex-methods-are-now-available-as-agent-actions / https://developer.salesforce.com/docs/atlas.en-us.apexcode.meta/apexcode/apex_invoking_future_methods.htm |
| AI3-026 | 選択肢修正（1） | 注記の「関連リストとして差し込めるのはファイルの情報で、PDF の本文は渡せない」は誤りだった。2025年以降、Prompt Builder ではメモ & 添付ファイルの関連リストに付いた対応形式のファイルが、テンプレート実行時にコンテキストとして渡される（マルチモーダルのファイル入力）。この選択肢は「最も適切」とまでは言えないものの、注記の根拠が崩れていた。そこで、確実に誤りと言える「PDF を Data Loader でカスタムオブジェクトに取り込む」（Data Loader は CSV 用）に差し替えた。 | https://developer.salesforce.com/blogs/2025/05/unlock-multi-modal-ai-with-file-inputs-in-prompt-builder |
| DM3-004 | 選択肢・注記・解説修正 | 公式ドキュメントで確認できたのは「トリガー、フロー、プロセス、Salesforce モバイルアプリはビッグオブジェクトで非対応」まで。入力規則が非対応かは確認できなかったため、選択肢3・注記・解説から「入力規則」を外し、「Apex トリガー／レコードトリガーフロー」の記述にした。 | https://developer.salesforce.com/docs/platform/big-object-impl-guide/guide/big-object-considerations.html |
| DM3-014 | 注記修正（3） | Marketing Cloud Connect でキャンペーンを同期して配信すること自体はできると明記し、誤りの理由は抽出条件（EC データが Sales Cloud にない）だけに絞った。アクティベーション対象としての Marketing Cloud Engagement は確認済み。 | https://trailhead.salesforce.com/content/learn/projects/quick-start-create-a-data-cloud-segment/create-and-activate-a-segment-in-data-cloud |

## 確認のみ（修正なし）の主な根拠
- AI3-011: トピックの選択には名前と分類の説明だけが使われ、範囲・指示・アクションは選択後にプロンプトへ入る（Salesforce 公式ガイド）。正答・注記とも妥当。https://www.salesforce.com/agentforce/legacy-guide/
- DM3-016: ISNULL はテキスト項目では常に FALSE を返すため、ISBLANK を使う（Salesforce の数式関数リファレンス）。注記・解説とも妥当。https://developer.salesforce.com/docs/atlas.en-us.usefulFormulaFields.meta/usefulFormulaFields/customize_functions.htm
- DM3-014: セグメントからアクティベーション対象（Marketing Cloud Engagement）への公開の手順を確認した。

## 未確認・懸念点
- **AI3-003（正答0が誤りの可能性）**: Einstein リードスコアリングのカスタム設定で選べるコンバージョンのマイルストーンは、「取引先・取引先責任者への取引開始」か「商談の作成」の2択と説明されている（ヘルプ「Enable Einstein Lead Scoring」の検索スニペットと第三者ガイド）。「SQL 項目の特定値への到達」を成功基準にできる設定は確認できなかった。項目値を成功基準にするのは Einstein 予測ビルダーの領域なので、正答0は誤りの可能性が高い。答えは変更していない。要判断。https://help.salesforce.com/s/articleView?language=en_US&id=sf.einstein_sales_setup_enable_lead_insights.htm&type=5
- 名称: 2026年4月から Agentforce の「トピック」は「サブエージェント」、Topic Selector は「Agent Router」に名称が変わった（機能は同じ）。AI3-011/014/015/016 は「トピック」表記のまま残した。AI3-010/017 の「Agentforce アシスタント」も、現行は Agentforce（Default）／Employee Agent 表記。https://developer.salesforce.com/docs/ai/agentforce/guide/ascript-patterns-topic-selector.html
- DM3-004: 誤答0の「標準レポートでの自由な集計に非対応」は、公式資料の一次記述までは確認していない（一般的な理解として妥当）。
- DM3-013〜015 と AI3-026/027 の「Data Cloud」表記（現 Data 360）はそのまま残した。解説に名称変更の注記がある問題もある。

## 追加修正（レビュー時）
| 問題ID | 種別 | 理由 | 根拠URL |
|---|---|---|---|
| AI3-003 | 問題文・正答選択肢・解説修正 | Einstein リードスコアリングのコンバージョンの節目は「取引先・取引先責任者への変換」か「商談の作成」から選ぶ方式で、任意の項目値（SQL 項目）への到達を成功基準にする設定はない。問題文を「商談まで作成されたリードを成功とみなしたい」に変え、正答を「節目として商談作成を指定する」に置き換えた（正答位置は変更なし） | https://resources.docs.salesforce.com/242/latest/en-us/sfdc/pdf/sales_einstein_implementation_guide.pdf / https://trailhead.salesforce.com/content/learn/modules/sales-cloud-einstein-rollout-strategies/start-using-sales-cloud-einstein |
