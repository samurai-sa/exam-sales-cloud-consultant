# lifecycle.json / lifecycle2.json / lifecycle3.json 再検証結果（選択肢作り直し後）

確認: 72問（lifecycle 22 / lifecycle2 25 / lifecycle3 25） / 修正: 5問（解説修正5、うち choiceNotes 4・explanation 1） / 答え変更・削除なし

| 問題ID | 種別 | 理由 | 根拠URL |
|---|---|---|---|
| SL2-010 | 解説修正（choiceNotes[1]） | 「テリトリー割り当てルールの対象は取引先（およびリード）」の「リード」が公式に確認できなかった。そのため、取引先を対象とするという確認できる記述にした（商談を対象にできない点は変えていない） | https://help.salesforce.com/s/articleView?id=sales.tm2_intro.htm&type=5 |
| SL3-011 | 解説修正（choiceNotes[0]） | 「標準の競合関連リストはカスタム項目を追加できない」は公式に確認できなかった。そこで、公式で確認できる事実に置き換えた。OpportunityCompetitor の標準項目は CompetitorName（コンボボックス＝自由入力可）、Strengths、Weaknesses で、提案価格の項目はなく、自由入力のため表記ゆれが起きる | https://developer.salesforce.com/docs/atlas.en-us.226.0.sfFieldRef.meta/sfFieldRef/salesforce_field_reference_OpportunityCompetitor.htm / https://trailhead.salesforce.com/content/learn/modules/competitor-tracking-in-salesforce/configure-the-system |
| SL3-013 | 解説修正（choiceNotes[1]） | 書き換え後の注記は「ToDo作成など…新しいレコードは作成できない」となっていた。しかし ToDo 作成もレコードの作成なので自己矛盾がある。また、承認アクションで何ができるかは新しい承認機能（フローによる承認）次第で揺らぐ。そのため、前回の校閲と同じく、要件と合わないこと（受注が契機で、承認申請は契機でない）を理由にした | https://developer.salesforce.com/docs/atlas.en-us.salesforce_approvals_cheatsheet.meta/salesforce_approvals_cheatsheet/approvals_checklist.htm |
| SL3-021 | 解説修正（choiceNotes[2]） | 「商談商品は承認プロセスの対象にできない」は公式に確認できなかった。そこで、確認できる理由に置き換えた。承認を経れば20%超の割引を認める仕組みなので入力自体は防げず、要件でも承認フローは不要とされている | https://trailhead.salesforce.com/content/learn/modules/business_process_automation/approvals |
| SL3-008 | 解説修正（explanation） | SDR エージェントの現在の名称（Agentforce SDR → Agentforce Sales Development）を補足した。正解と誤答（コーチングは Agentforce Sales Coach の役割で、商談を基にロールプレイを行う）はそのまま正しい | https://www.salesforce.com/en-us/wp-content/uploads/sites/4/documents/guides/Agentforce-for-Sales-Development-Implementation-Guide.pdf / https://trailhead.salesforce.com/content/learn/modules/agentforce-sales-agents-quick-look/discover-agentforce-sales-agents / https://www.salesforce.com/news/stories/einstein-sales-agents-announcement/ |

## 確認済みで修正不要とした主な事実（優先ID）
- SL-001 / SL-002 / SL-003: 標準の選択リスト項目は制御項目にはできるが、従属項目にはできない（フェーズ、売上予測分類、リードの状況はいずれも標準項目）。— https://help.salesforce.com/s/articleView?language=en_US&id=platform.fields_dependent_field_considerations.htm&type=5
- SL-005: 割り当てルールに一致しないリードは、リード設定の「デフォルトのリード所有者」に割り当てられる。Web-to-リードの「デフォルトのリード作成者」は作成者として表示されるユーザーで、所有者のフォールバックではない。— https://resources.docs.salesforce.com/224/latest/en-us/sfdc/pdf/salesforce_leads_cheatsheet.pdf
- SL2-012: 分割タイプに使えるのは、通貨項目（標準の通貨項目、積み上げ集計項目、カスタム通貨項目）。数式の通貨項目は使えず、数値型も対象外なので、注記は正しい。— https://help.salesforce.com/s/articleView?id=sf.teamselling_opp_splits_create_custom_splits.htm&language=en_US&type=5
- SL3-008: SDR エージェントはリードへの働きかけ・質問への回答・面談の設定を行う。ロールプレイによるコーチングは Sales Coach の機能。— 上記 URL

## 未確認・懸念点
- SL3-015: 日本語 UI 名が「大型商談アラート」か「大規模商談アラート」かを確認できなかった（英語は Big Deal Alert）。問題の正誤は名称に依存しないため、そのままにした。
- SL2-025 と SL-001 で、Sales Process の訳が「営業プロセス」と「販売プロセス」に分かれている（日本語 UI は「営業プロセス」の可能性が高い）。正誤には影響しない。
- SL3-002: 設定の日本語ラベル「取引開始済みリードの入力規則を必須にする」が UI と一字一句同じかは、前回に続き確認できなかった。
- SL3-023: Customer Community ライセンスではリード・商談にアクセスできない点は、一般的に知られた事実として残した（今回は公式 URL で再確認していない）。
- 名称の更新（Data 360 など）が必要な記述は、これら3ファイルにはなかった。
