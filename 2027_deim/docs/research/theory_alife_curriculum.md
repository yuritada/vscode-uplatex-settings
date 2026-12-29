# 文献調査報告：機能的コミュニケーション創発の条件（関連研究・考察用）

確認日は 2026-12-29 です。作業ディレクトリのファイルは変更していません。書誌を確認できた文献は 54 件、UNVERIFIED は 1 件（Krebs & Dawkins 1984）です。

## 0. 先に伝えたい結論

1. **「発信者の個体利益が必要」とは書けません。** 血縁選択（間接利益）だけで通信が進化した人工進化の実例があります（Floreano 2007、Mitri 2011、Reggia 2001 とその総説 Wagner 2003）。
   - 安全な書き方は「本研究の世界と調べた条件の範囲では、呼び手自身に戻る利益の有無が成立を左右した」です。
2. **個体利益を重視する側の根拠も十分あります。** Brown 1991、Torney 2011、Packer & Ruttan 1988、Noble 1999、Mitri 2009、Clutton-Brock 2002/2009 です。
3. **「初めて」という新規性主張は危険です。** Reggia et al. (2001) は、食物・捕食者・エージェントのいる 2D 世界で食物コールと警報コールの進化条件を調べています。Wagner et al. (2003) はさらに多数の先行例を表にまとめています。
   - 差分として書けそうなのは、次の要素の組み合わせです。
     - 行動と信号の両方をニューラルネットで進化させる（Reggia 2001 は通信の型と行動が有限状態機械で事前指定）
     - 明示的な適応度関数がない
     - 大型獲物の協調攻撃と、肉の分配規則の操作
     - 信号シャッフル対照
   - この組み合わせに先行例がないことまでは、本調査では保証できません。
4. **子が親の近くに生まれる世界なら、個体利益と血縁利益は分離できません。** 出生位置をランダム化する対照が有効です。Taylor-Davies et al. (2025) がまさにこの操作をしています。
5. **引用禁止：** Bao & Banzhaf「Evolution of Cooperative Hunting in Artificial Multi-layered Societies」（arXiv:2005.11580）。著者が撤回し、参照しないよう求めています（arXiv のコメント欄で確認）。検索では上位に出ます。

## 1. 確認方法と限界

- **書誌の確認元：** 主に Crossref の DOI 登録データ（出版社が登録）を開いて照合しました。
- **出版社ページ：** ScienceDirect、Chicago、MIT Press、ACM などは 403 で開けず、出版社の画面そのものはほとんど見ていません。
- **URL の略号：**
  - CR = `https://api.crossref.org/works/{DOI}`（一部は同 API の書誌検索結果）
  - EP = `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:"{DOI}"`
  - OA = `https://api.openalex.org/works/doi:{DOI}`
  - AX = `https://export.arxiv.org/api/query?id_list={ID}`
- **読んだ範囲の表記：**
  - 【抄録】抄録の全文
  - 【本文一部】全文を取得し、抄録または冒頭と、キーワードで抽出した該当箇所だけを読んだもの。**通読した文献はありません**
  - 【書誌のみ】内容は未読。内容の引用には使わないでください

## 2. 文献一覧

### (1) 信号理論

**1. Animal Signals** — John Maynard Smith; David Harper. Oxford University Press, 2003. DOI 10.1093/oso/9780198526841.001.0001
- URL：CR、OA、https://plato.stanford.edu/archives/fall2026/entries/animal-communication/
- 範囲：書籍紹介文のみ。定義は Stanford Encyclopedia of Philosophy（SEP）経由の間接確認で、原著は未読です。出版社名も検索結果由来です。
- 知見：信号とは「他個体の行動を変え、その効果ゆえに進化し、受信者の反応も進化したために有効な」行為や構造です（SEP が原著 p.3 として引用）。
- 関連性：「機能的通信」の操作的定義の土台になります。シャッフルで効果が消えることは「行動を変える」の証拠ですが、「その効果ゆえに進化した」には別の証拠が必要です。

**2. Defining biological communication** — T. C. Scott-Phillips. *Journal of Evolutionary Biology* 21(2):387–395, 2008. DOI 10.1111/j.1420-9101.2007.01497.x
- URL：CR、EP。範囲：【抄録】（著者サイトの PDF は 410 で消失）
- 知見：情報伝達による定義より適応による定義を支持し、信号と反応の**両方**が適応的であることを求めます（抄録）。
- 関連性：発信側と受信側の両方を検証する根拠です。

**3. Mate selection—A selection for a handicap** — Amotz Zahavi. *Journal of Theoretical Biology* 53(1):205–214, 1975. DOI 10.1016/0022-5193(75)90111-3
- URL：CR、EP。範囲：【書誌のみ】（抄録なし）
- 関連性：ハンディキャップ原理の原典として挙げる程度にとどめてください。

**4. Biological signals as handicaps** — Alan Grafen. *Journal of Theoretical Biology* 144(4):517–546, 1990. DOI 10.1016/S0022-5193(05)80088-8
- URL：CR、EP。範囲：【抄録】
- 知見：ハンディキャップ条件が満たされれば、進化的に安定な信号均衡が存在することを、かなり一般的な条件で証明しました（抄録）。
- 関連性：発声コストの議論に使えます。ただし対象は質の広告で、勧誘コールとは状況が違います。

**5. The Evolution of Animal Communication: Reliability and Deception in Signaling Systems** — William A. Searcy; Stephen Nowicki. Princeton University Press, 2005（©2006）. 電子版 DOI 10.1515/9781400835720（Crossref は 2010 年）
- URL：https://press.princeton.edu/books/paperback/9780691070957/the-evolution-of-animal-communication 、CR
- 範囲：出版社の紹介文のみ
- 知見：動物の通信はおおむね信頼できるが、その信頼性が欺きの余地も生むとします（紹介文）。

**6. Cooperation, Conflict and the Evolution of Communication** — Jason Noble. *Adaptive Behavior* 7(3–4):349–369, 1999. DOI 10.1177/105971239900700308
- URL：CR、OA。範囲：【抄録】
- 知見：ゲーム理論と進化シミュレーションから、信号は**双方の利益になる場合にのみ**進化することが示唆されます。利害が一致するほど安価な信号になります（抄録）。
- 関連性：「呼び手にも利益が要る」側の最も直接的な理論的支持です。Krebs & Dawkins (1984) の主張の二次確認元にもなります。

### (2) 勧誘コール・食物コールと協同狩猟

**7. Food-associated vocalizations in mammals and birds: what do these calls really mean?** — Zanna Clay; Carolynn L. Smith; Daniel T. Blumstein. *Animal Behaviour* 83(2):323–330, 2012. DOI 10.1016/j.anbehav.2011.12.008
- URL：CR、https://sites.lifesci.ucla.edu/eeb-blumstein/wp-content/uploads/sites/104/2017/05/Clay_etal_2012_AB.pdf
- 範囲：【本文一部】抄録、Table 1 の一部、機能の節（PDF 5 頁目）
- 知見：
  - 食物コールの多くは覚醒状態の反映で、指示的と確認できた種は少数です（抄録）。
  - 機能は単一ではなく、捕食リスクの低減、資源の追跡、共同防衛、繁殖上の報酬などの直接利益と、血縁選択の両方が挙がります（5 頁目）。
