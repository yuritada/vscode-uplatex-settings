# 引用文献の記録 (原稿 1-3)

本文で引用した 42 件。番号は原稿 1-3 の参考文献の番号と同じ。うち 22 件は PDF を読んだ (内容は `literature_summary/literature_summary.pdf`)。残る 20 件は Web 上の本文、要旨、書誌で確認したもので、範囲は各項目に書いた。

引用しなかった文献も含む 12/29 の調査の全文は `research/` にある。取得した PDF は `literature_pdf/` (Git には入れない)。

## 注意が要る書誌

- Wagner 2000: 原文を読んでいない。本研究に最も近いので、提出前に必ず原文を入手する。
- Ackley & Littman: Crossref は pp. 33–41、本文の印字は 41–48 (最初のページは番号なし)。印字に合わせて 40–48 とした。
- Taylor-Davies ら: LNCS の巻番号は未確認。
- Lazaridou ら 2017: PDF は「ICLR 2017 に投稿中」。別の総説の文献欄は ICLR 2017 Conference Track とする。公式ページで確認できていないので arXiv として引用した。
- Cope & McBurney 2024: ALIFE 2024 に採録と PDF にある。会議録のページと DOI は未確認。
- arXiv:2005.11580 (協調狩猟の人工生命) は著者が取り下げているので引用しない。

### [1] Learning to Communicate with Deep Multi-Agent Reinforcement Learning

- キー: `foerster2016learning`
- 著者: Foerster, Jakob N.; Assael, Yannis M.; de Freitas, Nando; Whiteson, Shimon
- 公開元・年: Advances in Neural Information Processing Systems, 2016
- URL: https://proceedings.neurips.cc/paper/2016/hash/c7635bfd99248a2cdef8249ef7bfbef4-Abstract.html
- DOI: なし (または未確認)
- 確認日: 2026-12-30
- 引用箇所: はじめに
- **PDF で読んだ範囲 (12/30): 全文（付録を含む）**。内容は要約集の 24 番。関連性: 共通の報酬と通信路を通した誤差逆伝播で通信を獲得させる代表例であり、どちらも使わない本研究との対比になる。この論文は、有用なメッセージを送っても受け手が正しく解釈して行動しなければ報酬が得られず、送信と解釈がそろうことを探索で見つけるのは難しいと指摘する（p.3-4）。本研究が、音への接近を先に獲得させてから発声を進化させる理由と、同じ種類の困難である。違いは、本研究では個体の学習がなく、生死と繁殖による選択だけで重みが変わる点である。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **26. Foerster, J. N.; Assael, Y. M.; de Freitas, N.; Whiteson, S. "Learning to Communicate with Deep Multi-Agent Reinforcement Learning."** NeurIPS 29, 2016。（公式ページの第2著者表記はIoannis Alexandros Assael）
  > - URL：https://proceedings.neurips.cc/paper/2016/hash/c7635bfd99248a2cdef8249ef7bfbef4-Abstract.html ／ arXiv:1605.06676。[抜]
  > - 結果：RIALとDIALを提案し、後者は通信路を通して誤差を逆伝播する（要旨）。完全協力で報酬を共有する（§4）。
  > - 差：共有報酬と集中学習。本研究の対極。

### [2] Multi-Agent Cooperation and the Emergence of (Natural) Language

- キー: `lazaridou2017multi`
- 著者: Lazaridou, Angeliki; Peysakhovich, Alexander; Baroni, Marco
- 公開元・年: arXiv, 2017
- URL: https://arxiv.org/abs/1612.07182
- DOI: なし (または未確認)
- 確認日: 2026-12-30
- 引用箇所: はじめに
- **PDF で読んだ範囲 (12/30): 全文**。内容は要約集の 26 番。関連性: 送り手と受け手が同じ利得を受け取るため、通信の成功がそのまま報酬になる研究の典型例である。本研究では通信の成功に報酬はなく、呼び手と聞き手はそれぞれ自分の生存と繁殖によって選択される。この論文は多数の対象を記号で区別するが、本研究で得られたのは1種類の呼び声である。環境の条件が通信の性質を変えるという問いの立て方は共通する。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **28. Lazaridou, A.; Peysakhovich, A.; Baroni, M. "Multi-Agent Cooperation and the Emergence of (Natural) Language."** arXiv:1612.07182, 2017。
  > - URL：https://arxiv.org/pdf/1612.07182 。[抜]
  > - 結果：画像の参照ゲームで送信者と受信者が記号体系を学ぶ（要旨）。正解なら双方が1点を得る（§2）。
  > - 差：通信の成功が報酬そのもの。
  > - 注意：PDFの表記は「Under review at ICLR 2017」。採録は公式ページで未確認。

### [3] Emergence of Grounded Compositional Language in Multi-Agent Populations

- キー: `mordatch2018emergence`
- 著者: Mordatch, Igor; Abbeel, Pieter
- 公開元・年: Proceedings of the AAAI Conference on Artificial Intelligence, 2018
- URL: https://doi.org/10.1609/aaai.v32i1.11492
- DOI: 10.1609/aaai.v32i1.11492
- 確認日: 2026-12-30
- 引用箇所: はじめに
- **PDF で読んだ範囲 (12/30): 全文（付録を含む）**。内容は要約集の 28 番。関連性: 2次元の空間で個体が動きながら信号を発し、発話に費用がある点は本研究と似ている。大きな違いは、この論文では全員が同じ方策と共通の報酬を持ち、通信を助ける補助報酬もあるのに対し、本研究では個体ごとに遺伝子が異なり、通信への報酬も学習もない点である。この論文では複数の記号と構成性が得られたが、本研究で得られたのは1種類の呼び声である。環境の条件が通信の形を決めるという見方は共通する。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **29. Mordatch, I.; Abbeel, P. "Emergence of Grounded Compositional Language in Multi-Agent Populations."** AAAI 32(1), 2018. DOI: 10.1609/aaai.v32i1.11492。
  > - URL：https://aaai.org/papers/11492-emergence-of-grounded-compositional-language-in-multi-agent-populations/ ／ arXiv:1703.04908。[抜]
  > - 結果：2次元環境で構成的な記号列が現れ、通信不能時は指差しなどが現れる（要旨）。他者の目標予測に補助報酬を与え、明瞭な発話を促す（p. 5）。
  > - 差：共有報酬と補助報酬。

### [4] Emergent Multi-Agent Communication in the Deep Learning Era

- キー: `lazaridou2020emergent`
- 著者: Lazaridou, Angeliki; Baroni, Marco
- 公開元・年: arXiv, 2020
- URL: https://arxiv.org/abs/2006.02419
- DOI: なし (または未確認)
- 確認日: 2026-12-30
- 引用箇所: はじめに
- **PDF で読んだ範囲 (12/30): 全文（本文 p.1-17、文献欄 p.17-24）**。内容は要約集の 34 番。関連性: 深層学習による創発通信の多くが共有報酬と一致した利害を前提とすることを示し、本研究が報酬なしの選択を扱う位置付けを裏付ける。利害が一致しないと通信が保証されないという整理は、肉の分け方によって呼び手の取り分が変わる本研究の比較と問いが近い。ただし、この総説が扱うのは主に学習による獲得であり、出生と死亡による進化で協調狩猟の呼び声が育つ条件は論じていない。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **35. Lazaridou, A.; Baroni, M. "Emergent Multi-Agent Communication in the Deep Learning Era."** arXiv:2006.02419, 2020。
  > - URL：https://arxiv.org/pdf/2006.02419 。[抜] 要旨、§3.1。
  > - 結果：通信路を除いて成績が落ちても、通信の証明としては弱い。通信路の容量が学習を助けただけの可能性がある（p. 10）。
  > - 差：総説。評価方法の引用に使える。

### [5] The dilemma of Saussurean communication

- キー: `oliphant1996dilemma`
- 著者: Oliphant, Michael
- 公開元・年: Biosystems, 1996
- URL: https://doi.org/10.1016/0303-2647(95)01543-4
- DOI: 10.1016/0303-2647(95)01543-4
- 確認日: 2026-12-30
- 引用箇所: はじめに
- **PDF で読んだ範囲 (12/30): 全文（ページ画像で読んだ）**。内容は要約集の 21 番。関連性: 本研究の、肉の分け方で呼び手の得を変える比較に理論的な背景を与える。受け手だけが得をすると送信が定まらないという結果は、送り手側の利益を成立条件の候補とする見方に合う。一方、この論文は、子が親の近くにいる集団では直接の利益がなくても通信が進化することも示しており、同じく子が近くに生まれる本研究で血縁の効果を除けないという留保を支える。違いは、本研究では評価の表を与えず、狩りの結果を通じて利益が生じることである。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **8. Oliphant, M. "The dilemma of Saussurean communication."** Biosystems 37(1–2):31–38, 1996. DOI: 10.1016/0303-2647(95)01543-4。
  > - URL：https://langev.com/pdf/oliphant96theDilemma.pdf 。[抜] 要旨、§1–3.1、§3.2冒頭。
  > - 結果：選択圧が受信側だけにかかると通信は進化しない。反復相互作用と履歴依存の応答、または空間構造による血縁選択があれば進化する（要旨）。
  > - 本研究との差：身体や環境のない1ビットの抽象ゲーム。「呼ぶ個体の得」の理論的基準になる。

