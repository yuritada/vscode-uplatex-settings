# 関連研究調査報告：自然選択のみによる機能的コミュニケーションの創発（確認日 2026-12-29）

## 0. 結論

主軸の36件と補足1件は、書誌の大半と本文または要旨を開いて確認しました。2件は書誌のみ確認です。未確認の項目は第4節にまとめました。

**次の主張は、単独では新規性になりません。先行例があります。**

| 論点 | 先行研究の有無 | 根拠となる文献 |
|---|---|---|
| (a) 通信への明示的報酬なしの進化 | **多数あり** | Werner & Dyer、Ackley & Littman、Cangelosi & Parisi、Reggia+、Floreano+、Buzing+、Grouchy+、Witkowski & Ikegami、Bernard+ 2023、JaxLife |
| (b) 餌への呼び寄せ・協調採餌・狩猟の信号 | **あり** | 餌の信号はReggia+とTorney+。協力が必要な資源への呼び寄せは**Buzing+**。捕食者チームの通信はRawal+、Jim & Giles |
| (c) 発信者の利益・血縁選択の必要性 | **中心的論点として研究済み** | Ackley & Littman、Oliphant、Noble、Floreano+、Mitri+ 2009/2011、Reggia+、Torney+ |
| (d) スクランブル・シャッフル対照 | **深層RLではあり** | Lowe+、Kajić+。進化系で確認できたのは、遮断・消音・固定値・ランダム発光・盲目化のみ |
| (e) 世代交代型GAでない出生・死亡の集団 | **あり** | Werner & Dyer、Reggia+、Buzing+、Grouchy+、Witkowski & Ikegami、JaxLife |

**最も近い先行研究はBuzing, Eiben & Schut (2005) です。必ず引用し、正面から比較してください。**
- 1個体では食べられない大きな資源を2個体以上で等分します。著者自身が「獲物を分け合う狩猟」に例えています。
- 飢餓死と交配による集団で、「話す」「聞く」遺伝子が進化します。
- 通信がなければ、協力が必要な条件で集団は絶滅します。
- ただし、メッセージの内容（位置と量）、受信後の行動規則、「助けが必要なときに発信する」条件は設計者が固定しています。進化するのは話す確率と聞く確率だけです。

**差分として主張できる候補は「組合せ」です。** 今回の範囲では、次の3つを同時に満たす研究は見つかりませんでした。網羅的調査ではないので、「世界初」とは書かず「我々の調べた範囲では」と限定してください。
1. ニューラルネットの発声と応答が、ともに意味の事前定義なしに進化する。
2. 出生・死亡が連続する集団で、大きな獲物の協調狩猟への呼び寄せとして機能する。
3. 信号の統計量を保ち対応だけを壊すシャッフルで、協調攻撃と人口への因果効果を測る。

**執筆時の注意**
- 「自然選択のみ」には限定が要ります。カリキュラムや環境パラメータを人が設計しているためです。個体の補充や救済があれば、それも明記が必要です。
- シャッフルは「情報の欠如」に加えて「誤誘導」の害も含み得ます。Mitri+ 2011では、血縁度0の信号は盲目条件より成績が低くなりました。**消音とシャッフルの両方**を示すと解釈が明確になります。
- 発信者利益の必要性は普遍命題として書けません。Ackley & LittmanとOliphantは、発信者に直接の利益がなくても血縁選択で通信が進化する例を示しています。自系で空間構造や血縁の寄与を分離していなければ、限界に書くべきです。

## 1. 文献別の記録

**読んだ範囲の記号**
- **[全]**：主要部分を通読。
- **[抜]**：全文を取得し、要旨と該当箇所のみ読んだ。
- **[要]**：要旨のみ。

DOIはCrossrefで確認しました（例外は明記）。

### 1-A. 出生・死亡型の集団、または最も近い設定

**1. Werner, G. M.; Dyer, M. G. "Evolution of Communication in Artificial Organisms."** Artificial Life II, pp. 659–687。DOIは見つからず。
- URL：https://langev.com/pdf/werner92evolutionOf.pdf （スキャン画像）。[抜] pp. 662–667。
- 結果：
  - 雌は雄を見て音を出し、盲目の雄は音だけを聞く。再帰型ネットが進化する（pp. 662–663）。
  - 出会うと交配し、子2体が無作為に選ばれた既存2体と置き換わる。著者は世代が重複する非同期GA（XGA）と呼ぶ（p. 663）。
  - 音を雄の入力に渡さない対照がある（p. 665）。
- 本研究との差：配偶者探索で、双方に利益がある。環境は通信が有利になるよう設計されている。
- 注意：年はlangevとPDF名が1992、他文献の引用は1991。出版社ページは未確認。

**2. Ackley, D. H.; Littman, M. L. "Altruism in the Evolution of Communication."** Artificial Life IV, MIT Press, 1994. DOI: 10.7551/mitpress/1428.003.0008。
- URL：https://langev.com/pdf/ackley94altruismIn.pdf 。[抜] pp. 40–43, 47。
- 結果：
  - 話者に具体的利益がなくても通信が進化する。通信範囲と繁殖範囲の部分的一致による血縁選択で説明される（要旨 p. 40、§4 p. 47）。
  - 信号を悪用する「情報寄生者」も現れる（要旨）。
  - 個体は32ユニットのネット、総数131,072（pp. 42–43）。反復は1〜2回と著者が断っている（p. 43）。
- 本研究との差：餌と捕食者に対する行動得点の順位で親を選ぶ。食料収支による生死ではない。
- **ページの不一致**：Crossrefは33–41だが、PDFの印字は41〜43、47。**40–48が妥当**。