- 関連性：獲物の大小を呼び分けないことは、自然界でも珍しくないと言えます。**反例側：** 血縁への間接利益も明記されています。

**8. Food-sharing signals among socially foraging cliff swallows** — Charles R. Brown; Mary Bomberger Brown; Martin L. Shaffer. *Animal Behaviour* 42(4):551–564, 1991. DOI 10.1016/S0003-3472(05)80239-8
- URL：CR、OA。範囲：【抄録】
- 知見：録音の再生で他個体が集まりました。呼び手は、昆虫群の移動が追跡されることで自分も長く利用できる**可能性**があります（抄録）。
- 関連性：呼び手の直接利益の代表例です。原文は "probably" で、直接の実証ではありません。

**9. House sparrows establish foraging flocks by giving chirrup calls if the resources are divisible** — Mark A. Elgar. *Animal Behaviour* 34:169–174, 1986. DOI 10.1016/0003-3472(86)90020-5
- URL：CR、OA。範囲：【書誌のみ】。内容は Clay et al. (2012) の Table 1 で「符号化情報は食物の分割可能性」と確認しました。
- 関連性：**分配可能性が呼ぶかどうかを左右する**自然例で、肉の分配条件の議論に最も近い文献です。原文の入手を勧めます。

**10. Vocal signals facilitate cooperative hunting in wild chimpanzees** — Joseph G. Mine; Katie E. Slocombe; Erik P. Willems; Ian C. Gilby; Miranda Yu; Melissa Emery Thompson; Martin N. Muller; Richard W. Wrangham; Simon W. Townsend; Zarin P. Machanda. *Science Advances* 8(30):eabo5553, 2022. DOI 10.1126/sciadv.abo5553
- URL：CR、EP、https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9337754/fullTextXML
- 範囲：【本文一部】抄録、結果、考察
- 知見：
  - 狩り開始前の吠え声は、参加割合の増加（b=0.45、95%CI 0.22–0.69）と関連しました。
  - 狩りの開始と捕獲までの時間も短くなりました。
  - **捕獲確率には影響しませんでした**（結果・考察）。
- 関連性：最も近い動物の実例です。観察研究なので因果は言えません。

**11. Cooperative hunting in wild chimpanzees** — Christophe Boesch. *Animal Behaviour* 48(3):653–667, 1994. DOI 10.1006/anbe.1994.1285
- URL：CR、OA。範囲：【書誌のみ】
- 参考（検索結果の要約のみで、原文は未確認）：タイでは狩りへの参加が肉の取り分を左右する一方、ゴンベでは協力が安定しないとされます。
- 関連性：分配規則が協力の安定性を決めるという論点の要になるため、**引用前に原文確認が必要**です。

**12. 'Impact hunters' catalyse cooperative hunting in two wild chimpanzee communities** — Ian C. Gilby; Zarin P. Machanda; Deus C. Mjungu; Jeremiah Rosen; Martin N. Muller; Anne E. Pusey; Richard W. Wrangham. *Philosophical Transactions of the Royal Society B* 370(1683):20150005, 2015. DOI 10.1098/rstb.2015.0005
- URL：CR、OA。範囲：【抄録】
- 知見：先に狩る個体が獲物の防御を薄め、他個体の参加機会を作ります。著者はこれを副産物的相利と解釈しています（抄録）。
- 関連性：信号なしでも集団狩猟は始まり得るので、通信の寄与を示す対照実験の必要性を支えます。

**13. The meat-scrap hypothesis: small quantities of meat may promote cooperative hunting in wild chimpanzees (Pan troglodytes)** — Claudio Tennie; Ian C. Gilby; Roger Mundry. *Behavioral Ecology and Sociobiology* 63(3):421–431, 2008. DOI 10.1007/s00265-008-0676-3
- URL：CR、OA。範囲：【抄録】
- 知見：1 頭あたりの量が最大でなくても、少量の肉を得る確率が上がれば集団狩猟は進化し得ます。ただし群れの大きさには上限があります（抄録）。

**14. The Evolution of Cooperative Hunting** — Craig Packer; Lore Ruttan. *The American Naturalist* 132(2):159–198, 1988. DOI 10.1086/284844
- URL：CR、OA。範囲：【抄録】
- 知見：
  - 大型獲物では、協力しない仲間も食べられるため、ただ乗りの誘因が生じます。
  - 協力が最も起きやすいのは単独での捕獲確率が低いときです。
  - 誘因は群れが大きいほど強まります（いずれも抄録）。
- 関連性：**考察の中心に置ける文献です。** 複数攻撃者が必要な大型獲物と、分配規則の効果の両方を説明できます。

**15. Do common ravens yell because they want to attract others?** — B. Heinrich; J. M. Marzluff. *Behavioral Ecology and Sociobiology* 28(1):13–21, 1991. DOI 10.1007/BF00172134
- URL：CR、OA。範囲：【書誌のみ】
- 二次確認：Clay (2012) は、資源の共同防衛で呼び手が得をする例として引用しています。検索結果の抄録断片では「直接の動機は地位の誇示で、勧誘は究極的利点の一つにすぎない」とされます。

**16. Honeybee colonies achieve fitness through dancing** — Gavin Sherman; P. Kirk Visscher. *Nature* 419(6910):920–922, 2002. DOI 10.1038/nature01127
- URL：CR、EP。範囲：【抄録】
- 知見：ダンスの方向情報を乱すと、勧誘効率が下がりました。自然の餌場では、採餌量が増える場合と差がない場合があります（抄録）。
- 関連性：**信号シャッフル対照の生物版として引用できます。** 高血縁コロニーなので「個体利益が必要」への反例側でもあります（この解釈は私のもの）。

### (3) 協力の進化

**17–18. The genetical evolution of social behaviour. I / II** — W. D. Hamilton. *Journal of Theoretical Biology* 7(1):1–16 / 17–52, 1964. DOI 10.1016/0022-5193(64)90038-4 / 10.1016/0022-5193(64)90039-6
- URL：CR、EP。範囲：【書誌のみ】

**19. Evolutionary Explanations for Cooperation** — Stuart A. West; Ashleigh S. Griffin; Andy Gardner. *Current Biology* 17(16):R661–R672, 2007. DOI 10.1016/j.cub.2007.06.004
- URL：CR、EP。範囲：【抄録】
- 知見：協力を全階層で説明する理論枠組みの総説です（抄録）。

**20. Social semantics: altruism, cooperation, mutualism, strong reciprocity and group selection** — S. A. West; A. S. Griffin; A. Gardner. *Journal of Evolutionary Biology* 20(2):415–432, 2007（オンライン 2006）. DOI 10.1111/j.1420-9101.2006.01258.x
- URL：CR、EP。範囲：【抄録】
- 知見：相利や利他などの用語の混乱を整理し、至近要因と究極要因の区別を求めます（抄録）。
- 関連性：「協力」「利他」「相互利益」の用語定義に使えます。