### [6] Cooperation, Conflict and the Evolution of Communication

- キー: `noble1999cooperation`
- 著者: Noble, Jason
- 公開元・年: Adaptive Behavior, 1999
- URL: https://doi.org/10.1177/105971239900700308
- DOI: 10.1177/105971239900700308
- 確認日: 2026-12-30
- 引用箇所: はじめに / 送り手の利益と血縁 / 成立の条件
- **PDF で読んだ範囲 (12/30): p.1-24（本文全体）。p.25 の参考文献は未読。文字抽出が文字化けするため、ページを画像にして読んだ**。内容は要約集の 22 番。関連性: 呼び手の取り分が減らない規則で呼び声が育ったという本研究の結果は、送り手にも利益が必要だという本論文の結論と向きが合う。本研究では利得を表で与えず、狩りと生死から利得が生じる点が異なる。また、本研究では獲物の音へ近づく反応を先に獲得させており、これは本論文の感覚の偏りの変種に近い状況である。序論には、大きな獲物を倒すために仲間を呼び集める捕食者が、双方に利益のある例として（Krebs と Dawkins の議論の紹介の中で）挙げられている（p.5）。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **9. Noble, J. "Cooperation, Conflict and the Evolution of Communication."** Adaptive Behavior 7(3–4):349–369, 1999. DOI: 10.1177/105971239900700308。
  > - URL：https://eprints.whiterose.ac.uk/id/eprint/1257/1/noblej3.pdf 。[抜] 要旨、著者版pp. 20–21。
  > - 結果：信号は双方の利益になる場合にのみ進化する（要旨）。共通利益があっても、常に肯定的に応答する非効率な安定状態に陥り得る（§5, p. 21）。
  > - 本研究との差：抽象ゲーム。後半の指摘は「無差別に呼ぶ・応じる」均衡の議論に使える。
  >
  > **6. Cooperation, Conflict and the Evolution of Communication** — Jason Noble. *Adaptive Behavior* 7(3–4):349–369, 1999. DOI 10.1177/105971239900700308
  > - URL：CR、OA。範囲：【抄録】
  > - 知見：ゲーム理論と進化シミュレーションから、信号は**双方の利益になる場合にのみ**進化することが示唆されます。利害が一致するほど安価な信号になります（抄録）。
  > - 関連性：「呼び手にも利益が要る」側の最も直接的な理論的支持です。Krebs & Dawkins (1984) の主張の二次確認元にもなります。

### [7] On the Pitfalls of Measuring Emergent Communication

- キー: `lowe2019pitfalls`
- 著者: Lowe, Ryan; Foerster, Jakob; Boureau, Y-Lan; Pineau, Joelle; Dauphin, Yann
- 公開元・年: Proceedings of the 18th International Conference on Autonomous Agents and Multiagent Systems, 2019
- URL: https://arxiv.org/abs/1903.05168
- DOI: なし (または未確認)
- 確認日: 2026-12-30
- 引用箇所: はじめに / カリキュラムと通信の測定 / 何が獲得されたか / 限界
- **PDF で読んだ範囲 (12/30): 全文（付録を含む）**。内容は要約集の 36 番。関連性: 本研究が、発声と状況の相関だけでなく、消音とシャッフルで協調と人口への影響を調べる理由を直接支える文献である。聞こえない世界で同じ祖先から同じ長さだけ進化させる対照は、通信の有無を最初から分けて比べるという勧め（p.9）に近い。違いとして、この論文は報酬による学習で費用のない離散メッセージを扱い、メッセージの置き換えも主に学習中に行う。本研究は選択だけで進化した費用のある連続値の声を扱い、進化した後に、その時点の声の値を個体の間で入れ替える。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **34. Lowe, R.; Foerster, J.; Boureau, Y.-L.; Pineau, J.; Dauphin, Y. "On the Pitfalls of Measuring Emergent Communication."** AAMAS 2019（pp. 693–701は二次情報）。
  > - URL：https://arxiv.org/pdf/1903.05168 。[抜] §1, 3, 5, 付録表。
  > - 結果：
  >   - 信号が発信者の観測や行動と関係する**positive signaling**と、受信者の行動を変える**positive listening**を区別する（§3.1）。
  >   - メッセージを**ランダムなものに置き換えて**も前者の指標は残る。前者だけでは通信の証拠にならない（§5.1, 表2）。
  >   - 因果的影響の指標CICを提案する（§1, 3.3）。
  > - 差：行列ゲームの深層RL。シャッフル対照の方法論的根拠になる。

### [8] Evolution of Communication in Artificial Organisms

- キー: `werner1992evolution`
- 著者: Werner, Gregory M.; Dyer, Michael G.
- 公開元・年: Artificial Life II, 1991
- URL: https://langev.com/pdf/werner92evolutionOf.pdf
- DOI: なし (または未確認)
- 確認日: 2026-12-30
- 引用箇所: 進化による通信の創発
- **PDF で読んだ範囲 (12/30): 全文（見開きのページ画像で読んだ）**。内容は要約集の 6 番。関連性: 通信に報酬を与えず、生殖の成否だけで送り手と受け手が共に進化する点と、聞こえない対照を置く点が、本研究の直接の先例である。違いは、課題が 2 個体の配偶者探しで、信号が通じれば双方が得をすることと、死亡が無作為で個体数が一定なことである。本研究では、生存と繁殖の両方が選択として働き、3 体以上での肉の分け方が呼び手の得を左右する。方言や信号の種類の進化は、呼び声が 1 種類にとどまる本研究にはない結果である。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **1. Werner, G. M.; Dyer, M. G. "Evolution of Communication in Artificial Organisms."** Artificial Life II, pp. 659–687。DOIは見つからず。
  > - URL：https://langev.com/pdf/werner92evolutionOf.pdf （スキャン画像）。[抜] pp. 662–667。
  > - 結果：
  >   - 雌は雄を見て音を出し、盲目の雄は音だけを聞く。再帰型ネットが進化する（pp. 662–663）。
  >   - 出会うと交配し、子2体が無作為に選ばれた既存2体と置き換わる。著者は世代が重複する非同期GA（XGA）と呼ぶ（p. 663）。
  >   - 音を雄の入力に渡さない対照がある（p. 665）。
  > - 本研究との差：配偶者探索で、双方に利益がある。環境は通信が有利になるよう設計されている。
  > - 注意：年はlangevとPDF名が1992、他文献の引用は1991。出版社ページは未確認。

### [9] The Emergence of a `Language' in an Evolving Population of Neural Networks

- キー: `cangelosi1998emergence`
- 著者: Cangelosi, Angelo; Parisi, Domenico
- 公開元・年: Connection Science, 1998
- URL: https://doi.org/10.1080/095400998116512
- DOI: 10.1080/095400998116512
- 確認日: 2026-12-30
- 引用箇所: 進化による通信の創発
- **PDF で読んだ範囲 (12/30): 本文全文 p.1-14（図の画像そのものは見ておらず、図はキャプションと本文の説明による。参考文献一覧は要約の対象外）**。内容は要約集の 9 番。関連性: 採餌のための信号がニューラルネットの集団に進化した初期の例であり、送り手に直接の得がなくても信号が生じる道筋を示す点で、送り手の利益を扱う本研究と関わる。違いは、送り手が設計者によって必ず隣に置かれ、信号を出すかどうかや送り手の費用が問題にならないこと (p.6-7)、世代ごとにエネルギーの順位で選抜すること (p.5)、協力の必要な獲物がないことである。本研究では、肉の分け方によって、呼ぶことが送り手自身の取り分に影響する。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **18. Cangelosi, A.; Parisi, D. "The Emergence of a 'Language' in an Evolving Population of Neural Networks."** Connection Science 10(2):83–97, 1998. DOI: 10.1080/095400998116512。
  > - URL：https://langev.com/pdf/cangelosi98theEmergence.pdf （著者版）。[抜]
  > - 結果：
  >   - キノコの信号は直接の進化圧なしに、知覚的分類能力の副産物として進化する（要旨）。
  >   - 言語なしの集団より平均エネルギーが高い（§3）。
  > - 本研究との差：エネルギー上位20体が5子ずつ残す1000世代のGA（§2）。発信者は無作為に配置される。

### [10] Evolving Communication without Dedicated Communication Channels