**3. Reggia, J. A.; Schulz, R.; Wilkinson, G. S.; Uriagereka, J. "Conditions Enabling the Evolution of Inter-Agent Signaling in an Artificial World."** Artificial Life 7(1):3–32, 2001. DOI: 10.1162/106454601300328007。
- URL：https://langev.com/pdf/reggia01conditionsEnabling.pdf 。[全] pp. 3–31（一部は表示欠落）。
- 結果：
  - 餌の信号は、餌場が少なく見つけにくく、1か所の量が多いときに最も進化する。小さい餌場では競争を招き抑制される（pp. 20–24, 28）。
  - トーナメントサイズ2では明示的適応度が選択に効かず、生存だけで決まる（pp. 9, 15）。
  - 親子の空間的近接は低密度でも信号を促進する。血縁選択と空間分離の効果は分離できていない（pp. 13, 27）。
- 本研究との差：
  - ゲノムは2ビットで、送受信が1遺伝子に結合し行動は固定規則。黙って聞くだけの個体は存在できない（pp. 8, 28）。
  - 協調狩猟はなく、人口はほぼ一定に保たれる。

**4. Buzing, P. C.; Eiben, A. E.; Schut, M. C. "Emerging communication and cooperation in evolving agent societies."** JASSS 8(1), 2, 2005。DOIは見つからず。
- URL：https://www.jasss.org/8/1/2.html 。[全]
- 結果：
  - 単独で食べられる量の上限CTで協力圧を操作する（§1.2, 3.7）。
  - 通信なしではCT=4の集団だけが存続し、通信ありでは5条件中4条件で存続する（§5.2–5.8）。
  - 協力圧が高いほど話す傾向が上がり、聞く傾向のほうが先に進化する（§5.6–5.10）。
- 本研究との差：
  - メッセージ内容と応答は組込み。通信コストはなく、発話は意図的でないと著者が明記（§1.7）。
  - 対照は通信の停止で、その条件では集団は進化しない（§5.2）。シャッフルはない。

**5. Grouchy, P.; D'Eleuterio, G. M. T.; Christiansen, M. H.; Lipson, H. "On The Evolutionary Origin of Symbolic Communication."** Scientific Reports 6:34615, 2016. DOI: 10.1038/srep34615。
- URL：https://papers.creativemachineslab.com/2016%20-%20On%20The%20Evolutionary%20Origin%20of%20Symbolic%20Communication.pdf 。[全] pp. 1–7前半。
- 結果：
  - 目的関数も離散世代もない。近接で繁殖し、出生ごとに1体が無作為に死ぬ（p. 2）。
  - 100試行中99で指標的通信、うち9で記号的通信が進化した（p. 5, 表1）。
  - 受信を0に固定した対照10試行では繁殖率が大幅に低い（表1）。
- 本研究との差：配偶者探索で利害対立がない（p. 2）。制御器は進化する数式で、ニューラルネットではない。

**6. Witkowski, O.; Ikegami, T. "Emergence of Swarming Behavior: Foraging Agents Evolve Collective Motion Based on Signaling."** PLOS ONE 11(4):e0152756, 2016. DOI: 10.1371/journal.pone.0152756。
- URL：https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0152756 。[抜] pp. 1–9。
- 結果：
  - エネルギーが閾値に達すると複製し、尽きると除去される。再帰型ネットと信号コストを持つ（pp. 3, 5–7）。
  - 見えない資源を探すうちに信号による群れが進化する。信号を切ると群れは崩れる（pp. 4, 9）。
- 本研究との差：3次元で、協調狩猟も獲物の分配もない。人口はコスト調整で150〜250に誘導される（p. 7）。対照は消音。

**7. Lu, C.; Beukman, M.; Matthews, M.; Foerster, J. "JaxLife: An Open-Ended Agentic Simulator."** The 2024 Conference on Artificial Life. DOI: 10.1162/isal_a_00770（ページは未取得）。
- URL：https://arxiv.org/pdf/2409.00853 。[抜] pp. 1–7。
- 結果：
  - エネルギーを得た個体が重みを変異させて無性繁殖する（p. 3）。
  - 通信の証拠は、行動がメッセージ入力に敏感になる指標（saliency）の上昇（pp. 5–6）。256個体ではほぼ0のまま（p. 7）。
- 本研究との差：通信の機能や適応度への効果を示す介入は、読んだ範囲にない。

### 1-B. 発信者の利益・血縁・利害対立

**8. Oliphant, M. "The dilemma of Saussurean communication."** Biosystems 37(1–2):31–38, 1996. DOI: 10.1016/0303-2647(95)01543-4。
- URL：https://langev.com/pdf/oliphant96theDilemma.pdf 。[抜] 要旨、§1–3.1、§3.2冒頭。
- 結果：選択圧が受信側だけにかかると通信は進化しない。反復相互作用と履歴依存の応答、または空間構造による血縁選択があれば進化する（要旨）。
- 本研究との差：身体や環境のない1ビットの抽象ゲーム。「呼ぶ個体の得」の理論的基準になる。

**9. Noble, J. "Cooperation, Conflict and the Evolution of Communication."** Adaptive Behavior 7(3–4):349–369, 1999. DOI: 10.1177/105971239900700308。
- URL：https://eprints.whiterose.ac.uk/id/eprint/1257/1/noblej3.pdf 。[抜] 要旨、著者版pp. 20–21。
- 結果：信号は双方の利益になる場合にのみ進化する（要旨）。共通利益があっても、常に肯定的に応答する非効率な安定状態に陥り得る（§5, p. 21）。
- 本研究との差：抽象ゲーム。後半の指摘は「無差別に呼ぶ・応じる」均衡の議論に使える。

**10. Di Paolo, E. A. "An Investigation into the Evolution of Communication."** Adaptive Behavior 6(2):285–324, 1997. DOI: 10.1177/105971239700600204。
- URL：https://api.openalex.org/works/doi:10.1177/105971239700600204 。[要]
- 結果：個体に費用があっても、空間構造により行動の協調が進化する。血縁選択を必要としない説明が示される（要旨）。
- 本研究との差：相互作用ゲーム。空間構造の効果と血縁選択を同一視しない根拠になる。