**21. Breeding Together: Kin Selection and Mutualism in Cooperative Vertebrates** — Tim Clutton-Brock. *Science* 296(5565):69–72, 2002. DOI 10.1126/science.296.5565.69
- URL：CR、EP。範囲：【抄録】
- 知見：間接利益は過大評価、直接利益は過小評価されてきた可能性が高いとします（抄録）。

**22. Cooperation between non-kin in animal societies** — Tim Clutton-Brock. *Nature* 462(7269):51–57, 2009. DOI 10.1038/nature08366
- URL：CR、EP。範囲：【抄録】
- 知見：互恵性の確かな証拠は稀で、多くは種内相利か操作とみられます（抄録）。

**23. The Stag Hunt and the Evolution of Social Structure** — Brian Skyrms. Cambridge University Press, 2003（Crossref の年）. DOI 10.1017/CBO9781139165228
- URL：CR、OA。範囲：紹介文と章題のみ
- 知見：リスクの小さい兎狩りと、全員の協力が必要な鹿狩りの対比を出発点とします（紹介文）。
- 関連性：大型獲物の攻撃は鹿狩り型と説明できます。冊子版の年は奥付で確認してください。

**24. Cooperation and Competition Between Relatives** — Stuart A. West; Ido Pen; Ashleigh S. Griffin. *Science* 296(5565):72–75, 2002. DOI 10.1126/science.1065507
- URL：OA。範囲：【抄録】
- 知見：血縁間の競争は、血縁利他の利益を減らし、完全に打ち消すこともあります（抄録）。

**25. Altruism in viscous populations — an inclusive fitness model** — P. D. Taylor. *Evolutionary Ecology* 6(4):352–356, 1992. DOI 10.1007/BF02270971
- URL：CR、OA。範囲：【書誌のみ】。下の 26 の抄録は、最も単純な設定で両効果が正確に相殺することが既に示されていると述べますが、抄録内に Taylor の名はありません。

**26. Population viscosity promotes altruism under density-dependent dispersal** — Jasmeen Kanwal; Andy Gardner. *Proceedings of the Royal Society B* 289(1970):20212668, 2022. DOI 10.1098/rspb.2021.2668
- URL：OA。範囲：【抄録】
- 知見：分散が一定確率なら、粘性の効果は血縁間競争と相殺します。密度依存で分散できる場合は、粘性が利他を促します（抄録）。
- 関連性：「子が近くに生まれるから血縁選択が働く」と単純には言えない根拠です。

**27. Cultural transmission, competition for prey, and the evolution of cooperative hunting** — Talia Borofsky; Marcus W. Feldman; Yoav Ram. *Theoretical Population Biology* 156:12–21, 2024. DOI 10.1016/j.tpb.2023.12.005
- URL：CR、OA。範囲：【抄録】
- 知見：協同狩猟は、稀なうちは、兄弟と相互作用するか、狩りの相手候補に協力行動を伝達しない限り進化できません（抄録）。
- 関連性：進化的到達可能性（稀なときに侵入できるか）の議論に直結します。

### (4) 人工生命と内生的選択

**28. An Approach to the Synthesis of Life** — Thomas S. Ray. In: C. G. Langton, C. Taylor, J. D. Farmer, S. Rasmussen (eds.), *Artificial Life II*, SFI Studies in the Sciences of Complexity, Addison-Wesley, 1991, pp. 371–408. DOI なし
- URL：http://tomray.me/pubs/alife2/Ray1991AnApproachToTheSynthesisOfLife.pdf 、http://tomray.me/pubs/
- 範囲：【本文一部】冒頭 3 頁
- 知見：適応度関数を固定せず、自己複製の祖先 1 個体から寄生、社会性、裏切りが自発的に現れました（冒頭）。
- 注意：巻番号は論文 1 頁目が **vol. X**、著者サイトが vol. XI で食い違います。

**29. Computational Genetics, Physiology, Metabolism, Neural Systems, Learning, Vision, and Behavior or PolyWorld: Life in a New Context** — Larry Yaeger.
- URL：https://shinyverse.org/larryy/Yaeger.ALife3.pdf
- 範囲：【本文一部】pp.1, 3–5, 8
- **掲載情報は未確認：** *Artificial Life III*、Addison-Wesley、1994、pp. 263–298 は検索結果の要約で見ただけです。
- 知見：成功戦略が現れた後は「生存以外の適応度関数はない」とします（p.4）。それ以前は場当たり的な適応度関数を使います（pp.4–5）。捕食、有性生殖、体の明るさの制御があり、通信も原理的に可能です（pp.1, 4）。
- 関連性：最も近い祖先の系統です。救済措置を使った場合の開示の先例にもなります。

**30. The evolutionary origin of complex features** — Richard E. Lenski; Charles Ofria; Robert T. Pennock; Christoph Adami. *Nature* 423(6936):139–144, 2003. DOI 10.1038/nature01568
- URL：CR、EP。範囲：【抄録】
- 知見：複雑な機能は、それ自体も選択上有利な単純機能の上に進化しました。ただし**特定の中間段階は必須ではありませんでした**（抄録）。
- 関連性：段階的カリキュラムの理論的支えです。同時に「この段階順が必須」とは言えないことも示します。

**31. Neural MMO: A Massively Multiagent Game Environment for Training and Evaluating Intelligent Agents** — Joseph Suarez; Yilun Du; Phillip Isola; Igor Mordatch. arXiv:1903.00784, 2019
- URL：AX。範囲：【抄録】
- 知見：集団が大きいほど熟練した行動が発達します（抄録）。学習ベースで、自然選択ではありません。

**32. Eco-evolutionary Dynamics of Non-episodic Neuroevolution in Large Multi-agent Environments** — Gautier Hamon; Eleni Nisioti; Clément Moulin-Frier. *GECCO '23 Companion*, pp. 143–146, 2023. DOI 10.1145/3583133.3590703, arXiv:2302.09334
- URL：OA、AX、https://arxiv.org/pdf/2302.09334
- 範囲：【本文一部】pp.1–2（arXiv 版は 11 頁で、GECCO 版と長さが違います）
- 知見：報酬の概念がなく、エネルギー量で繁殖と死が決まります。環境も集団もリセットしません（p.1）。
- 関連性：最も近い現代の先行研究です。通信に触れた箇所は、キーワード検索では見つかりませんでした。

**33. Emergent Kin Selection of Altruistic Feeding via Non-episodic Neuroevolution** — Max Taylor-Davies; Gautier Hamon; Timothé Boulet; Clément Moulin-Frier. *Lecture Notes in Computer Science*, pp. 496–509, 2025. DOI 10.1007/978-3-031-90062-4_31, arXiv:2411.10536
- URL：CR、AX、https://arxiv.org/pdf/2411.10536
- 範囲：【本文一部】抄録、4.4 節、考察冒頭
- 知見：ゼロサムの給餌が血縁選択で進化しました。出生位置のランダム化は、血縁認識の除去より強く効果を弱めました（4.4 節、pp.9–10）。
- 関連性：**反例側の最重要文献です。** 内生的選択の世界で、個体利益なしの協力が進化しています。