- キー: `quinn2001evolving`
- 著者: Quinn, Matt
- 公開元・年: Advances in Artificial Life, 2001
- URL: https://doi.org/10.1007/3-540-44811-X_38
- DOI: 10.1007/3-540-44811-X_38
- 確認日: 2026-12-30
- 引用箇所: 進化による通信の創発
- **PDF で読んだ範囲 (12/30): 本文全文 p.1-10（図の画像そのものは見ておらず、図はキャプションと本文の説明による。参考文献一覧は要約の対象外）**。内容は要約集の 10 番。関連性: 先に別の働きで獲得された反応が、後から通信の土台になるという点は、本研究の、獲物の音への接近から仲間の声への接近へ移る流れと共通する。違いは、本研究が声という通信用の出力と入力を最初から与えていることで、これはこの論文が批判する設定に当たる。そのため本研究は、通信路そのものの起源を説明するものではない。また、この論文は組で同じ得点を与えて世代ごとに選抜し、利害の対立がない (p.4) のに対し、本研究は肉の分け方で送り手の損得を変える。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **19. Quinn, M. "Evolving Communication without Dedicated Communication Channels."** ECAL 2001 (Advances in Artificial Life, LNCS), pp. 357–366. DOI: 10.1007/3-540-44811-X_38。
  > - URL：https://langev.com/pdf/quinn01evolvingCommunication.pdf 。[抜] pp. 357–365。
  > - 結果：専用通信路なしで、近接センサと移動から役割分担の信号が進化する。30試行中27で成功（p. 361）。非通信的な行動が起源になる（pp. 364–365）。
  > - 本研究との差：ペアが同じ得点を受け取り利害対立がない（p. 360）。

### [11] The evolution of behavioral cues and signaling in displaced communication

- キー: `bernard2023evolution`
- 著者: Bernard, Arthur; Wischmann, Steffen; Floreano, Dario; Keller, Laurent
- 公開元・年: PLOS Computational Biology, 2023
- URL: https://doi.org/10.1371/journal.pcbi.1010487
- DOI: 10.1371/journal.pcbi.1010487
- 確認日: 2026-12-30
- 引用箇所: 進化による通信の創発
- **PDF で読んだ範囲 (12/30): 本文全文 p.1-15（図の画像そのものは見ておらず、図はキャプションと本文の説明による。参考文献一覧は要約の対象外）**。内容は要約集の 11 番。関連性: 本研究で、獲物の音への接近を先に獲得させ、その後に仲間の声へ置き換えた流れは、既にある反応や行動が通信の土台になるという点で近い。ただし、この論文で土台になったのは送り手の動きという手がかりであり、本研究では受け手の既存の反応である。また、この論文は設計者の決めた成績で選抜し、送り手と受け手を別の群として進化させるのに対し、本研究は出生と死亡が続く一つの集団で、協調狩猟への呼び寄せを扱う。信号の要素を一つずつ壊して成績の低下を見る試験は、信号シャッフル対照と考え方が近い。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **23. Bernard, A.; Wischmann, S.; Floreano, D.; Keller, L. "The evolution of behavioral cues and signaling in displaced communication."** PLOS Computational Biology 19(3):e1010487, 2023. DOI: 10.1371/journal.pcbi.1010487。
  > - URL：https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1010487 。[抜] pp. 1–9。
  > - 結果：
  >   - 信号の振幅ではなく、開始の遅れと持続時間が使われる。後者のほうが効率は低いが、早く進化する（pp. 7–9）。
  >   - 受信値を0に固定した対照（p. 3）と、時間情報を壊す介入（図5, p. 7）がある。
  > - 本研究との差：送受信ペアのGAで、受信者の採餌成績をペアの評価に使う。**介入実験の設計として近い**。
  >
  > **43. The evolution of behavioral cues and signaling in displaced communication** — Arthur Bernard; Steffen Wischmann; Dario Floreano; Laurent Keller. *PLoS Computational Biology* 19(3):e1010487, 2023. DOI 10.1371/journal.pcbi.1010487
  > - URL：OA、https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10079217/fullTextXML
  > - 範囲：【本文一部】抄録、方法の一部、考察の一部
  > - 知見：通信は、まず非通信的な手がかりから儀式化を経て進化しました。より効率のよい信号は、出現に長い世代がかかるため進化しませんでした（抄録）。
  > - 関連性：進化的到達可能性の実例です。

### [12] On The Evolutionary Origin of Symbolic Communication

- キー: `grouchy2016evolutionary`
- 著者: Grouchy, Paul; D'Eleuterio, Gabriele M. T.; Christiansen, Morten H.; Lipson, Hod
- 公開元・年: Scientific Reports, 2016
- URL: https://doi.org/10.1038/srep34615
- DOI: 10.1038/srep34615
- 確認日: 2026-12-30
- 引用箇所: 進化による通信の創発
- **PDF で読んだ範囲 (12/30): 本文全文 p.1-8（図の画像そのものは見ておらず、図はキャプションと本文の説明による。参考文献一覧は要約の対象外）。補足資料は手元になく、確認できない**。内容は要約集の 12 番。関連性: 適応度関数を置かず、繁殖の成否だけで通信が進化する点で、本研究の「自然選択だけ」という立場に近い先行例である。違いは、課題が配偶者との出会いで、協調狩猟や獲物の分配がなく、死亡が無作為に選ばれる点である (p.2)。脳はニューラルネットではなく、進化する数式である。通信を切った条件と比べているが、信号のシャッフルを使ったという記述は確認できない。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **5. Grouchy, P.; D'Eleuterio, G. M. T.; Christiansen, M. H.; Lipson, H. "On The Evolutionary Origin of Symbolic Communication."** Scientific Reports 6:34615, 2016. DOI: 10.1038/srep34615。
  > - URL：https://papers.creativemachineslab.com/2016%20-%20On%20The%20Evolutionary%20Origin%20of%20Symbolic%20Communication.pdf 。[全] pp. 1–7前半。
  > - 結果：
  >   - 目的関数も離散世代もない。近接で繁殖し、出生ごとに1体が無作為に死ぬ（p. 2）。
  >   - 100試行中99で指標的通信、うち9で記号的通信が進化した（p. 5, 表1）。
  >   - 受信を0に固定した対照10試行では繁殖率が大幅に低い（表1）。
  > - 本研究との差：配偶者探索で利害対立がない（p. 2）。制御器は進化する数式で、ニューラルネットではない。

### [13] Emergence of Swarming Behavior: Foraging Agents Evolve Collective Motion Based on Signaling

- キー: `witkowski2016emergence`
- 著者: Witkowski, Olaf; Ikegami, Takashi
- 公開元・年: PLOS ONE, 2016
- URL: https://doi.org/10.1371/journal.pone.0152756
- DOI: 10.1371/journal.pone.0152756
- 確認日: 2026-12-30
- 引用箇所: 進化による通信の創発 / 本研究の位置付け
- **PDF で読んだ範囲 (12/30): 本文全文 p.1-24（図の画像そのものは見ておらず、図はキャプションと本文の説明による。参考文献一覧は要約の対象外）**。内容は要約集の 13 番。関連性: 送信と受信がともにニューラルネットの重みとして進化し、生死の続く集団で働く点で、本研究に近い。違いは、無性の複製であること、子が無作為な位置に置かれること、信号の働きが群れの形成と資源の周りへの集合であり、協力しないと得られない獲物への呼び寄せではないことである。対照は信号を切るもので (p.9)、声の量の分布を保つシャッフルではない。黙る個体が広がった実験 (p.16) は、呼ぶ費用とただ乗りを論じるときの比較材料になる。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **6. Witkowski, O.; Ikegami, T. "Emergence of Swarming Behavior: Foraging Agents Evolve Collective Motion Based on Signaling."** PLOS ONE 11(4):e0152756, 2016. DOI: 10.1371/journal.pone.0152756。
  > - URL：https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0152756 。[抜] pp. 1–9。
  > - 結果：
  >   - エネルギーが閾値に達すると複製し、尽きると除去される。再帰型ネットと信号コストを持つ（pp. 3, 5–7）。
  >   - 見えない資源を探すうちに信号による群れが進化する。信号を切ると群れは崩れる（pp. 4, 9）。
  > - 本研究との差：3次元で、協調狩猟も獲物の分配もない。人口はコスト調整で150〜250に誘導される（p. 7）。対照は消音。

### [14] 進化言語学の手法による人工生命における語彙の発生

- キー: `koyama2014`
- 著者: 小山 寛人; 佐藤 晴彦; 小山 聡; 栗原 正仁
- 公開元・年: 情報処理北海道シンポジウム2014, 2014
- URL: https://hokkaido.ipsj.or.jp/info2014/papers/10/HirotoKoyamaInfoHokkaido2014ver2.pdf
- DOI: なし (または未確認)
- 確認日: 2026-12-29
- 引用箇所: 進化による通信の創発
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > 3. **進化言語学の手法による人工生命における語彙の発生**(情報処理北海道シンポジウム2014)
  >    - 著者: 小山寛人、佐藤晴彦、小山聡、栗原正仁
  >    - URL: https://hokkaido.ipsj.or.jp/info2014/papers/10/HirotoKoyamaInfoHokkaido2014ver2.pdf
  >    - 読んだ範囲: 全文6ページ
  >    - 関連性: **最も直接的な先行研究。** 餌を探す10体のNNをGAで3万世代進化させて発話を観察したが、多くは「非常に限定的」な言語だった。原因の一つに、言語の使用が適応的でない可能性を挙げており(6.1節)、通信の成立条件という問いの動機付けに使える。