**11. Floreano, D.; Mitri, S.; Magnenat, S.; Keller, L. "Evolutionary Conditions for the Emergence of Communication in Robots."** Current Biology 17(6):514–519, 2007. DOI: 10.1016/j.cub.2007.01.058。
- URL：Europe PMCの要旨と、同論文に基づくMitri博士論文第2章（https://wp.unil.ch/mitrilab/files/2015/04/mitri_thesis.pdf ）。[要]＋学位論文 pp. 11–25。**雑誌版本文は未読**。
- 結果：
  - 血縁度（0/1）×選択水準（個体/群）の4条件、各20反復（学位論文 p. 16）。
  - 発光不能の対照と比べ、3条件で成績が向上した。低血縁・個体選択のみ4.7%低下し、餌から離れた場所での発光が進化した（同 pp. 20–24）。
- 本研究との差：500世代のGAで、適応度は餌と毒の得点。協力が必須の獲物はない。

**12. Mitri, S.; Floreano, D.; Keller, L. "The evolution of information suppression in communicating robots with conflicting interests."** PNAS 106(37):15786–15790, 2009. DOI: 10.1073/pnas.0903152106。
- URL：https://pmc.ncbi.nlm.nih.gov/articles/PMC2747196/ 。[抜] 要旨、Results and Discussion。
- 結果：ランダムな発光でも、個体が餌に集まるため位置情報を漏らす。個体選択で血縁構造がないと餌の近くでの発光が減り、情報量も下がる（Results）。
- 本研究との差：GAによる採餌。**ランダム発光条件は、進化系でシャッフル対照に近い例**。ただし進化過程全体の比較条件で、進化後の信号への介入ではない。

**13. Mitri, S.; Floreano, D.; Keller, L. "Relatedness influences signal reliability in evolving robots."** Proc. R. Soc. B 278(1704):378–383. DOI: 10.1098/rspb.2010.1407。
- URL：https://pmc.ncbi.nlm.nih.gov/articles/PMC3013414/ 。[抜] 要旨、方法、図2周辺。
- 結果：
  - 血縁度が高いほど信号の信頼性と成績が高い。発信頻度は信頼性の指標にならない（要旨）。
  - 血縁度0では、光を見えなくした対照より信頼性も成績も低い（Results）。
- 本研究との差：血縁度を操作したGA。発声量だけで通信を判定すべきでない根拠になる。
- 注意：Crossrefの年は2010（オンライン先行）。巻号に対応する年は2011とした。

**14. Wischmann, S.; Floreano, D.; Keller, L. "Historical contingency affects signaling strategies and competitive abilities in evolving populations of simulated robots."** PNAS 109(3):864–868, 2012. DOI: 10.1073/pnas.1104267109。
- URL：https://pmc.ncbi.nlm.nih.gov/articles/PMC3271901/ 。[抜] 要旨、Results。
- 結果：
  - 同一条件の20集団が、1信号型11と2信号型9に分かれた（Results, 図3）。
  - 複雑な型は効率で劣るが、集団間競争では勝つ（要旨）。特定色の発光を阻止した比較もある（図3）。
- 本研究との差：同一ゲノム20体の群を使うGA。系統ごとの差の議論に使える。

**15. Torney, C. J.; Berdahl, A.; Couzin, I. D. "Signalling and the Evolution of Cooperative Foraging in Dynamic Environments."** PLoS Computational Biology 7(9):e1002194, 2011. DOI: 10.1371/journal.pcbi.1002194。
- URL：https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1002194 。[抜] pp. 1–6。
- 結果：
  - 費用があっても、餌への呼び寄せは特定の環境で進化的に安定する（要旨）。
  - 周囲の同種密度が上がり、発信者自身が後で他者の信号から利益を得る（p. 5）。
- 本研究との差：行動は固定規則で2戦略のみ、ルーレット選択（pp. 3–4）。発信者利益の仕組みとして重要。

**16. Nowak, M. A.; Krakauer, D. C. "The evolution of language."** PNAS 96(14):8028–8033, 1999. DOI: 10.1073/pnas.96.14.8028。
- URL：https://pmc.ncbi.nlm.nih.gov/articles/PMC22182/ 。[抜] 要旨、モデル、考察の一部。
- 結果：話し手と聞き手の双方が報酬を得ると仮定する。聞き手だけが得をするなら、言語の進化には協力が必要と述べる。知覚誤りは対象数を制限する。
- 本研究との差：通信の成功自体が利得になるモデル。

### 1-C. ニューラルネット・ロボットの進化と協調狩猟

**17. MacLennan, B. J.; Burghardt, G. M. "Synthetic Ethology and the Evolution of Cooperative Communication."** Adaptive Behavior 2(2):161–188, 1993. DOI: 10.1177/105971239300200203。
- URL：https://web.eecs.utk.edu/~bmaclenn/papers/SEECC.pdf （投稿時原稿）。[抜] 要旨、原稿 pp. 5–14。
- 結果：通信を許すと適応度の上昇が約26倍速い（要旨）。協力が成立すると送受信の双方に1点を与える（原稿 p. 13）。
- 本研究との差：**通信の成功に直接報酬を与える**対照的な例。空間がなく、個体数は一定。

**18. Cangelosi, A.; Parisi, D. "The Emergence of a 'Language' in an Evolving Population of Neural Networks."** Connection Science 10(2):83–97, 1998. DOI: 10.1080/095400998116512。
- URL：https://langev.com/pdf/cangelosi98theEmergence.pdf （著者版）。[抜]
- 結果：
  - キノコの信号は直接の進化圧なしに、知覚的分類能力の副産物として進化する（要旨）。
  - 言語なしの集団より平均エネルギーが高い（§3）。
- 本研究との差：エネルギー上位20体が5子ずつ残す1000世代のGA（§2）。発信者は無作為に配置される。

**19. Quinn, M. "Evolving Communication without Dedicated Communication Channels."** ECAL 2001 (Advances in Artificial Life, LNCS), pp. 357–366. DOI: 10.1007/3-540-44811-X_38。
- URL：https://langev.com/pdf/quinn01evolvingCommunication.pdf 。[抜] pp. 357–365。
- 結果：専用通信路なしで、近接センサと移動から役割分担の信号が進化する。30試行中27で成功（p. 361）。非通信的な行動が起源になる（pp. 364–365）。
- 本研究との差：ペアが同じ得点を受け取り利害対立がない（p. 360）。