**34. The Emergence of Complex Behavior in Large-Scale Ecological Environments** — Joseph Bejjani; Chase Van Amburg; Chengrui Wang; Chloe Huangyuan Su; Sarah M. Pratt; Yasin Mazloumi; Naeem Khoshnevis; Sham M. Kakade; Kianté Brantley; Aaron Walsman. arXiv:2510.18221, 2025
- URL：AX、https://arxiv.org/pdf/2510.18221
- 範囲：【本文一部】抄録、pp.1–3
- 知見：明示的な報酬のない 6 万超のエージェントで、捕食や視覚採餌が創発しました。一部の行動は十分大きな規模でだけ現れます（抄録）。
- 関連性：規模の点では本研究の優位を主張しにくくなります。

### (5) 人工進化における通信

**35. Conditions Enabling the Evolution of Inter-Agent Signaling in an Artificial World** — James A. Reggia; Reiner Schulz; Gerald S. Wilkinson; Juan Uriagereka. *Artificial Life* 7(1):3–32, 2001. DOI 10.1162/106454601300328007
- URL：CR、OA。範囲：【抄録】と、下の 36 による詳しい紹介（pp.50–51）
- 知見：
  - 食物信号が最も進化しやすいのは、見つけにくく量の多い餌場です。
  - 親の選択と子の配置を近隣に限ると、信号全般が進化しやすくなります（抄録）。
  - 制約は、聞く個体は必ず呼ぶため、ただ乗りが不可能なことです（36 の p.50、警報コールについて）。
- 関連性：**必ず引用し、差分を明記すべき文献です。** 「大きく希少な資源」が効く点は、大型獲物の結果と整合します。

**36. Progress in the Simulation of Emergent Communication and Language** — Kyle Wagner; James A. Reggia; Juan Uriagereka; Gerald S. Wilkinson. *Adaptive Behavior* 11(1):37–69, 2003. DOI 10.1177/10597123030111003
- URL：CR、OA、https://science.umd.edu/faculty/wilkinson/Wagneretal03.pdf
- 範囲：【本文一部】抄録、pp.49–51
- 知見：配偶と子の配置の空間的制約（血縁選択につながる）が、利他的な食物コールと警報コールの進化を促すことを "prominent finding" とします（p.51）。
- 関連性：**反例側の総説として最適です。**

**37. Altruism in the Evolution of Communication** — David H. Ackley; Michael L. Littman. *Artificial Life IV*, pp. 33–41, 1994. DOI 10.7551/mitpress/1428.003.0008
- URL：CR、OA。範囲：【書誌のみ】。36 は、食物・警報コールの進化例で、空間的制約（血縁選択）の知見の出典の一つとして挙げています。

**38. Evolutionary Conditions for the Emergence of Communication in Robots** — Dario Floreano; Sara Mitri; Stéphane Magnenat; Laurent Keller. *Current Biology* 17(6):514–519, 2007. DOI 10.1016/j.cub.2007.01.058
- URL：CR、EP。範囲：【抄録】
- 知見：遺伝的に類似したコロニーと、コロニー単位の選択で、通信は容易に進化しました。非血縁で個体選択の場合は欺く戦略が進化しました（抄録）。
- 関連性：**反例側**（血縁と集団選択で十分）であり、個体選択下の難しさも示します。

**39. The evolution of information suppression in communicating robots with conflicting interests** — Sara Mitri; Dario Floreano; Laurent Keller. *PNAS* 106(37):15786–15790, 2009. DOI 10.1073/pnas.0903152106
- URL：CR、EP、https://pmc.ncbi.nlm.nih.gov/articles/PMC2747196/
- 範囲：【本文一部】抄録と、ページ取得ツール経由の抜粋
- 知見：食物を奪い合うロボットは、位置情報を隠すように選択されました。ただし発信は完全には消えませんでした（抄録）。
- 関連性：分配がなく競合だけなら、呼ばない方向へ進化することの対照例です。

**40. Relatedness influences signal reliability in evolving robots** — Sara Mitri; Dario Floreano; Laurent Keller. *Proceedings of the Royal Society B* 278(1704):378–383, 2011（オンライン 2010）. DOI 10.1098/rspb.2010.1407
- URL：CR、EP、https://pmc.ncbi.nlm.nih.gov/articles/PMC3013414/
- 範囲：【本文一部】抄録と、ページ取得ツール経由の抜粋
- 知見：
  - 血縁度と信号の信頼性は正に相関しました（ρ=0.58）。
  - 血縁個体では、呼ぶことによる直接適応度の損失を間接適応度が補いました（考察）。
  - 発声頻度は信頼性の指標として不適切です（抄録）。
- 関連性：**最も明確な反例**です。また、発声量だけで通信を評価してはいけない根拠になります。

**41. Signalling and the Evolution of Cooperative Foraging in Dynamic Environments** — Colin J. Torney; Andrew Berdahl; Iain D. Couzin. *PLoS Computational Biology* 7(9):e1002194, 2011. DOI 10.1371/journal.pcbi.1002194
- URL：CR、EP、https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3178622/fullTextXML
- 範囲：【本文一部】抄録、序論とモデルの一部、考察の大半
- 知見：
  - コストがあっても、勧誘信号は一定の環境で進化的に安定です（抄録）。
  - よく混ざった集団では、信号は発信者自身への直接の利点から理解すべきだとします（モデルの節）。
  - 侵入に耐えるには、発信戦略に発見者利得が必要だとします（考察）。
- 関連性：**本研究の主張に最も近い理論的支持です。** 信号個体が一定数で頭打ちになる点は、発声量が釣り合うという観察の解釈にも使えます。

**42. Evolution of a Communication Code in Cooperative Tasks** — Aditya Rawal; Padmini Rajagopalan; Risto Miikkulainen; Kay Holekamp. *Artificial Life 13*, pp. 243–250, 2012. DOI 10.7551/978-0-262-31050-5-ch033（Crossref には 10.1162/978-0-262-31050-5-ch033 もあり）
- URL：CR、https://nn.cs.utexas.edu/downloads/papers/rawal.alife12.pdf
- 範囲：【本文一部】抄録、序論、方法の一部、結論
- 知見：協調的共進化で捕食者チームに共通の通信コードが進化しました。獲物の捕獲に明示的な報酬があります（方法、p.245）。
- 関連性：狩猟と通信を扱う近い研究です。明示的な報酬とチーム評価がある点で異なります。

**43. The evolution of behavioral cues and signaling in displaced communication** — Arthur Bernard; Steffen Wischmann; Dario Floreano; Laurent Keller. *PLoS Computational Biology* 19(3):e1010487, 2023. DOI 10.1371/journal.pcbi.1010487
- URL：OA、https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10079217/fullTextXML
- 範囲：【本文一部】抄録、方法の一部、考察の一部
- 知見：通信は、まず非通信的な手がかりから儀式化を経て進化しました。より効率のよい信号は、出現に長い世代がかかるため進化しませんでした（抄録）。
- 関連性：進化的到達可能性の実例です。