### [15] 音声コミュニケーションの起源に対する仮想生物進化アプローチ

- キー: `suzuki2022`
- 著者: 鈴木 麗璽; 関 崚平; 坂野 孝広; 河合 恒輝; 有田 隆也
- 公開元・年: 人工知能, 2022
- URL: https://www.jstage.jst.go.jp/article/jjsai/37/1/37_35/_pdf/-char/ja
- DOI: なし (または未確認)
- 確認日: 2026-12-29
- 引用箇所: 進化による通信の創発
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > 4. **音声コミュニケーションの起源に対する仮想生物進化アプローチ**(人工知能 37巻1号、pp.35-42、2022)
  >    - 著者: 鈴木麗璽、関崚平、坂野孝広、河合恒輝、有田隆也
  >    - URL: https://www.jstage.jst.go.jp/article/jjsai/37/1/37_35/_pdf/-char/ja (DOIは未確認)
  >    - 読んだ範囲: 全文8ページ
  >    - 関連性: 音響相互作用と資源共有の進化。資源の共有半径によって結果が変わり、「適切な選択圧が重要」とする(3.2節)。肉の分配条件の議論と対比できる。

### [16] Cooperative Strategies and the Evolution of Communication

- キー: `wagner2000cooperative`
- 著者: Wagner, Kyle
- 公開元・年: Artificial Life, 2000
- URL: https://doi.org/10.1162/106454600568384
- DOI: 10.1162/106454600568384
- 確認日: 2026-12-30
- 引用箇所: 進化による通信の創発 / 本研究の位置付け
- 確認した範囲: Crossref に登録された要旨と、総説 (Wagner ら 2003, PDF p.15) の紹介だけ。**原文は未読**。表1 の「選択: 適応度」は、総説が信号の「適応度の費用」と書くことによる推定で、選択の方法は原文で確かめること。
- 関連性: 協力しないと取れない餌へ仲間を呼ぶ信号で、発信と応答の両方が進化する。本研究に最も近い。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **24. Wagner, K. "Cooperative Strategies and the Evolution of Communication."** Artificial Life 6(2):149–179, 2000. DOI: 10.1162/106454600568384。
  > - URL：https://api.openalex.org/works/doi:10.1162/106454600568384 。[要]
  > - 結果：協力の戦略は通信だけではない。個体密度が高い、または資源が乏しい場合を除き信号戦略が進化する（要旨）。
  > - 本研究との差：MacLennan & Burghardtの空間拡張。

### [17] Emerging communication and cooperation in evolving agent societies

- キー: `buzing2005emerging`
- 著者: Buzing, P. C.; Eiben, A. E.; Schut, M. C.
- 公開元・年: Journal of Artificial Societies and Social Simulation, 2005
- URL: https://www.jasss.org/8/1/2.html
- DOI: なし (または未確認)
- 確認日: 2026-12-29
- 引用箇所: 進化による通信の創発 / 本研究の位置付け
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **4. Buzing, P. C.; Eiben, A. E.; Schut, M. C. "Emerging communication and cooperation in evolving agent societies."** JASSS 8(1), 2, 2005。DOIは見つからず。
  > - URL：https://www.jasss.org/8/1/2.html 。[全]
  > - 結果：
  >   - 単独で食べられる量の上限CTで協力圧を操作する（§1.2, 3.7）。
  >   - 通信なしではCT=4の集団だけが存続し、通信ありでは5条件中4条件で存続する（§5.2–5.8）。
  >   - 協力圧が高いほど話す傾向が上がり、聞く傾向のほうが先に進化する（§5.6–5.10）。
  > - 本研究との差：
  >   - メッセージ内容と応答は組込み。通信コストはなく、発話は意図的でないと著者が明記（§1.7）。
  >   - 対照は通信の停止で、その条件では集団は進化しない（§5.2）。シャッフルはない。

### [18] Conditions Enabling the Evolution of Inter-Agent Signaling in an Artificial World

- キー: `reggia2001conditions`
- 著者: Reggia, James A.; Schulz, Reiner; Wilkinson, Gerald S.; Uriagereka, Juan
- 公開元・年: Artificial Life, 2001
- URL: https://doi.org/10.1162/106454601300328007
- DOI: 10.1162/106454601300328007
- 確認日: 2026-12-30
- 引用箇所: 進化による通信の創発 / 本研究の位置付け
- **PDF で読んだ範囲 (12/30): p.1-28 の本文と謝辞、p.28-30 の参考文献（全文）**。内容は要約集の 1 番。関連性: 生死のある世界で、餌場への呼び寄せの信号がどの条件で進化するかを調べた点で、本研究に近い先行研究である。本研究では、いつ声を出し、聞いてどう動くかがともにニューラルネットの重みとして進化し、黙って聞くだけの個体も生じ得る点が違う。対象も、1体で食べられる餌ではなく、2体以上でなければ倒せない獲物である。著者は、子を親以外の個体の近くに置けば空間の効果と血縁選択を分けられると提案しており（p.25）、本研究が今後の課題とする、子の出生位置を変える対照と考え方が近い。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **3. Reggia, J. A.; Schulz, R.; Wilkinson, G. S.; Uriagereka, J. "Conditions Enabling the Evolution of Inter-Agent Signaling in an Artificial World."** Artificial Life 7(1):3–32, 2001. DOI: 10.1162/106454601300328007。
  > - URL：https://langev.com/pdf/reggia01conditionsEnabling.pdf 。[全] pp. 3–31（一部は表示欠落）。
  > - 結果：
  >   - 餌の信号は、餌場が少なく見つけにくく、1か所の量が多いときに最も進化する。小さい餌場では競争を招き抑制される（pp. 20–24, 28）。
  >   - トーナメントサイズ2では明示的適応度が選択に効かず、生存だけで決まる（pp. 9, 15）。
  >   - 親子の空間的近接は低密度でも信号を促進する。血縁選択と空間分離の効果は分離できていない（pp. 13, 27）。
  > - 本研究との差：
  >   - ゲノムは2ビットで、送受信が1遺伝子に結合し行動は固定規則。黙って聞くだけの個体は存在できない（pp. 8, 28）。
  >   - 協調狩猟はなく、人口はほぼ一定に保たれる。
  >
  > **35. Conditions Enabling the Evolution of Inter-Agent Signaling in an Artificial World** — James A. Reggia; Reiner Schulz; Gerald S. Wilkinson; Juan Uriagereka. *Artificial Life* 7(1):3–32, 2001. DOI 10.1162/106454601300328007
  > - URL：CR、OA。範囲：【抄録】と、下の 36 による詳しい紹介（pp.50–51）
  > - 知見：
  >   - 食物信号が最も進化しやすいのは、見つけにくく量の多い餌場です。
  >   - 親の選択と子の配置を近隣に限ると、信号全般が進化しやすくなります（抄録）。
  >   - 制約は、聞く個体は必ず呼ぶため、ただ乗りが不可能なことです（36 の p.50、警報コールについて）。
  > - 関連性：**必ず引用し、差分を明記すべき文献です。** 「大きく希少な資源」が効く点は、大型獲物の結果と整合します。

### [19] Progress in the Simulation of Emergent Communication and Language

- キー: `wagner2003progress`
- 著者: Wagner, Kyle; Reggia, James A.; Uriagereka, Juan; Wilkinson, Gerald S.
- 公開元・年: Adaptive Behavior, 2003
- URL: https://doi.org/10.1177/10597123030111003
- DOI: 10.1177/10597123030111003
- 確認日: 2026-12-30
- 引用箇所: 進化による通信の創発 / 送り手の利益と血縁 / 本研究の位置付け
- **PDF で読んだ範囲 (12/30): p.1-26（本文のほぼ全体）と p.30-33 の参考文献の一部と著者紹介。p.27-29 は未読**。内容は要約集の 19 番。関連性: 本研究は、この総説の分類では、世界の中で行動する個体の、構造を持たない信号の進化に当たる。対照実験が少なく、通信が生まれない条件の研究が必要だという指摘（p.25）は、聞こえない対照と、頭割りで呼び声が育たない条件を示した本研究の意義の根拠になる。特に p.15 で紹介される Wagner（2000）は、協力しなければ取れない餌へ仲間を呼ぶ信号が、発信と応答の両方の進化によって生じた研究で、本研究とかなり近い。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **25. Wagner, K.; Reggia, J. A.; Uriagereka, J.; Wilkinson, G. S. "Progress in the Simulation of Emergent Communication and Language."** Adaptive Behavior 11(1):37–69, 2003. DOI: 10.1177/10597123030111003。
  > - URL：https://science.umd.edu/faculty/wilkinson/Wagneretal03.pdf 。[抜] pp. 37–50の該当箇所。
  > - 結果：聞き手だけが得をする場合は空間制約が必要と整理する（p. 44）。餌・警戒・呼び寄せ信号の研究を表3にまとめる（p. 49）。
  > - 本研究との差：総説。
  >
  > **36. Progress in the Simulation of Emergent Communication and Language** — Kyle Wagner; James A. Reggia; Juan Uriagereka; Gerald S. Wilkinson. *Adaptive Behavior* 11(1):37–69, 2003. DOI 10.1177/10597123030111003
  > - URL：CR、OA、https://science.umd.edu/faculty/wilkinson/Wagneretal03.pdf
  > - 範囲：【本文一部】抄録、pp.49–51
  > - 知見：配偶と子の配置の空間的制約（血縁選択につながる）が、利他的な食物コールと警報コールの進化を促すことを "prominent finding" とします（p.51）。
  > - 関連性：**反例側の総説として最適です。**