**20. Rawal, A.; Rajagopalan, P.; Miikkulainen, R.; Holekamp, K. "Evolution of a Communication Code in Cooperative Tasks."** Artificial Life 13, pp. 243–250, 2012. DOI: 10.7551/978-0-262-31050-5-ch033。
- URL：https://nn.cs.utexas.edu/downloads/papers/rawal.alife12.pdf 。[抜]
- 結果：実数値メッセージを交換する捕食者チームが獲物捕獲の通信符号を進化させる（要旨、実験1）。共通符号は役割交換などの工夫で促される（p. 246）。
- 本研究との差：**獲物の報酬はチームで等分**（p. 245）。固定チームの協調的共進化で、生死はない。

**21. Jim, K.-C.; Giles, C. L. "Talking Helps: Evolving Communicating Agents for the Predator-Prey Pursuit Problem."** Artificial Life 6(3):237–254, 2000. DOI: 10.1162/106454600568861。
- URL：https://faculty.ist.psu.edu/giles/publications/predprey.pdf 。[抜] 要旨、設定、GAの節。
- 結果：掲示板型の通信言語を進化させると捕食者の成績が上がり、言語サイズを増やすとさらに上がる（要旨）。
- 本研究との差：捕獲課題の成績を適応度とするGA。工学的最適化が目的。

**22. Bernard, A.; André, J.-B.; Bredeche, N. "To Cooperate or Not to Cooperate: Why Behavioural Mechanisms Matter."** PLOS Computational Biology 12(5):e1004886, 2016. DOI: 10.1371/journal.pcbi.1004886。
- URL：https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1004886 。[抜]
- 結果：協調狩猟への移行は難しい。血縁ありで20%、なしで3%の試行でしか進化しない（要旨）。協調行動の複雑さが適応度の谷を作る（要旨）。
- 本研究との差：専用の信号出力はない（出力は2つ, 表2）。**段階的カリキュラムと進化的到達可能性の動機付けに最適**。

**23. Bernard, A.; Wischmann, S.; Floreano, D.; Keller, L. "The evolution of behavioral cues and signaling in displaced communication."** PLOS Computational Biology 19(3):e1010487, 2023. DOI: 10.1371/journal.pcbi.1010487。
- URL：https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1010487 。[抜] pp. 1–9。
- 結果：
  - 信号の振幅ではなく、開始の遅れと持続時間が使われる。後者のほうが効率は低いが、早く進化する（pp. 7–9）。
  - 受信値を0に固定した対照（p. 3）と、時間情報を壊す介入（図5, p. 7）がある。
- 本研究との差：送受信ペアのGAで、受信者の採餌成績をペアの評価に使う。**介入実験の設計として近い**。

**24. Wagner, K. "Cooperative Strategies and the Evolution of Communication."** Artificial Life 6(2):149–179, 2000. DOI: 10.1162/106454600568384。
- URL：https://api.openalex.org/works/doi:10.1162/106454600568384 。[要]
- 結果：協力の戦略は通信だけではない。個体密度が高い、または資源が乏しい場合を除き信号戦略が進化する（要旨）。
- 本研究との差：MacLennan & Burghardtの空間拡張。

**25. Wagner, K.; Reggia, J. A.; Uriagereka, J.; Wilkinson, G. S. "Progress in the Simulation of Emergent Communication and Language."** Adaptive Behavior 11(1):37–69, 2003. DOI: 10.1177/10597123030111003。
- URL：https://science.umd.edu/faculty/wilkinson/Wagneretal03.pdf 。[抜] pp. 37–50の該当箇所。
- 結果：聞き手だけが得をする場合は空間制約が必要と整理する（p. 44）。餌・警戒・呼び寄せ信号の研究を表3にまとめる（p. 49）。
- 本研究との差：総説。

### 1-D. 深層強化学習と測定法

以下はすべて勾配学習で、出生・死亡による選択はありません。

**26. Foerster, J. N.; Assael, Y. M.; de Freitas, N.; Whiteson, S. "Learning to Communicate with Deep Multi-Agent Reinforcement Learning."** NeurIPS 29, 2016。（公式ページの第2著者表記はIoannis Alexandros Assael）
- URL：https://proceedings.neurips.cc/paper/2016/hash/c7635bfd99248a2cdef8249ef7bfbef4-Abstract.html ／ arXiv:1605.06676。[抜]
- 結果：RIALとDIALを提案し、後者は通信路を通して誤差を逆伝播する（要旨）。完全協力で報酬を共有する（§4）。
- 差：共有報酬と集中学習。本研究の対極。

**27. Sukhbaatar, S.; Szlam, A.; Fergus, R. "Learning Multiagent Communication with Backpropagation."** NeurIPS 29, 2016。
- URL：https://proceedings.neurips.cc/paper/2016/hash/55b1927fdafef39c48e5b73b5d61ea60-Abstract.html ／ arXiv:1605.07736。[抜]
- 結果：連続値通信のCommNetが、通信なしより成績を上げる（要旨）。各個体は貢献と無関係に同じ報酬Rを得る（p. 1）。
- 差：微分可能な通信。

**28. Lazaridou, A.; Peysakhovich, A.; Baroni, M. "Multi-Agent Cooperation and the Emergence of (Natural) Language."** arXiv:1612.07182, 2017。
- URL：https://arxiv.org/pdf/1612.07182 。[抜]
- 結果：画像の参照ゲームで送信者と受信者が記号体系を学ぶ（要旨）。正解なら双方が1点を得る（§2）。
- 差：通信の成功が報酬そのもの。
- 注意：PDFの表記は「Under review at ICLR 2017」。採録は公式ページで未確認。