**44. Mimicry and the Emergence of Cooperative Communication** — Dylan Cope; Peter McBurney. arXiv:2405.16622, 2024（ALIFE 2024 採択と arXiv に記載。会議録の頁と DOI は未確認）
- URL：AX、https://arxiv.org/pdf/2405.16622
- 範囲：【本文一部】抄録、p.1
- 知見：通信の創発には「鶏と卵」の問題があります。既存の有用な信号を模倣できると、非通信の局所解から抜けやすくなります（抄録、p.1）。

**45. Collaborative hunting in artificial agents with deep reinforcement learning** — K. Tsutsui; R. Tanaka; K. Takeda; K. Fujii（名は頭文字のみ確認。筆頭は Kazushi Tsutsui）. *eLife* 13:e85694, 2024. DOI 10.7554/eLife.85694
- URL：EP、https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11076040/fullTextXML
- 範囲：【本文一部】抄録、共有報酬に関する箇所
- 知見：協同狩猟は、単独狩猟の難しさと、捕獲後の食物（報酬）共有の組み合わせで促進されます（序論末）。
- 関連性：分配規則の効果と同じ方向の結果です。強化学習なので、進化の証拠ではありません。

**46. From Grunts to Lexicons: Emergent Language from Cooperative Foraging** — Maytus Piriyajitakonkij; Rujikorn Charakorn; Weicheng Tao; Wei Pan; Mingfei Sun; Cheston Tan; Mengmi Zhang. arXiv:2505.12872, 2025
- URL：AX。範囲：【抄録】
- 知見：協調採餌ゲームの深層強化学習で、恣意性や構成性などを持つ通信規約が発達しました（抄録）。
- 関連性：学習ベースとの対比に使えます。本研究が「言語」を主張しないことの線引きにもなります。

### (6) カリキュラムと漸進的進化

**47. Incremental Evolution of Complex General Behavior** — Faustino Gomez; Risto Miikkulainen. *Adaptive Behavior* 5(3–4):317–342, 1997. DOI 10.1177/105971239700500305
- URL：CR、OA、https://nn.cs.utexas.edu/downloads/papers/gomez.adaptive-behavior.pdf
- 範囲：【抄録】と PDF の断片（文字化けが多い）
- 知見：単純な課題から徐々に難しくする方が、直接進化させるより効果的で一般的な獲物捕獲行動を得ました（抄録）。
- 関連性：「進化カリキュラム」の直接の先行研究です。

**48. Curriculum learning** — Yoshua Bengio; Jérôme Louradour; Ronan Collobert; Jason Weston. *ICML 2009*, pp. 41–48. DOI 10.1145/1553374.1553380
- URL：CR、https://ronan.collobert.com/pub/2009_curriculum_icml.pdf
- 範囲：【本文一部】抄録、1 節冒頭
- 知見：易しい例から難しい例への提示で汎化が有意に改善しました（抄録）。

**49. POET**（GECCO 版。Crossref に副題なし）— Rui Wang; Joel Lehman; Jeff Clune; Kenneth O. Stanley. *GECCO 2019*, pp. 142–151. DOI 10.1145/3321707.3321799。arXiv 版の題は **Paired Open-Ended Trailblazer (POET): Endlessly Generating Increasingly Complex and Diverse Learning Environments and Their Solutions**（arXiv:1901.01753）
- URL：CR、AX。範囲：【抄録】（arXiv 版）
- 知見：多くの課題は、直接最適化でも、**直線的なカリキュラムでも**解けませんでした（抄録）。
- 関連性：人手で決めた一本道の段階設計の限界として、限界節で触れるべきです。

**50. Autocurricula and the Emergence of Innovation from Social Interaction: A Manifesto for Multi-Agent Intelligence Research** — Joel Z. Leibo; Edward Hughes; Marc Lanctot; Thore Graepel. arXiv:1903.00742, 2019
- URL：AX。範囲：【抄録】
- 知見：社会的相互作用自体が次の課題を生む「自己カリキュラム」という仮説を示します（抄録）。

**51. Emergent Tool Use From Multi-Agent Autocurricula** — Bowen Baker; Ingmar Kanitscheider; Todor Markov; Yi Wu; Glenn Powell; Bob McGrew; Igor Mordatch. ICLR 2020, arXiv:1909.07528
- URL：AX、https://arxiv.org/pdf/1909.07528（1 頁目の表記で ICLR 2020 を確認）
- 範囲：【抄録】
- 知見：かくれんぼの競争から 6 段階の戦略が創発しました（抄録）。

### (7) 統計と競争実験

**52. Pseudoreplication and the Design of Ecological Field Experiments** — Stuart H. Hurlbert. *Ecological Monographs* 54(2):187–211, 1984. DOI 10.2307/1942661
- URL：CR、OA、https://faculty.fiu.edu/~stoddard/courses/IBR/readings/Hurlbert_1984.pdf
- 範囲：【本文一部】抄録、定義の節
- 知見：処理が反復されていない、または反復が独立でないデータに推測統計を使うことを擬似反復と定義します。対象 176 研究の 27%、推測統計を使った研究では 48% に見られました（抄録）。
- 関連性：独立な単位は**進化系統（seed）**で、個体や時点ではありません。同じ祖先から分岐した系統の扱いも明記が必要です。

**53. Individual Comparisons by Ranking Methods** — Frank Wilcoxon. *Biometrics Bulletin* 1(6):80–, 1945. DOI 10.2307/3001968
- URL：CR、OA。範囲：【書誌のみ】。終了頁は未確認です。
- 補足（私の計算）：対応のある 8 系統がすべて同符号なら、正確検定の両側 p は 2/2⁸ = 0.0078 で、これが下限です。

**54. Long-Term Experimental Evolution in Escherichia coli. I. Adaptation and Divergence During 2,000 Generations** — Richard E. Lenski; Michael R. Rose; Suzanne C. Simpson; Scott C. Tadler. *The American Naturalist* 138(6):1315–1341, 1991. DOI 10.1086/285289
- URL：CR、OA。範囲：【抄録】
- 知見：単一クローンから 12 の複製集団を進化させ、集団間の適応度の差を評価しました（抄録）。
- 関連性：複製集団を単位とする設計の先例です。

**補助：A Comparison of Methods to Measure Fitness in Escherichia coli** — Michael J. Wiser; Richard E. Lenski. *PLOS ONE* 10(5):e0126210, 2015. DOI 10.1371/journal.pone.0126210
- URL：CR、OA。範囲：【抄録】
- 知見：平均適応度は派生集団と祖先集団の競争で測られてきました。適応度差が大きいほど測定誤差は増えます（抄録）。
- 関連性：**目印つき混合集団の競争試験（最終目印割合）の方法的先例です。** 割合が 0 か 1 に近い試験の精度の注意にもなります。

## 3. UNVERIFIED