### [20] Signalling and the Evolution of Cooperative Foraging in Dynamic Environments

- キー: `torney2011signalling`
- 著者: Torney, Colin J.; Berdahl, Andrew; Couzin, Iain D.
- 公開元・年: PLoS Computational Biology, 2011
- URL: https://doi.org/10.1371/journal.pcbi.1002194
- DOI: 10.1371/journal.pcbi.1002194
- 確認日: 2026-12-30
- 引用箇所: 送り手の利益と血縁 / 成立の条件
- **PDF で読んだ範囲 (12/30): 全文（p.1-10）。補足資料はPDFに含まれず未読**。内容は要約集の 5 番。関連性: 呼び手自身が、集めた仲間から後で利益を得るという仕組みは、呼ばないと倒せない獲物に仲間を呼ぶ本研究の状況と共通する。一方、本研究では食料が分け合われるため、仲間を呼ぶことで取り分が減る場合を直接比べている。発信と反応の規則が進化する点と、世代ごとの選抜ではなく生死と交配で集団が変わる点も異なる。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **15. Torney, C. J.; Berdahl, A.; Couzin, I. D. "Signalling and the Evolution of Cooperative Foraging in Dynamic Environments."** PLoS Computational Biology 7(9):e1002194, 2011. DOI: 10.1371/journal.pcbi.1002194。
  > - URL：https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1002194 。[抜] pp. 1–6。
  > - 結果：
  >   - 費用があっても、餌への呼び寄せは特定の環境で進化的に安定する（要旨）。
  >   - 周囲の同種密度が上がり、発信者自身が後で他者の信号から利益を得る（p. 5）。
  > - 本研究との差：行動は固定規則で2戦略のみ、ルーレット選択（pp. 3–4）。発信者利益の仕組みとして重要。
  >
  > **41. Signalling and the Evolution of Cooperative Foraging in Dynamic Environments** — Colin J. Torney; Andrew Berdahl; Iain D. Couzin. *PLoS Computational Biology* 7(9):e1002194, 2011. DOI 10.1371/journal.pcbi.1002194
  > - URL：CR、EP、https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3178622/fullTextXML
  > - 範囲：【本文一部】抄録、序論とモデルの一部、考察の大半
  > - 知見：
  >   - コストがあっても、勧誘信号は一定の環境で進化的に安定です（抄録）。
  >   - よく混ざった集団では、信号は発信者自身への直接の利点から理解すべきだとします（モデルの節）。
  >   - 侵入に耐えるには、発信戦略に発見者利得が必要だとします（考察）。
  > - 関連性：**本研究の主張に最も近い理論的支持です。** 信号個体が一定数で頭打ちになる点は、発声量が釣り合うという観察の解釈にも使えます。

### [21] The evolution of information suppression in communicating robots with conflicting interests

- キー: `mitri2009evolution`
- 著者: Mitri, Sara; Floreano, Dario; Keller, Laurent
- 公開元・年: Proceedings of the National Academy of Sciences, 2009
- URL: https://doi.org/10.1073/pnas.0903152106
- DOI: 10.1073/pnas.0903152106
- 確認日: 2026-12-29
- 引用箇所: 送り手の利益と血縁
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **12. Mitri, S.; Floreano, D.; Keller, L. "The evolution of information suppression in communicating robots with conflicting interests."** PNAS 106(37):15786–15790, 2009. DOI: 10.1073/pnas.0903152106。
  > - URL：https://pmc.ncbi.nlm.nih.gov/articles/PMC2747196/ 。[抜] 要旨、Results and Discussion。
  > - 結果：ランダムな発光でも、個体が餌に集まるため位置情報を漏らす。個体選択で血縁構造がないと餌の近くでの発光が減り、情報量も下がる（Results）。
  > - 本研究との差：GAによる採餌。**ランダム発光条件は、進化系でシャッフル対照に近い例**。ただし進化過程全体の比較条件で、進化後の信号への介入ではない。
  >
  > **39. The evolution of information suppression in communicating robots with conflicting interests** — Sara Mitri; Dario Floreano; Laurent Keller. *PNAS* 106(37):15786–15790, 2009. DOI 10.1073/pnas.0903152106
  > - URL：CR、EP、https://pmc.ncbi.nlm.nih.gov/articles/PMC2747196/
  > - 範囲：【本文一部】抄録と、ページ取得ツール経由の抜粋
  > - 知見：食物を奪い合うロボットは、位置情報を隠すように選択されました。ただし発信は完全には消えませんでした（抄録）。
  > - 関連性：分配がなく競合だけなら、呼ばない方向へ進化することの対照例です。

### [22] Evolutionary Conditions for the Emergence of Communication in Robots

- キー: `floreano2007evolutionary`
- 著者: Floreano, Dario; Mitri, Sara; Magnenat, Stéphane; Keller, Laurent
- 公開元・年: Current Biology, 2007
- URL: https://doi.org/10.1016/j.cub.2007.01.058
- DOI: 10.1016/j.cub.2007.01.058
- 確認日: 2026-12-29
- 引用箇所: 送り手の利益と血縁 / 成立の条件
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **11. Floreano, D.; Mitri, S.; Magnenat, S.; Keller, L. "Evolutionary Conditions for the Emergence of Communication in Robots."** Current Biology 17(6):514–519, 2007. DOI: 10.1016/j.cub.2007.01.058。
  > - URL：Europe PMCの要旨と、同論文に基づくMitri博士論文第2章（https://wp.unil.ch/mitrilab/files/2015/04/mitri_thesis.pdf ）。[要]＋学位論文 pp. 11–25。**雑誌版本文は未読**。
  > - 結果：
  >   - 血縁度（0/1）×選択水準（個体/群）の4条件、各20反復（学位論文 p. 16）。
  >   - 発光不能の対照と比べ、3条件で成績が向上した。低血縁・個体選択のみ4.7%低下し、餌から離れた場所での発光が進化した（同 pp. 20–24）。
  > - 本研究との差：500世代のGAで、適応度は餌と毒の得点。協力が必須の獲物はない。
  >
  > **38. Evolutionary Conditions for the Emergence of Communication in Robots** — Dario Floreano; Sara Mitri; Stéphane Magnenat; Laurent Keller. *Current Biology* 17(6):514–519, 2007. DOI 10.1016/j.cub.2007.01.058
  > - URL：CR、EP。範囲：【抄録】
  > - 知見：遺伝的に類似したコロニーと、コロニー単位の選択で、通信は容易に進化しました。非血縁で個体選択の場合は欺く戦略が進化しました（抄録）。
  > - 関連性：**反例側**（血縁と集団選択で十分）であり、個体選択下の難しさも示します。

### [23] Relatedness influences signal reliability in evolving robots

- キー: `mitri2011relatedness`
- 著者: Mitri, Sara; Floreano, Dario; Keller, Laurent
- 公開元・年: Proceedings of the Royal Society B: Biological Sciences, 2011
- URL: https://doi.org/10.1098/rspb.2010.1407
- DOI: 10.1098/rspb.2010.1407
- 確認日: 2026-12-29
- 引用箇所: 送り手の利益と血縁 / 成立の条件
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **13. Mitri, S.; Floreano, D.; Keller, L. "Relatedness influences signal reliability in evolving robots."** Proc. R. Soc. B 278(1704):378–383. DOI: 10.1098/rspb.2010.1407。
  > - URL：https://pmc.ncbi.nlm.nih.gov/articles/PMC3013414/ 。[抜] 要旨、方法、図2周辺。
  > - 結果：
  >   - 血縁度が高いほど信号の信頼性と成績が高い。発信頻度は信頼性の指標にならない（要旨）。
  >   - 血縁度0では、光を見えなくした対照より信頼性も成績も低い（Results）。
  > - 本研究との差：血縁度を操作したGA。発声量だけで通信を判定すべきでない根拠になる。
  > - 注意：Crossrefの年は2010（オンライン先行）。巻号に対応する年は2011とした。
  >
  > **40. Relatedness influences signal reliability in evolving robots** — Sara Mitri; Dario Floreano; Laurent Keller. *Proceedings of the Royal Society B* 278(1704):378–383, 2011（オンライン 2010）. DOI 10.1098/rspb.2010.1407
  > - URL：CR、EP、https://pmc.ncbi.nlm.nih.gov/articles/PMC3013414/
  > - 範囲：【本文一部】抄録と、ページ取得ツール経由の抜粋
  > - 知見：
  >   - 血縁度と信号の信頼性は正に相関しました（ρ=0.58）。
  >   - 血縁個体では、呼ぶことによる直接適応度の損失を間接適応度が補いました（考察）。
  >   - 発声頻度は信頼性の指標として不適切です（抄録）。
  > - 関連性：**最も明確な反例**です。また、発声量だけで通信を評価してはいけない根拠になります。