**29. Mordatch, I.; Abbeel, P. "Emergence of Grounded Compositional Language in Multi-Agent Populations."** AAAI 32(1), 2018. DOI: 10.1609/aaai.v32i1.11492。
- URL：https://aaai.org/papers/11492-emergence-of-grounded-compositional-language-in-multi-agent-populations/ ／ arXiv:1703.04908。[抜]
- 結果：2次元環境で構成的な記号列が現れ、通信不能時は指差しなどが現れる（要旨）。他者の目標予測に補助報酬を与え、明瞭な発話を促す（p. 5）。
- 差：共有報酬と補助報酬。

**30. Havrylov, S.; Titov, I. "Emergence of Language with Multi-agent Games: Learning to Communicate with Sequences of Symbols."** NeurIPS 30, 2017。
- URL：https://proceedings.neurips.cc/paper/2017/hash/70222949cc0db89ab32c9969754d4758-Abstract.html ／ arXiv:1705.11192。[抜]
- 結果：記号列による参照ゲームで、Gumbel-softmaxは強化学習より速く収束する（要旨）。
- 差：通信の成功を直接最適化する。

**31. Cao, K.; Lazaridou, A.; Lanctot, M.; Leibo, J. Z.; Tuyls, K.; Clark, S. "Emergent Communication through Negotiation."** ICLR 2018（PDFの記載による）。
- URL：https://arxiv.org/pdf/1804.03980 。[抜]
- 結果：利己的な個体は意味の定まらない通信路を有効に使えず、向社会的な個体は使える（要旨）。通信路を閉じる際は固定のダミー記号に置き換える（p. 3）。
- 差：利己性と通信の関係を学習で扱う。

**32. Eccles, T.; Bachrach, Y.; Lever, G.; Lazaridou, A.; Graepel, T. "Biases for Emergent Communication in Multi-agent Reinforcement Learning."** NeurIPS 32, 2019。
- URL：https://proceedings.neurips.cc/paper/2019/hash/fe5e7cb609bdbe6d62449d61849c38b0-Abstract.html ／ arXiv:1912.05676。[抜]
- 結果：positive signalling/listeningを促す補助損失で、困難な同時探索を緩和する（要旨、pp. 2–3）。
- 差：通信を直接誘導する。本研究はこの誘導を使わない点を対比できる。

**33. Jaques, N.; Lazaridou, A.; Hughes, E.; Gulcehre, C.; Ortega, P. A.; Strouse, D.; Leibo, J. Z.; de Freitas, N. "Social Influence as Intrinsic Motivation for Multi-Agent Deep Reinforcement Learning."** ICML 2019, PMLR 97:3040–3049。
- URL：https://proceedings.mlr.press/v97/jaques19a.html 。[抜] 要旨、pp. 1–2。
- 結果：他者の行動への因果的影響を反実仮想で評価して報酬とし、協調と通信を高める（要旨）。
- 差：影響そのものを報酬化する。本研究では因果的影響は測定対象。

**34. Lowe, R.; Foerster, J.; Boureau, Y.-L.; Pineau, J.; Dauphin, Y. "On the Pitfalls of Measuring Emergent Communication."** AAMAS 2019（pp. 693–701は二次情報）。
- URL：https://arxiv.org/pdf/1903.05168 。[抜] §1, 3, 5, 付録表。
- 結果：
  - 信号が発信者の観測や行動と関係する**positive signaling**と、受信者の行動を変える**positive listening**を区別する（§3.1）。
  - メッセージを**ランダムなものに置き換えて**も前者の指標は残る。前者だけでは通信の証拠にならない（§5.1, 表2）。
  - 因果的影響の指標CICを提案する（§1, 3.3）。
- 差：行列ゲームの深層RL。シャッフル対照の方法論的根拠になる。

**35. Lazaridou, A.; Baroni, M. "Emergent Multi-Agent Communication in the Deep Learning Era."** arXiv:2006.02419, 2020。
- URL：https://arxiv.org/pdf/2006.02419 。[抜] 要旨、§3.1。
- 結果：通信路を除いて成績が落ちても、通信の証明としては弱い。通信路の容量が学習を助けただけの可能性がある（p. 10）。
- 差：総説。評価方法の引用に使える。

**36. Noukhovitch, M.; LaCroix, T.; Lazaridou, A.; Courville, A. "Emergent Communication under Competition."** AAMAS 2021（pp. 974–982は二次情報）。
- URL：https://arxiv.org/pdf/2101.10276 。[抜]
- 結果：通信は協力の程度に比例し、部分的競争下でも生じる。扱った交渉ゲームでは双方が利益を得ることが必要（要旨）。通信と操作を区別する（同）。
- 差：学習系。発信者利益の議論をつなげられる。

**補足. Kajić, I.; Aygün, E.; Precup, D. "Learning to cooperate: Emergent communication in multi-agent navigation."** arXiv:2004.01097, 2020。
- URL：https://arxiv.org/pdf/2004.01097 。[抜]
- 結果：学習後に1送信者のメッセージをランダム化すると、成績が28〜88%低下する（p. 6）。
- 差：**学習後の信号への介入として、本研究のシャッフルに最も近い手続き**。ただし協力課題の強化学習。

### 1-E. 書誌のみ確認（本文未読）

| 文献 | 確認できたこと |
|---|---|
| Marocco, D.; Nolfi, S. "Origins of Communication in Evolving Robots." From Animals to Animats 9 (LNCS), pp. 789–803, 2006. DOI: 10.1007/11840541_65 | Crossref書誌。要旨はlangev.com上の転載のみ。集団航行課題で信号が進化し、意味は既得の行動能力にも基づく |
| de Greeff, J.; Nolfi, S. "Evolution of Implicit and Explicit Communication in Mobile Robots." pp. 179–214. DOI: 10.1007/978-3-642-01250-1_11 | Crossref書誌（2009年11月、書籍本体は2010）。要旨の冒頭のみ |

## 2. 論点(a)〜(e)の詳細