- **Krebs, J. R. & Dawkins, R. (1984) "Animal signals: mind-reading and manipulation"**：書誌ページを開けませんでした。検索結果では *Behavioural Ecology: An Evolutionary Approach* 第 2 版、pp. 380–402 で、出版社は Blackwell と Sinauer に分かれます。Crossref にある *Science* の書評は、第 2 版を Sinauer, 1984 としています。主張の内容は Noble (1999) の抄録で確認済みなので、「Noble (1999) が論じるように」と書くのが安全です。
- **フィールドの一部だけ未確認：** Yaeger の掲載情報、Ray の巻番号、Wilcoxon の終了頁、Skyrms の冊子版の年、Taylor-Davies の LNCS 巻番号、West et al. (2002) の Crossref 照合。

## 4. 「呼び手の個体利益」をめぐる証拠の整理

| 立場 | 文献 | 条件 |
|---|---|---|
| 個体利益を支持 | Noble 1999 | 双方の利益になる場合のみ信号が進化 |
| 同上 | Torney 2011 | よく混ざった集団、一時的で豊富な資源 |
| 同上 | Brown 1991 | 呼び手自身の採餌効率（推定） |
| 同上 | Packer & Ruttan 1988 | 単独成功率が低いときに協力、共有物へのただ乗り |
| 同上（競合時は隠す） | Mitri 2009 | 個体選択、血縁構造なし |
| **反例・別経路** | Floreano 2007 | 血縁コロニーとコロニー単位の選択 |
| 同上 | Mitri 2011 | 間接適応度が直接の損失を補う |
| 同上 | Reggia 2001 / Wagner 2003 | 近隣での配偶と子の配置 |
| 同上 | Taylor-Davies 2025 | 粘性による血縁選択（通信ではなく給餌） |
| 同上 | Clay 2012 | 血縁への警告も機能の一つ |
| 留保 | West 2002、Kanwal & Gardner 2022 | 血縁間競争が粘性の効果を打ち消し得る |

**考察に使える文案：**
> 本研究の条件では、協調攻撃で得た肉が呼び手自身にも戻る場合に勧誘信号が維持された。これは、発信者への直接の利点を重視する理論（Noble 1999; Torney et al. 2011）と整合する。一方、血縁度が高い集団では間接利益によって信号が進化し得ることが示されており（Floreano et al. 2007; Mitri et al. 2011）、本結果は個体利益が一般に必要であることを示すものではない。

**限界節に書くべき点：**
- 局所的な出生があるなら、直接利益と間接利益は未分離です。
- 固定したカリキュラム順の必要性は未検証です（Lenski 2003、POET）。
- 発声量は信頼性の指標になりません（Mitri 2011）。

## 5. 引用前に原文を入手すべきもの（優先順）

1. Boesch 1994（分配規則と協力の安定性）
2. Reggia et al. 2001（新規性の差分を確定するため）
3. Elgar 1986（分割可能性）
4. Ackley & Littman 1994
5. Heinrich & Marzluff 1991
6. Maynard Smith & Harper 2003 の p.3

## 6. BibTeX