### [24] Altruism in the Evolution of Communication

- キー: `ackley1994altruism`
- 著者: Ackley, David H.; Littman, Michael L.
- 公開元・年: Artificial Life IV, 1994
- URL: https://doi.org/10.7551/mitpress/1428.003.0008
- DOI: 10.7551/mitpress/1428.003.0008
- 確認日: 2026-12-30
- 引用箇所: 送り手の利益と血縁
- **PDF で読んだ範囲 (12/30): 全文（ページ画像で読んだ。本文が参照するカラー図版 Plate 2〜4 はこの PDF に含まれず、確認できない）**。内容は要約集の 20 番。関連性: 本研究と同じく、ニューラルネットの重みや配線が遺伝し、通信そのものへの報酬がない。ただし本研究の呼び声は協調狩猟への呼び寄せで、呼び手も肉を得られるのに対し、この論文では話し手に直接の得がない。また、繁殖は得点の順位で決まり、出生と死亡が自然に続く集団ではない。本研究でも子は親の近くに生まれるため、血縁を通じた利益が働き得ることを示す文献として重要である。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **2. Ackley, D. H.; Littman, M. L. "Altruism in the Evolution of Communication."** Artificial Life IV, MIT Press, 1994. DOI: 10.7551/mitpress/1428.003.0008。
  > - URL：https://langev.com/pdf/ackley94altruismIn.pdf 。[抜] pp. 40–43, 47。
  > - 結果：
  >   - 話者に具体的利益がなくても通信が進化する。通信範囲と繁殖範囲の部分的一致による血縁選択で説明される（要旨 p. 40、§4 p. 47）。
  >   - 信号を悪用する「情報寄生者」も現れる（要旨）。
  >   - 個体は32ユニットのネット、総数131,072（pp. 42–43）。反復は1〜2回と著者が断っている（p. 43）。
  > - 本研究との差：餌と捕食者に対する行動得点の順位で親を選ぶ。食料収支による生死ではない。
  > - **ページの不一致**：Crossrefは33–41だが、PDFの印字は41〜43、47。**40–48が妥当**。
  >
  > **37. Altruism in the Evolution of Communication** — David H. Ackley; Michael L. Littman. *Artificial Life IV*, pp. 33–41, 1994. DOI 10.7551/mitpress/1428.003.0008
  > - URL：CR、OA。範囲：【書誌のみ】。36 は、食物・警報コールの進化例で、空間的制約（血縁選択）の知見の出典の一つとして挙げています。

### [25] Cooperation and Competition Between Relatives

- キー: `west2002cooperation`
- 著者: West, Stuart A.; Pen, Ido; Griffin, Ashleigh S.
- 公開元・年: Science, 2002
- URL: https://doi.org/10.1126/science.1065507
- DOI: 10.1126/science.1065507
- 確認日: 2026-12-29
- 引用箇所: 送り手の利益と血縁
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **24. Cooperation and Competition Between Relatives** — Stuart A. West; Ido Pen; Ashleigh S. Griffin. *Science* 296(5565):72–75, 2002. DOI 10.1126/science.1065507
  > - URL：OA。範囲：【抄録】
  > - 知見：血縁間の競争は、血縁利他の利益を減らし、完全に打ち消すこともあります（抄録）。

### [26] Population viscosity promotes altruism under density-dependent dispersal

- キー: `kanwal2022population`
- 著者: Kanwal, Jasmeen; Gardner, Andy
- 公開元・年: Proceedings of the Royal Society B: Biological Sciences, 2022
- URL: https://doi.org/10.1098/rspb.2021.2668
- DOI: 10.1098/rspb.2021.2668
- 確認日: 2026-12-29
- 引用箇所: 送り手の利益と血縁
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **26. Population viscosity promotes altruism under density-dependent dispersal** — Jasmeen Kanwal; Andy Gardner. *Proceedings of the Royal Society B* 289(1970):20212668, 2022. DOI 10.1098/rspb.2021.2668
  > - URL：OA。範囲：【抄録】
  > - 知見：分散が一定確率なら、粘性の効果は血縁間競争と相殺します。密度依存で分散できる場合は、粘性が利他を促します（抄録）。
  > - 関連性：「子が近くに生まれるから血縁選択が働く」と単純には言えない根拠です。

### [27] The Evolution of Cooperative Hunting

- キー: `packer1988evolution`
- 著者: Packer, Craig; Ruttan, Lore
- 公開元・年: The American Naturalist, 1988
- URL: https://doi.org/10.1086/284844
- DOI: 10.1086/284844
- 確認日: 2026-12-29
- 引用箇所: 協調狩猟 / 成立の条件
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **14. The Evolution of Cooperative Hunting** — Craig Packer; Lore Ruttan. *The American Naturalist* 132(2):159–198, 1988. DOI 10.1086/284844
  > - URL：CR、OA。範囲：【抄録】
  > - 知見：
  >   - 大型獲物では、協力しない仲間も食べられるため、ただ乗りの誘因が生じます。
  >   - 協力が最も起きやすいのは単独での捕獲確率が低いときです。
  >   - 誘因は群れが大きいほど強まります（いずれも抄録）。
  > - 関連性：**考察の中心に置ける文献です。** 複数攻撃者が必要な大型獲物と、分配規則の効果の両方を説明できます。
  >
  > **27. Cultural transmission, competition for prey, and the evolution of cooperative hunting** — Talia Borofsky; Marcus W. Feldman; Yoav Ram. *Theoretical Population Biology* 156:12–21, 2024. DOI 10.1016/j.tpb.2023.12.005
  > - URL：CR、OA。範囲：【抄録】
  > - 知見：協同狩猟は、稀なうちは、兄弟と相互作用するか、狩りの相手候補に協力行動を伝達しない限り進化できません（抄録）。
  > - 関連性：進化的到達可能性（稀なときに侵入できるか）の議論に直結します。

### [28] Collaborative hunting in artificial agents with deep reinforcement learning

- キー: `tsutsui2024collaborative`
- 著者: Tsutsui, Kazushi; Tanaka, R.; Takeda, K.; Fujii, K.
- 公開元・年: eLife, 2024
- URL: https://doi.org/10.7554/eLife.85694
- DOI: 10.7554/eLife.85694
- 確認日: 2026-12-29
- 引用箇所: 協調狩猟
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **45. Collaborative hunting in artificial agents with deep reinforcement learning** — K. Tsutsui; R. Tanaka; K. Takeda; K. Fujii（名は頭文字のみ確認。筆頭は Kazushi Tsutsui）. *eLife* 13:e85694, 2024. DOI 10.7554/eLife.85694
  > - URL：EP、https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11076040/fullTextXML
  > - 範囲：【本文一部】抄録、共有報酬に関する箇所
  > - 知見：協同狩猟は、単独狩猟の難しさと、捕獲後の食物（報酬）共有の組み合わせで促進されます（序論末）。
  > - 関連性：分配規則の効果と同じ方向の結果です。強化学習なので、進化の証拠ではありません。

### [29] To Cooperate or Not to Cooperate: Why Behavioural Mechanisms Matter

- キー: `bernard2016cooperate`
- 著者: Bernard, Arthur; André, Jean-Baptiste; Bredeche, Nicolas
- 公開元・年: PLOS Computational Biology, 2016
- URL: https://doi.org/10.1371/journal.pcbi.1004886
- DOI: 10.1371/journal.pcbi.1004886
- 確認日: 2026-12-30
- 引用箇所: 協調狩猟 / 進化カリキュラムの役割
- **PDF で読んだ範囲 (12/30): 本文全文 p.1-13（図の画像そのものは見ておらず、図はキャプションと本文の説明による。参考文献一覧は要約の対象外）**。内容は要約集の 2 番。関連性: 協調狩猟が自然には始まりにくいという、本研究の出発点を支える。著者は、協調のために選ばれたのではない形質の再利用が必要かもしれないと述べており (p.12)、獲物の音への接近を先に獲得させる本研究のカリキュラムと考えが近い。違いは、この論文に通信がなく、設計者の決めた報酬で選抜し、協調した各自が分割されない報酬を得る点である (p.3)。単独でも報酬がある条件や血縁の条件の結果は、肉の分け方と血縁の影響を論じるときの比較材料になる。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **22. Bernard, A.; André, J.-B.; Bredeche, N. "To Cooperate or Not to Cooperate: Why Behavioural Mechanisms Matter."** PLOS Computational Biology 12(5):e1004886, 2016. DOI: 10.1371/journal.pcbi.1004886。
  > - URL：https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1004886 。[抜]
  > - 結果：協調狩猟への移行は難しい。血縁ありで20%、なしで3%の試行でしか進化しない（要旨）。協調行動の複雑さが適応度の谷を作る（要旨）。
  > - 本研究との差：専用の信号出力はない（出力は2つ, 表2）。**段階的カリキュラムと進化的到達可能性の動機付けに最適**。