**(a) 明示的報酬なし**は3段階に分けて書くと正確です。
1. 通信の成功が利得になる：MacLennan & Burghardt、Oliphantのシミュレーション1、Nowak & Krakauer、参照ゲーム系。
2. 課題成績のみが適応度になる：Floreano+、Cangelosi & Parisi、Quinn、Rawal+など。
3. 適応度関数がなく生死と繁殖のみ：Werner & Dyer、Grouchy+、Buzing+、Witkowski & Ikegami、JaxLife。Reggia+のサイズ2条件もほぼ該当。

本研究は3番目に位置付けられますが、最初の例ではありません。

**(b) 呼び寄せ**
- 餌の信号はReggia+とTorney+、協力必須の資源はBuzing+、狩猟チームはRawal+が扱っています。
- 見つからなかったのは、非共有報酬と生死のある集団で、狩猟への呼び寄せの送受信を両方ともネットが獲得する例です。

**(c) 発信者利益と血縁**
- 発信者利益または共通利益が必要とする側：Noble、Noukhovitch+（交渉ゲーム）。
- 血縁・空間・群選択で代替できるとする側：Ackley & Littman、Oliphant、Floreano+。Di Paoloは血縁選択なしの空間効果。
- 呼ぶ個体自身の利益の仕組み：Torney+（後で他者の信号から得る）。
- 本研究の肉の分配条件は、発信者の直接利益を操作する実験として位置付けられます。

**(d) 対照の種類**

| 種類 | 例 |
|---|---|
| 送信不能・消音 | Floreano+、Witkowski & Ikegami |
| 受信の遮断・固定値 | Werner & Dyer、Grouchy+、Bernard+ 2023、Mitri+ 2011（盲目） |
| ランダム発信 | Mitri+ 2009 |
| 時間情報の破壊 | Bernard+ 2023 |
| 受信メッセージのランダム置換 | Lowe+（学習時）、Kajić+（学習後） |

取得した進化系の本文を「scrambl/shuffl/permut」で検索しましたが、信号のシャッフル対照は見つかりませんでした。スキャン画像のAckley & LittmanとWerner & Dyer、文字化けしたOliphantとNobleは検索できていません。

**(e) 出生・死亡**
- 人口規模への通信の効果を示した先行例はBuzing+です。本研究の「シャッフルで人口が減る」結果は、これと直接比較してください。

## 3. 関連研究節の構成案

1. **進化による通信の創発**：Werner & Dyer → MacLennan & Burghardt → Cangelosi & Parisi → Quinn → Floreano+。
2. **発信者の利益と血縁**：Ackley & Littman、Oliphant、Noble、Mitri+、Torney+。
3. **呼び寄せ・協調狩猟と開放的な集団**：Reggia+、Buzing+、Rawal+、Bernard+ 2016、Grouchy+、Witkowski & Ikegami、JaxLife。
4. **深層RLの創発通信と測定法**：Foerster+、Lazaridou+、Cao+、Lowe+、Kajić+。
5. **本研究の位置付け**：第0節の組合せとして限定的に述べる。

## 4. UNVERIFIED・要確認

- **Werner & Dyerの刊行年**（1991／1992）と、編者・出版社。
- **Ackley & Littmanのページ**：Crossrefは33–41、印字は40–48。
- **AAMASのページ**（Lowe 693–701、Noukhovitch 974–982）：検索結果とURL番号によるもので、公式ページは開けず。
- **Mordatch & Abbeelのページ**（1495–1502）：二次情報のみ。BibTeXでは省略。
- **ICLRの採録情報**：OpenReviewは自動アクセス拒否。
- **Floreano+ 2007の雑誌版本文**：学位論文版の数値が雑誌版と一致するかは未照合。
- **本文も要旨も未読（Crossref書誌のみ）**：
  - Burtsev & Turchin "Evolution of cooperative strategies from first principles", Nature 440:1041–1044, 2006, DOI 10.1038/nature04470。
  - Számadó "Pre-Hunt Communication Provides Context for the Evolution of Early Human Language", Biological Theory 5(4):366–382, 2010, DOI 10.1162/biot_a_00064。
  - 後者は狩猟と通信の動機付けに有用そうです。内容を引用する前に本文確認が必要です。
- **arXiv:2005.11580**（Evolution of Cooperative Hunting in Artificial Multi-layered Societies）は、arXivで**取り下げ**と表示されました。引用しないでください。
- **最近のプレプリント**：Montes-Gonzalez "The value of information and the emergence of communication in evolved e-puck robots"（arXiv:2610.13118）。適応度は餌上の時間のみで、餌の方位を与えると信号が消えると報告しています（要旨のみ確認、査読状況は不明）。

## 5. BibTeX