```bibtex
@book{maynardsmith2003animal, title={Animal Signals}, author={Maynard Smith, John and Harper, David}, publisher={Oxford University Press}, year={2003}, doi={10.1093/oso/9780198526841.001.0001}}
@article{scottphillips2008defining, title={Defining biological communication}, author={Scott-Phillips, T. C.}, journal={Journal of Evolutionary Biology}, volume={21}, number={2}, pages={387--395}, year={2008}, doi={10.1111/j.1420-9101.2007.01497.x}}
@article{zahavi1975mate, title={Mate selection---{A} selection for a handicap}, author={Zahavi, Amotz}, journal={Journal of Theoretical Biology}, volume={53}, number={1}, pages={205--214}, year={1975}, doi={10.1016/0022-5193(75)90111-3}}
@article{grafen1990biological, title={Biological signals as handicaps}, author={Grafen, Alan}, journal={Journal of Theoretical Biology}, volume={144}, number={4}, pages={517--546}, year={1990}, doi={10.1016/S0022-5193(05)80088-8}}
@book{searcy2005evolution, title={The Evolution of Animal Communication: Reliability and Deception in Signaling Systems}, author={Searcy, William A. and Nowicki, Stephen}, publisher={Princeton University Press}, year={2005}, doi={10.1515/9781400835720}, note={DOI is for the e-book edition}}
@article{noble1999cooperation, title={Cooperation, Conflict and the Evolution of Communication}, author={Noble, Jason}, journal={Adaptive Behavior}, volume={7}, number={3-4}, pages={349--369}, year={1999}, doi={10.1177/105971239900700308}}
@article{clay2012food, title={Food-associated vocalizations in mammals and birds: what do these calls really mean?}, author={Clay, Zanna and Smith, Carolynn L. and Blumstein, Daniel T.}, journal={Animal Behaviour}, volume={83}, number={2}, pages={323--330}, year={2012}, doi={10.1016/j.anbehav.2011.12.008}}
@article{brown1991food, title={Food-sharing signals among socially foraging cliff swallows}, author={Brown, Charles R. and Brown, Mary Bomberger and Shaffer, Martin L.}, journal={Animal Behaviour}, volume={42}, number={4}, pages={551--564}, year={1991}, doi={10.1016/S0003-3472(05)80239-8}}
@article{elgar1986house, title={House sparrows establish foraging flocks by giving chirrup calls if the resources are divisible}, author={Elgar, Mark A.}, journal={Animal Behaviour}, volume={34}, pages={169--174}, year={1986}, doi={10.1016/0003-3472(86)90020-5}}
@article{mine2022vocal, title={Vocal signals facilitate cooperative hunting in wild chimpanzees}, author={Mine, Joseph G. and Slocombe, Katie E. and Willems, Erik P. and Gilby, Ian C. and Yu, Miranda and Emery Thompson, Melissa and Muller, Martin N. and Wrangham, Richard W. and Townsend, Simon W. and Machanda, Zarin P.}, journal={Science Advances}, volume={8}, number={30}, pages={eabo5553}, year={2022}, doi={10.1126/sciadv.abo5553}}
@article{boesch1994cooperative, title={Cooperative hunting in wild chimpanzees}, author={Boesch, Christophe}, journal={Animal Behaviour}, volume={48}, number={3}, pages={653--667}, year={1994}, doi={10.1006/anbe.1994.1285}}
@article{gilby2015impact, title={`Impact hunters' catalyse cooperative hunting in two wild chimpanzee communities}, author={Gilby, Ian C. and Machanda, Zarin P. and Mjungu, Deus C. and Rosen, Jeremiah and Muller, Martin N. and Pusey, Anne E. and Wrangham, Richard W.}, journal={Philosophical Transactions of the Royal Society B: Biological Sciences}, volume={370}, number={1683}, pages={20150005}, year={2015}, doi={10.1098/rstb.2015.0005}}
@article{tennie2008meat, title={The meat-scrap hypothesis: small quantities of meat may promote cooperative hunting in wild chimpanzees (\textit{Pan troglodytes})}, author={Tennie, Claudio and Gilby, Ian C. and Mundry, Roger}, journal={Behavioral Ecology and Sociobiology}, volume={63}, number={3}, pages={421--431}, year={2008}, doi={10.1007/s00265-008-0676-3}}
@article{packer1988evolution, title={The Evolution of Cooperative Hunting}, author={Packer, Craig and Ruttan, Lore}, journal={The American Naturalist}, volume={132}, number={2}, pages={159--198}, year={1988}, doi={10.1086/284844}}
@article{heinrich1991ravens, title={Do common ravens yell because they want to attract others?}, author={Heinrich, B. and Marzluff, J. M.}, journal={Behavioral Ecology and Sociobiology}, volume={28}, number={1}, pages={13--21}, year={1991}, doi={10.1007/BF00172134}}
@article{sherman2002honeybee, title={Honeybee colonies achieve fitness through dancing}, author={Sherman, Gavin and Visscher, P. Kirk}, journal={Nature}, volume={419}, number={6910}, pages={920--922}, year={2002}, doi={10.1038/nature01127}}
@article{hamilton1964a, title={The genetical evolution of social behaviour. {I}}, author={Hamilton, W. D.}, journal={Journal of Theoretical Biology}, volume={7}, number={1}, pages={1--16}, year={1964}, doi={10.1016/0022-5193(64)90038-4}}
@article{hamilton1964b, title={The genetical evolution of social behaviour. {II}}, author={Hamilton, W. D.}, journal={Journal of Theoretical Biology}, volume={7}, number={1}, pages={17--52}, year={1964}, doi={10.1016/0022-5193(64)90039-6}}
@article{west2007evolutionary, title={Evolutionary Explanations for Cooperation}, author={West, Stuart A. and Griffin, Ashleigh S. and Gardner, Andy}, journal={Current Biology}, volume={17}, number={16}, pages={R661--R672}, year={2007}, doi={10.1016/j.cub.2007.06.004}}
@article{west2007social, title={Social semantics: altruism, cooperation, mutualism, strong reciprocity and group selection}, author={West, S. A. and Griffin, A. S. and Gardner, A.}, journal={Journal of Evolutionary Biology}, volume={20}, number={2}, pages={415--432}, year={2007}, doi={10.1111/j.1420-9101.2006.01258.x}}
@article{cluttonbrock2002breeding, title={Breeding Together: Kin Selection and Mutualism in Cooperative Vertebrates}, author={Clutton-Brock, Tim}, journal={Science}, volume={296}, number={5565}, pages={69--72}, year={2002}, doi={10.1126/science.296.5565.69}}
@article{cluttonbrock2009cooperation, title={Cooperation between non-kin in animal societies}, author={Clutton-Brock, Tim}, journal={Nature}, volume={462}, number={7269}, pages={51--57}, year={2009}, doi={10.1038/nature08366}}
@book{skyrms2003stag, title={The Stag Hunt and the Evolution of Social Structure}, author={Skyrms, Brian}, publisher={Cambridge University Press}, year={2003}, doi={10.1017/CBO9781139165228}}
@article{west2002cooperation, title={Cooperation and Competition Between Relatives}, author={West, Stuart A. and Pen, Ido and Griffin, Ashleigh S.}, journal={Science}, volume={296}, number={5565}, pages={72--75}, year={2002}, doi={10.1126/science.1065507}}
@article{taylor1992altruism, title={Altruism in viscous populations --- an inclusive fitness model}, author={Taylor, P. D.}, journal={Evolutionary Ecology}, volume={6}, number={4}, pages={352--356}, year={1992}, doi={10.1007/BF02270971}}
@article{kanwal2022population, title={Population viscosity promotes altruism under density-dependent dispersal}, author={Kanwal, Jasmeen and Gardner, Andy}, journal={Proceedings of the Royal Society B: Biological Sciences}, volume={289}, number={1970}, pages={20212668}, year={2022}, doi={10.1098/rspb.2021.2668}}
@article{borofsky2024cultural, title={Cultural transmission, competition for prey, and the evolution of cooperative hunting}, author={Borofsky, Talia and Feldman, Marcus W. and Ram, Yoav}, journal={Theoretical Population Biology}, volume={156}, pages={12--21}, year={2024}, doi={10.1016/j.tpb.2023.12.005}}
@incollection{ray1991approach, title={An Approach to the Synthesis of Life}, author={Ray, Thomas S.}, booktitle={Artificial Life {II}}, editor={Langton, C. G. and Taylor, C. and Farmer, J. D. and Rasmussen, S.}, series={SFI Studies in the Sciences of Complexity}, publisher={Addison-Wesley}, pages={371--408}, year={1991}, note={Volume number: X on the title page, XI on the author's site}}
@incollection{yaeger1994polyworld, title={Computational Genetics, Physiology, Metabolism, Neural Systems, Learning, Vision, and Behavior or {PolyWorld}: Life in a New Context}, author={Yaeger, Larry}, booktitle={Artificial Life {III}}, publisher={Addison-Wesley}, pages={263--298}, year={1994}, note={TODO: booktitle, publisher, pages and year not verified}}
@article{lenski2003evolutionary, title={The evolutionary origin of complex features}, author={Lenski, Richard E. and Ofria, Charles and Pennock, Robert T. and Adami, Christoph}, journal={Nature}, volume={423}, number={6936}, pages={139--144}, year={2003}, doi={10.1038/nature01568}}
@misc{suarez2019neural, title={Neural {MMO}: A Massively Multiagent Game Environment for Training and Evaluating Intelligent Agents}, author={Suarez, Joseph and Du, Yilun and Isola, Phillip and Mordatch, Igor}, year={2019}, eprint={1903.00784}, archivePrefix={arXiv}}
@inproceedings{hamon2023eco, title={Eco-evolutionary Dynamics of Non-episodic Neuroevolution in Large Multi-agent Environments}, author={Hamon, Gautier and Nisioti, Eleni and Moulin-Frier, Cl{\'e}ment}, booktitle={Genetic and Evolutionary Computation Conference Companion (GECCO '23 Companion)}, pages={143--146}, year={2023}, doi={10.1145/3583133.3590703}}
@incollection{taylordavies2025emergent, title={Emergent Kin Selection of Altruistic Feeding via Non-episodic Neuroevolution}, author={Taylor-Davies, Max and Hamon, Gautier and Boulet, Timoth{\'e} and Moulin-Frier, Cl{\'e}ment}, booktitle={Lecture Notes in Computer Science}, pages={496--509}, year={2025}, doi={10.1007/978-3-031-90062-4_31}}
@misc{bejjani2025emergence, title={The Emergence of Complex Behavior in Large-Scale Ecological Environments}, author={Bejjani, Joseph and Van Amburg, Chase and Wang, Chengrui and Su, Chloe Huangyuan and Pratt, Sarah M. and Mazloumi, Yasin and Khoshnevis, Naeem and Kakade, Sham M. and Brantley, Kiant{\'e} and Walsman, Aaron}, year={2025}, eprint={2510.18221}, archivePrefix={arXiv}}
@article{reggia2001conditions, title={Conditions Enabling the Evolution of Inter-Agent Signaling in an Artificial World}, author={Reggia, James A. and Schulz, Reiner and Wilkinson, Gerald S. and Uriagereka, Juan}, journal={Artificial Life}, volume={7}, number={1}, pages={3--32}, year={2001}, doi={10.1162/106454601300328007}}
@article{wagner2003progress, title={Progress in the Simulation of Emergent Communication and Language}, author={Wagner, Kyle and Reggia, James A. and Uriagereka, Juan and Wilkinson, Gerald S.}, journal={Adaptive Behavior}, volume={11}, number={1}, pages={37--69}, year={2003}, doi={10.1177/10597123030111003}}
@incollection{ackley1994altruism, title={Altruism in the Evolution of Communication}, author={Ackley, David H. and Littman, Michael L.}, booktitle={Artificial Life {IV}}, publisher={MIT Press}, pages={33--41}, year={1994}, doi={10.7551/mitpress/1428.003.0008}}
@article{floreano2007evolutionary, title={Evolutionary Conditions for the Emergence of Communication in Robots}, author={Floreano, Dario and Mitri, Sara and Magnenat, St{\'e}phane and Keller, Laurent}, journal={Current Biology}, volume={17}, number={6}, pages={514--519}, year={2007}, doi={10.1016/j.cub.2007.01.058}}
@article{mitri2009evolution, title={The evolution of information suppression in communicating robots with conflicting interests}, author={Mitri, Sara and Floreano, Dario and Keller, Laurent}, journal={Proceedings of the National Academy of Sciences}, volume={106}, number={37}, pages={15786--15790}, year={2009}, doi={10.1073/pnas.0903152106}}
@article{mitri2011relatedness, title={Relatedness influences signal reliability in evolving robots}, author={Mitri, Sara and Floreano, Dario and Keller, Laurent}, journal={Proceedings of the Royal Society B: Biological Sciences}, volume={278}, number={1704}, pages={378--383}, year={2011}, doi={10.1098/rspb.2010.1407}}
@article{torney2011signalling, title={Signalling and the Evolution of Cooperative Foraging in Dynamic Environments}, author={Torney, Colin J. and Berdahl, Andrew and Couzin, Iain D.}, journal={PLoS Computational Biology}, volume={7}, number={9}, pages={e1002194}, year={2011}, doi={10.1371/journal.pcbi.1002194}}
@inproceedings{rawal2012evolution, title={Evolution of a Communication Code in Cooperative Tasks}, author={Rawal, Aditya and Rajagopalan, Padmini and Miikkulainen, Risto and Holekamp, Kay}, booktitle={Artificial Life 13}, pages={243--250}, year={2012}, doi={10.7551/978-0-262-31050-5-ch033}}
@article{bernard2023evolution, title={The evolution of behavioral cues and signaling in displaced communication}, author={Bernard, Arthur and Wischmann, Steffen and Floreano, Dario and Keller, Laurent}, journal={PLoS Computational Biology}, volume={19}, number={3}, pages={e1010487}, year={2023}, doi={10.1371/journal.pcbi.1010487}}
@misc{cope2024mimicry, title={Mimicry and the Emergence of Cooperative Communication}, author={Cope, Dylan and McBurney, Peter}, year={2024}, eprint={2405.16622}, archivePrefix={arXiv}, note={Accepted at ALIFE 2024}}
@article{tsutsui2024collaborative, title={Collaborative hunting in artificial agents with deep reinforcement learning}, author={Tsutsui, Kazushi and Tanaka, R. and Takeda, K. and Fujii, K.}, journal={eLife}, volume={13}, pages={e85694}, year={2024}, doi={10.7554/eLife.85694}}
@misc{piriyajitakonkij2025grunts, title={From Grunts to Lexicons: Emergent Language from Cooperative Foraging}, author={Piriyajitakonkij, Maytus and Charakorn, Rujikorn and Tao, Weicheng and Pan, Wei and Sun, Mingfei and Tan, Cheston and Zhang, Mengmi}, year={2025}, eprint={2505.12872}, archivePrefix={arXiv}}
@article{gomez1997incremental, title={Incremental Evolution of Complex General Behavior}, author={Gomez, Faustino and Miikkulainen, Risto}, journal={Adaptive Behavior}, volume={5}, number={3-4}, pages={317--342}, year={1997}, doi={10.1177/105971239700500305}}
@inproceedings{bengio2009curriculum, title={Curriculum learning}, author={Bengio, Yoshua and Louradour, J{\'e}r{\^o}me and Collobert, Ronan and Weston, Jason}, booktitle={Proceedings of the 26th Annual International Conference on Machine Learning}, pages={41--48}, year={2009}, doi={10.1145/1553374.1553380}}
@inproceedings{wang2019poet, title={{POET}}, author={Wang, Rui and Lehman, Joel and Clune, Jeff and Stanley, Kenneth O.}, booktitle={Proceedings of the Genetic and Evolutionary Computation Conference}, pages={142--151}, year={2019}, doi={10.1145/3321707.3321799}, note={Subtitle not in the Crossref record; extended version arXiv:1901.01753}}
@misc{leibo2019autocurricula, title={Autocurricula and the Emergence of Innovation from Social Interaction: A Manifesto for Multi-Agent Intelligence Research}, author={Leibo, Joel Z. and Hughes, Edward and Lanctot, Marc and Graepel, Thore}, year={2019}, eprint={1903.00742}, archivePrefix={arXiv}}
@inproceedings{baker2020emergent, title={Emergent Tool Use From Multi-Agent Autocurricula}, author={Baker, Bowen and Kanitscheider, Ingmar and Markov, Todor and Wu, Yi and Powell, Glenn and McGrew, Bob and Mordatch, Igor}, booktitle={International Conference on Learning Representations (ICLR)}, year={2020}, note={arXiv:1909.07528}}
@article{hurlbert1984pseudoreplication, title={Pseudoreplication and the Design of Ecological Field Experiments}, author={Hurlbert, Stuart H.}, journal={Ecological Monographs}, volume={54}, number={2}, pages={187--211}, year={1984}, doi={10.2307/1942661}}
@article{wilcoxon1945individual, title={Individual Comparisons by Ranking Methods}, author={Wilcoxon, Frank}, journal={Biometrics Bulletin}, volume={1}, number={6}, pages={80}, year={1945}, doi={10.2307/3001968}, note={First page only; end page not verified}}
@article{lenski1991longterm, title={Long-Term Experimental Evolution in \textit{Escherichia coli}. {I}. Adaptation and Divergence During 2,000 Generations}, author={Lenski, Richard E. and Rose, Michael R. and Simpson, Suzanne C. and Tadler, Scott C.}, journal={The American Naturalist}, volume={138}, number={6}, pages={1315--1341}, year={1991}, doi={10.1086/285289}}
@article{wiser2015comparison, title={A Comparison of Methods to Measure Fitness in \textit{Escherichia coli}}, author={Wiser, Michael J. and Lenski, Richard E.}, journal={PLOS ONE}, volume={10}, number={5}, pages={e0126210}, year={2015}, doi={10.1371/journal.pone.0126210}}
```

BibTeX のうち `yaeger1994polyworld` は掲載情報が未確認のため、TODO を解消してから使ってください。このブロックは TeX でのコンパイルを試していません。