### [30] Vocal signals facilitate cooperative hunting in wild chimpanzees

- キー: `mine2022vocal`
- 著者: Mine, Joseph G.; Slocombe, Katie E.; Willems, Erik P.; Gilby, Ian C.; Yu, Miranda; Emery Thompson, Melissa; Muller, Martin N.; Wrangham, Richard W.; Townsend, Simon W.; Machanda, Zarin P.
- 公開元・年: Science Advances, 2022
- URL: https://doi.org/10.1126/sciadv.abo5553
- DOI: 10.1126/sciadv.abo5553
- 確認日: 2026-12-29
- 引用箇所: 協調狩猟
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **10. Vocal signals facilitate cooperative hunting in wild chimpanzees** — Joseph G. Mine; Katie E. Slocombe; Erik P. Willems; Ian C. Gilby; Miranda Yu; Melissa Emery Thompson; Martin N. Muller; Richard W. Wrangham; Simon W. Townsend; Zarin P. Machanda. *Science Advances* 8(30):eabo5553, 2022. DOI 10.1126/sciadv.abo5553
  > - URL：CR、EP、https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9337754/fullTextXML
  > - 範囲：【本文一部】抄録、結果、考察
  > - 知見：
  >   - 狩り開始前の吠え声は、参加割合の増加（b=0.45、95%CI 0.22–0.69）と関連しました。
  >   - 狩りの開始と捕獲までの時間も短くなりました。
  >   - **捕獲確率には影響しませんでした**（結果・考察）。
  > - 関連性：最も近い動物の実例です。観察研究なので因果は言えません。

### [31] Evolution of a Communication Code in Cooperative Tasks

- キー: `rawal2012evolution`
- 著者: Rawal, Aditya; Rajagopalan, Padmini; Miikkulainen, Risto; Holekamp, Kay
- 公開元・年: Artificial Life 13, 2012
- URL: https://doi.org/10.7551/978-0-262-31050-5-ch033
- DOI: 10.7551/978-0-262-31050-5-ch033
- 確認日: 2026-12-30
- 引用箇所: 協調狩猟 / 本研究の位置付け
- **PDF で読んだ範囲 (12/30): 全文（p.1-8）**。内容は要約集の 3 番。関連性: 神経進化で狩りの通信を得た点で本研究に近い。違いは、捕獲の得点をチームで等分した値が適応度である点と、個体の生死や繁殖がなく、世代ごとに選抜される点である。また、獲物は1体が同じ位置に入れば捕れるので（p.2）、同時に攻撃しなければ倒せない獲物へ仲間を呼ぶ本研究とは、信号の役割が異なる。この研究の信号は、見えない仲間を動かす指示である。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **20. Rawal, A.; Rajagopalan, P.; Miikkulainen, R.; Holekamp, K. "Evolution of a Communication Code in Cooperative Tasks."** Artificial Life 13, pp. 243–250, 2012. DOI: 10.7551/978-0-262-31050-5-ch033。
  > - URL：https://nn.cs.utexas.edu/downloads/papers/rawal.alife12.pdf 。[抜]
  > - 結果：実数値メッセージを交換する捕食者チームが獲物捕獲の通信符号を進化させる（要旨、実験1）。共通符号は役割交換などの工夫で促される（p. 246）。
  > - 本研究との差：**獲物の報酬はチームで等分**（p. 245）。固定チームの協調的共進化で、生死はない。
  >
  > **42. Evolution of a Communication Code in Cooperative Tasks** — Aditya Rawal; Padmini Rajagopalan; Risto Miikkulainen; Kay Holekamp. *Artificial Life 13*, pp. 243–250, 2012. DOI 10.7551/978-0-262-31050-5-ch033（Crossref には 10.1162/978-0-262-31050-5-ch033 もあり）
  > - URL：CR、https://nn.cs.utexas.edu/downloads/papers/rawal.alife12.pdf
  > - 範囲：【本文一部】抄録、序論、方法の一部、結論
  > - 知見：協調的共進化で捕食者チームに共通の通信コードが進化しました。獲物の捕獲に明示的な報酬があります（方法、p.245）。
  > - 関連性：狩猟と通信を扱う近い研究です。明示的な報酬とチーム評価がある点で異なります。

### [32] Incremental Evolution of Complex General Behavior

- キー: `gomez1997incremental`
- 著者: Gomez, Faustino; Miikkulainen, Risto
- 公開元・年: Adaptive Behavior, 1997
- URL: https://doi.org/10.1177/105971239700500305
- DOI: 10.1177/105971239700500305
- 確認日: 2026-12-29
- 引用箇所: カリキュラムと通信の測定
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **47. Incremental Evolution of Complex General Behavior** — Faustino Gomez; Risto Miikkulainen. *Adaptive Behavior* 5(3–4):317–342, 1997. DOI 10.1177/105971239700500305
  > - URL：CR、OA、https://nn.cs.utexas.edu/downloads/papers/gomez.adaptive-behavior.pdf
  > - 範囲：【抄録】と PDF の断片（文字化けが多い）
  > - 知見：単純な課題から徐々に難しくする方が、直接進化させるより効果的で一般的な獲物捕獲行動を得ました（抄録）。
  > - 関連性：「進化カリキュラム」の直接の先行研究です。

### [33] Curriculum learning

- キー: `bengio2009curriculum`
- 著者: Bengio, Yoshua; Louradour, Jér\^ome; Collobert, Ronan; Weston, Jason
- 公開元・年: Proceedings of the 26th Annual International Conference on Machine Learning, 2009
- URL: https://doi.org/10.1145/1553374.1553380
- DOI: 10.1145/1553374.1553380
- 確認日: 2026-12-29
- 引用箇所: カリキュラムと通信の測定
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **48. Curriculum learning** — Yoshua Bengio; Jérôme Louradour; Ronan Collobert; Jason Weston. *ICML 2009*, pp. 41–48. DOI 10.1145/1553374.1553380
  > - URL：CR、https://ronan.collobert.com/pub/2009_curriculum_icml.pdf
  > - 範囲：【本文一部】抄録、1 節冒頭
  > - 知見：易しい例から難しい例への提示で汎化が有意に改善しました（抄録）。

### [34] マルチエージェント経路計画における協調行動の獲得

- キー: `sugawara2025`
- 著者: 菅原 温人; 戸田 浩之
- 公開元・年: DEIM2025 第17回データ工学と情報マネジメントに関するフォーラム, 2J-02, 2025
- URL: https://pub.confit.atlas.jp/ja/event/deim2025/presentation/2J-02
- DOI: なし (または未確認)
- 確認日: 2026-12-29
- 引用箇所: カリキュラムと通信の測定
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > 1. **マルチエージェント経路計画における協調行動の獲得**(DEIM2025 2J-02、Track 5)
  >    - 著者: 菅原温人、戸田浩之
  >    - URL: https://pub.confit.atlas.jp/ja/event/deim2025/presentation/2J-02
  >    - 読んだ範囲: 抄録と書誌のみ
  >    - 関連性: 強化学習とカリキュラム学習で協調を段階的に獲得させる。DEIM内で最も近い前例。

### [35] The evolutionary origin of complex features

- キー: `lenski2003evolutionary`
- 著者: Lenski, Richard E.; Ofria, Charles; Pennock, Robert T.; Adami, Christoph
- 公開元・年: Nature, 2003
- URL: https://doi.org/10.1038/nature01568
- DOI: 10.1038/nature01568
- 確認日: 2026-12-29
- 引用箇所: カリキュラムと通信の測定
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **30. The evolutionary origin of complex features** — Richard E. Lenski; Charles Ofria; Robert T. Pennock; Christoph Adami. *Nature* 423(6936):139–144, 2003. DOI 10.1038/nature01568
  > - URL：CR、EP。範囲：【抄録】
  > - 知見：複雑な機能は、それ自体も選択上有利な単純機能の上に進化しました。ただし**特定の中間段階は必須ではありませんでした**（抄録）。
  > - 関連性：段階的カリキュラムの理論的支えです。同時に「この段階順が必須」とは言えないことも示します。

### [36] Paired Open-Ended Trailblazer (POET): Endlessly Generating Increasingly Complex and Diverse Learning Environments and Their Solutions