```bibtex
@incollection{werner1992evolution, author={Werner, Gregory M. and Dyer, Michael G.}, title={Evolution of Communication in Artificial Organisms}, booktitle={Artificial Life II}, pages={659--687}, year={1992}, note={Often cited as 1991; year to be confirmed}}
@incollection{ackley1994altruism, author={Ackley, David H. and Littman, Michael L.}, title={Altruism in the Evolution of Communication}, booktitle={Artificial Life IV}, publisher={MIT Press}, pages={40--48}, year={1994}, doi={10.7551/mitpress/1428.003.0008}}
@article{reggia2001conditions, author={Reggia, James A. and Schulz, Reiner and Wilkinson, Gerald S. and Uriagereka, Juan}, title={Conditions Enabling the Evolution of Inter-Agent Signaling in an Artificial World}, journal={Artificial Life}, volume={7}, number={1}, pages={3--32}, year={2001}, doi={10.1162/106454601300328007}}
@article{buzing2005emerging, author={Buzing, P. C. and Eiben, A. E. and Schut, M. C.}, title={Emerging communication and cooperation in evolving agent societies}, journal={Journal of Artificial Societies and Social Simulation}, volume={8}, number={1}, pages={2}, year={2005}, url={https://www.jasss.org/8/1/2.html}}
@article{grouchy2016evolutionary, author={Grouchy, Paul and D'Eleuterio, Gabriele M. T. and Christiansen, Morten H. and Lipson, Hod}, title={On The Evolutionary Origin of Symbolic Communication}, journal={Scientific Reports}, volume={6}, pages={34615}, year={2016}, doi={10.1038/srep34615}}
@article{witkowski2016emergence, author={Witkowski, Olaf and Ikegami, Takashi}, title={Emergence of Swarming Behavior: Foraging Agents Evolve Collective Motion Based on Signaling}, journal={PLOS ONE}, volume={11}, number={4}, pages={e0152756}, year={2016}, doi={10.1371/journal.pone.0152756}}
@inproceedings{lu2024jaxlife, author={Lu, Chris and Beukman, Michael and Matthews, Michael and Foerster, Jakob}, title={{JaxLife}: An Open-Ended Agentic Simulator}, booktitle={The 2024 Conference on Artificial Life}, publisher={MIT Press}, year={2024}, doi={10.1162/isal_a_00770}}
@article{oliphant1996dilemma, author={Oliphant, Michael}, title={The dilemma of {Saussurean} communication}, journal={Biosystems}, volume={37}, number={1--2}, pages={31--38}, year={1996}, doi={10.1016/0303-2647(95)01543-4}}
@article{noble1999cooperation, author={Noble, Jason}, title={Cooperation, Conflict and the Evolution of Communication}, journal={Adaptive Behavior}, volume={7}, number={3--4}, pages={349--369}, year={1999}, doi={10.1177/105971239900700308}}
@article{dipaolo1997investigation, author={Di Paolo, Ezequiel A.}, title={An Investigation into the Evolution of Communication}, journal={Adaptive Behavior}, volume={6}, number={2}, pages={285--324}, year={1997}, doi={10.1177/105971239700600204}}
@article{floreano2007evolutionary, author={Floreano, Dario and Mitri, Sara and Magnenat, St{\'e}phane and Keller, Laurent}, title={Evolutionary Conditions for the Emergence of Communication in Robots}, journal={Current Biology}, volume={17}, number={6}, pages={514--519}, year={2007}, doi={10.1016/j.cub.2007.01.058}}
@article{mitri2009evolution, author={Mitri, Sara and Floreano, Dario and Keller, Laurent}, title={The evolution of information suppression in communicating robots with conflicting interests}, journal={Proceedings of the National Academy of Sciences}, volume={106}, number={37}, pages={15786--15790}, year={2009}, doi={10.1073/pnas.0903152106}}
@article{mitri2011relatedness, author={Mitri, Sara and Floreano, Dario and Keller, Laurent}, title={Relatedness influences signal reliability in evolving robots}, journal={Proceedings of the Royal Society B: Biological Sciences}, volume={278}, number={1704}, pages={378--383}, year={2011}, doi={10.1098/rspb.2010.1407}}
@article{wischmann2012historical, author={Wischmann, Steffen and Floreano, Dario and Keller, Laurent}, title={Historical contingency affects signaling strategies and competitive abilities in evolving populations of simulated robots}, journal={Proceedings of the National Academy of Sciences}, volume={109}, number={3}, pages={864--868}, year={2012}, doi={10.1073/pnas.1104267109}}
@article{torney2011signalling, author={Torney, Colin J. and Berdahl, Andrew and Couzin, Iain D.}, title={Signalling and the Evolution of Cooperative Foraging in Dynamic Environments}, journal={PLoS Computational Biology}, volume={7}, number={9}, pages={e1002194}, year={2011}, doi={10.1371/journal.pcbi.1002194}}
@article{nowak1999evolution, author={Nowak, Martin A. and Krakauer, David C.}, title={The evolution of language}, journal={Proceedings of the National Academy of Sciences}, volume={96}, number={14}, pages={8028--8033}, year={1999}, doi={10.1073/pnas.96.14.8028}}
@article{maclennan1993synthetic, author={MacLennan, Bruce J. and Burghardt, Gordon M.}, title={Synthetic Ethology and the Evolution of Cooperative Communication}, journal={Adaptive Behavior}, volume={2}, number={2}, pages={161--188}, year={1993}, doi={10.1177/105971239300200203}}
@article{cangelosi1998emergence, author={Cangelosi, Angelo and Parisi, Domenico}, title={The Emergence of a `Language' in an Evolving Population of Neural Networks}, journal={Connection Science}, volume={10}, number={2}, pages={83--97}, year={1998}, doi={10.1080/095400998116512}}
@inproceedings{quinn2001evolving, author={Quinn, Matt}, title={Evolving Communication without Dedicated Communication Channels}, booktitle={Advances in Artificial Life}, series={Lecture Notes in Computer Science}, pages={357--366}, year={2001}, doi={10.1007/3-540-44811-X_38}}
@inproceedings{rawal2012evolution, author={Rawal, Aditya and Rajagopalan, Padmini and Miikkulainen, Risto and Holekamp, Kay}, title={Evolution of a Communication Code in Cooperative Tasks}, booktitle={Artificial Life 13}, pages={243--250}, year={2012}, doi={10.7551/978-0-262-31050-5-ch033}}
@article{jim2000talking, author={Jim, Kam-Chuen and Giles, C. Lee}, title={Talking Helps: Evolving Communicating Agents for the Predator-Prey Pursuit Problem}, journal={Artificial Life}, volume={6}, number={3}, pages={237--254}, year={2000}, doi={10.1162/106454600568861}}
@article{bernard2016cooperate, author={Bernard, Arthur and Andr{\'e}, Jean-Baptiste and Bredeche, Nicolas}, title={To Cooperate or Not to Cooperate: Why Behavioural Mechanisms Matter}, journal={PLOS Computational Biology}, volume={12}, number={5}, pages={e1004886}, year={2016}, doi={10.1371/journal.pcbi.1004886}}
@article{bernard2023evolution, author={Bernard, Arthur and Wischmann, Steffen and Floreano, Dario and Keller, Laurent}, title={The evolution of behavioral cues and signaling in displaced communication}, journal={PLOS Computational Biology}, volume={19}, number={3}, pages={e1010487}, year={2023}, doi={10.1371/journal.pcbi.1010487}}
@article{wagner2000cooperative, author={Wagner, Kyle}, title={Cooperative Strategies and the Evolution of Communication}, journal={Artificial Life}, volume={6}, number={2}, pages={149--179}, year={2000}, doi={10.1162/106454600568384}}
@article{wagner2003progress, author={Wagner, Kyle and Reggia, James A. and Uriagereka, Juan and Wilkinson, Gerald S.}, title={Progress in the Simulation of Emergent Communication and Language}, journal={Adaptive Behavior}, volume={11}, number={1}, pages={37--69}, year={2003}, doi={10.1177/10597123030111003}}
@inproceedings{foerster2016learning, author={Foerster, Jakob N. and Assael, Yannis M. and de Freitas, Nando and Whiteson, Shimon}, title={Learning to Communicate with Deep Multi-Agent Reinforcement Learning}, booktitle={Advances in Neural Information Processing Systems}, volume={29}, year={2016}}
@inproceedings{sukhbaatar2016learning, author={Sukhbaatar, Sainbayar and Szlam, Arthur and Fergus, Rob}, title={Learning Multiagent Communication with Backpropagation}, booktitle={Advances in Neural Information Processing Systems}, volume={29}, year={2016}}
@misc{lazaridou2017multi, author={Lazaridou, Angeliki and Peysakhovich, Alexander and Baroni, Marco}, title={Multi-Agent Cooperation and the Emergence of (Natural) Language}, year={2017}, eprint={1612.07182}, archivePrefix={arXiv}, note={ICLR 2017 publication status to be confirmed}}
@inproceedings{mordatch2018emergence, author={Mordatch, Igor and Abbeel, Pieter}, title={Emergence of Grounded Compositional Language in Multi-Agent Populations}, booktitle={Proceedings of the AAAI Conference on Artificial Intelligence}, volume={32}, number={1}, year={2018}, doi={10.1609/aaai.v32i1.11492}}
@inproceedings{havrylov2017emergence, author={Havrylov, Serhii and Titov, Ivan}, title={Emergence of Language with Multi-agent Games: Learning to Communicate with Sequences of Symbols}, booktitle={Advances in Neural Information Processing Systems}, volume={30}, year={2017}}
@inproceedings{cao2018emergent, author={Cao, Kris and Lazaridou, Angeliki and Lanctot, Marc and Leibo, Joel Z. and Tuyls, Karl and Clark, Stephen}, title={Emergent Communication through Negotiation}, booktitle={International Conference on Learning Representations}, year={2018}, eprint={1804.03980}, archivePrefix={arXiv}}
@inproceedings{eccles2019biases, author={Eccles, Tom and Bachrach, Yoram and Lever, Guy and Lazaridou, Angeliki and Graepel, Thore}, title={Biases for Emergent Communication in Multi-agent Reinforcement Learning}, booktitle={Advances in Neural Information Processing Systems}, volume={32}, year={2019}}
@inproceedings{jaques2019social, author={Jaques, Natasha and Lazaridou, Angeliki and Hughes, Edward and Gulcehre, Caglar and Ortega, Pedro and Strouse, DJ and Leibo, Joel Z. and de Freitas, Nando}, title={Social Influence as Intrinsic Motivation for Multi-Agent Deep Reinforcement Learning}, booktitle={Proceedings of the 36th International Conference on Machine Learning}, series={PMLR}, volume={97}, pages={3040--3049}, year={2019}}
@inproceedings{lowe2019pitfalls, author={Lowe, Ryan and Foerster, Jakob and Boureau, Y-Lan and Pineau, Joelle and Dauphin, Yann}, title={On the Pitfalls of Measuring Emergent Communication}, booktitle={Proceedings of the 18th International Conference on Autonomous Agents and Multiagent Systems}, year={2019}, eprint={1903.05168}, archivePrefix={arXiv}}
@misc{lazaridou2020emergent, author={Lazaridou, Angeliki and Baroni, Marco}, title={Emergent Multi-Agent Communication in the Deep Learning Era}, year={2020}, eprint={2006.02419}, archivePrefix={arXiv}}
@inproceedings{noukhovitch2021emergent, author={Noukhovitch, Michael and LaCroix, Travis and Lazaridou, Angeliki and Courville, Aaron}, title={Emergent Communication under Competition}, booktitle={Proceedings of the 20th International Conference on Autonomous Agents and Multiagent Systems}, year={2021}, eprint={2101.10276}, archivePrefix={arXiv}}
@misc{kajic2020learning, author={Kaji{\'c}, Ivana and Ayg{\"u}n, Eser and Precup, Doina}, title={Learning to cooperate: Emergent communication in multi-agent navigation}, year={2020}, eprint={2004.01097}, archivePrefix={arXiv}}
% 以下2件は書誌のみ確認（本文未読）
@inproceedings{marocco2006origins, author={Marocco, Davide and Nolfi, Stefano}, title={Origins of Communication in Evolving Robots}, booktitle={From Animals to Animats 9}, series={Lecture Notes in Computer Science}, pages={789--803}, year={2006}, doi={10.1007/11840541_65}}
@incollection{degreeff2010evolution, author={de Greeff, Joachim and Nolfi, Stefano}, title={Evolution of Implicit and Explicit Communication in Mobile Robots}, booktitle={Evolution of Communication and Language in Embodied Agents}, pages={179--214}, year={2010}, doi={10.1007/978-3-642-01250-1_11}}
```

## 5b. 作業について

- 作業ディレクトリのファイルは変更していません。
- 取得したPDFと抽出テキストは `/tmp/claude-1000/s/380237752708/scratchpad/pdfs/` にあります。一時領域なので、`paper/` に残すなら早めに移してください。著作権のあるPDFをGitに含めるかは別途判断が必要です。
- 検索語に依頼者名やプロジェクト名は含めていません。