- キー: `wang2019poet`
- 著者: Wang, Rui; Lehman, Joel; Clune, Jeff; Stanley, Kenneth O.
- 公開元・年: arXiv, 2019
- URL: https://arxiv.org/abs/1901.01753
- DOI: なし (または未確認)
- 確認日: 2026-12-29
- 引用箇所: カリキュラムと通信の測定
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **49. POET**（GECCO 版。Crossref に副題なし）— Rui Wang; Joel Lehman; Jeff Clune; Kenneth O. Stanley. *GECCO 2019*, pp. 142–151. DOI 10.1145/3321707.3321799。arXiv 版の題は **Paired Open-Ended Trailblazer (POET): Endlessly Generating Increasingly Complex and Diverse Learning Environments and Their Solutions**（arXiv:1901.01753）
  > - URL：CR、AX。範囲：【抄録】（arXiv 版）
  > - 知見：多くの課題は、直接最適化でも、**直線的なカリキュラムでも**解けませんでした（抄録）。
  > - 関連性：人手で決めた一本道の段階設計の限界として、限界節で触れるべきです。

### [37] Learning to cooperate: Emergent communication in multi-agent navigation

- キー: `kajic2020learning`
- 著者: Kaji\'c, Ivana; Ayg\"un, Eser; Precup, Doina
- 公開元・年: arXiv, 2020
- URL: https://arxiv.org/abs/2004.01097
- DOI: なし (または未確認)
- 確認日: 2026-12-30
- 引用箇所: カリキュラムと通信の測定
- **PDF で読んだ範囲 (12/30): 全文**。内容は要約集の 33 番。関連性: 獲得後の信号の内容を壊して性能の低下を見るという点で、本研究のシャッフルの先行例になる。ただし、この論文では1体の送り手の記号を語彙から選び直すのに対し、本研究は同じ時刻の生存個体の間で声の値を入れ替え、声の強さの分布を保つ。主な目的も送り手ごとの寄与の比較であり、集団の存続への影響ではない。送り手と受け手は同じ報酬で学習しており、生死と繁殖による選択や狩りの協調は扱っていない。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **補足. Kajić, I.; Aygün, E.; Precup, D. "Learning to cooperate: Emergent communication in multi-agent navigation."** arXiv:2004.01097, 2020。
  > - URL：https://arxiv.org/pdf/2004.01097 。[抜]
  > - 結果：学習後に1送信者のメッセージをランダム化すると、成績が28〜88%低下する（p. 6）。
  > - 差：**学習後の信号への介入として、本研究のシャッフルに最も近い手続き**。ただし協力課題の強化学習。

### [38] The value of information and the emergence of communication in evolved e-puck robots

- キー: `montesgonzalez2026value`
- 著者: Montes-Gonzalez, Fernando
- 公開元・年: arXiv, 2026
- URL: https://arxiv.org/abs/2610.13118
- DOI: なし (または未確認)
- 確認日: 2026-12-30
- 引用箇所: カリキュラムと通信の測定
- **PDF で読んだ範囲 (12/30): 全文（p.1-21、図は抽出テキストのキャプションと本文で確認し、画像としては見ていない）**。内容は要約集の 17 番。関連性: 通信に報酬を与えない点、食料を見つけた個体の信号が仲間を呼び寄せる点、信号の量を残して中身だけを壊す対照を使う点で、本研究に近い。ただし壊すのは信号の方向であり、本研究のシャッフルは誰がどの状況で鳴くかの対応を壊す。選択は同じ遺伝子を持つ組の成績に対する世代ごとの選抜で、個体の生死と繁殖による本研究とは異なり、協力が必要な獲物や分け前の比較もない。受け手が自分で得られない情報を運ぶときに信号が残るという結果は、視覚より声が遠くまで届く本研究の設計の根拠として使える。

### [39] Pseudoreplication and the Design of Ecological Field Experiments

- キー: `hurlbert1984pseudoreplication`
- 著者: Hurlbert, Stuart H.
- 公開元・年: Ecological Monographs, 1984
- URL: https://doi.org/10.2307/1942661
- DOI: 10.2307/1942661
- 確認日: 2026-12-29
- 引用箇所: 合格の基準
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **52. Pseudoreplication and the Design of Ecological Field Experiments** — Stuart H. Hurlbert. *Ecological Monographs* 54(2):187–211, 1984. DOI 10.2307/1942661
  > - URL：CR、OA、https://faculty.fiu.edu/~stoddard/courses/IBR/readings/Hurlbert_1984.pdf
  > - 範囲：【本文一部】抄録、定義の節
  > - 知見：処理が反復されていない、または反復が独立でないデータに推測統計を使うことを擬似反復と定義します。対象 176 研究の 27%、推測統計を使った研究では 48% に見られました（抄録）。
  > - 関連性：独立な単位は**進化系統（seed）**で、個体や時点ではありません。同じ祖先から分岐した系統の扱いも明記が必要です。

### [40] Food-associated vocalizations in mammals and birds: what do these calls really mean?

- キー: `clay2012food`
- 著者: Clay, Zanna; Smith, Carolynn L.; Blumstein, Daniel T.
- 公開元・年: Animal Behaviour, 2012
- URL: https://doi.org/10.1016/j.anbehav.2011.12.008
- DOI: 10.1016/j.anbehav.2011.12.008
- 確認日: 2026-12-29
- 引用箇所: 何が獲得されたか
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **7. Food-associated vocalizations in mammals and birds: what do these calls really mean?** — Zanna Clay; Carolynn L. Smith; Daniel T. Blumstein. *Animal Behaviour* 83(2):323–330, 2012. DOI 10.1016/j.anbehav.2011.12.008
  > - URL：CR、https://sites.lifesci.ucla.edu/eeb-blumstein/wp-content/uploads/sites/104/2017/05/Clay_etal_2012_AB.pdf
  > - 範囲：【本文一部】抄録、Table 1 の一部、機能の節（PDF 5 頁目）
  > - 知見：
  >   - 食物コールの多くは覚醒状態の反映で、指示的と確認できた種は少数です（抄録）。
  >   - 機能は単一ではなく、捕食リスクの低減、資源の追跡、共同防衛、繁殖上の報酬などの直接利益と、血縁選択の両方が挙がります（5 頁目）。
  > - 関連性：獲物の大小を呼び分けないことは、自然界でも珍しくないと言えます。**反例側：** 血縁への間接利益も明記されています。

### [41] Mimicry and the Emergence of Cooperative Communication

- キー: `cope2024mimicry`
- 著者: Cope, Dylan; McBurney, Peter
- 公開元・年: arXiv, 2024
- URL: https://arxiv.org/abs/2405.16622
- DOI: なし (または未確認)
- 確認日: 2026-12-30
- 引用箇所: 進化カリキュラムの役割
- **PDF で読んだ範囲 (12/30): 全文（p.1-10、図は抽出テキストのキャプションと本文で確認し、画像としては見ていない）**。内容は要約集の 14 番。関連性: 本研究の3A-1と3A-2は、獲物の音への接近を先に獲得させ、その音を消しながら仲間の声に置き換える設計で、この論文の考え方と非常に近い。外部の信号を徐々に消すという、この論文が将来の課題とした条件を実際に行った例とも位置付けられる。違いは、この論文が2体の共有報酬の課題で最適化するのに対し、本研究は生死と繁殖による選択だけを使い、協調狩猟の集団で、声の量を保つシャッフルと聞こえない対照を行う点である。
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **44. Mimicry and the Emergence of Cooperative Communication** — Dylan Cope; Peter McBurney. arXiv:2405.16622, 2024（ALIFE 2024 採択と arXiv に記載。会議録の頁と DOI は未確認）
  > - URL：AX、https://arxiv.org/pdf/2405.16622
  > - 範囲：【本文一部】抄録、p.1
  > - 知見：通信の創発には「鶏と卵」の問題があります。既存の有用な信号を模倣できると、非通信の局所解から抜けやすくなります（抄録、p.1）。

### [42] Emergent Kin Selection of Altruistic Feeding via Non-episodic Neuroevolution

- キー: `taylordavies2025emergent`
- 著者: Taylor-Davies, Max; Hamon, Gautier; Boulet, Timothé; Moulin-Frier, Clément
- 公開元・年: Lecture Notes in Computer Science, 2025
- URL: https://doi.org/10.1007/978-3-031-90062-4_31
- DOI: 10.1007/978-3-031-90062-4_31
- 確認日: 2026-12-29
- 引用箇所: おわりに
- 12/29 の調査の記録 (PDF で読んだものは上の記録が優先):

  > **33. Emergent Kin Selection of Altruistic Feeding via Non-episodic Neuroevolution** — Max Taylor-Davies; Gautier Hamon; Timothé Boulet; Clément Moulin-Frier. *Lecture Notes in Computer Science*, pp. 496–509, 2025. DOI 10.1007/978-3-031-90062-4_31, arXiv:2411.10536
  > - URL：CR、AX、https://arxiv.org/pdf/2411.10536
  > - 範囲：【本文一部】抄録、4.4 節、考察冒頭
  > - 知見：ゼロサムの給餌が血縁選択で進化しました。出生位置のランダム化は、血縁認識の除去より強く効果を弱めました（4.4 節、pp.9–10）。
  > - 関連性：**反例側の最重要文献です。** 内生的選択の世界で、個体利益なしの協力が進化しています。
