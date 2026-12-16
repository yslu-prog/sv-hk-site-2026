# 整篇改寫的文章
HKMA='https://www.hkma.gov.hk/chi/key-functions/banking/fintech-knowledge-hub/quantum-preparedness/'
PACT='https://www.hkma.gov.hk/media/eng/key-functions/banking/fintech-knowledge-hub/quantum-preparedness/PACT_Reference_Manual.pdf'
RPS='https://www.hkma.gov.hk/media/chi/doc/key-functions/financial-infrastructure/Additional_Guidance_on_Oversight_of_Designated_Retail_Payment_Systems.pdf'
SVF='https://www.hkma.gov.hk/media/chi/doc/key-functions/financial-infrastructure/PN_on_supervision_of_SVF_licensees_chi.pdf'
PDPO='https://www.elegislation.gov.hk/hk/cap486'
GOV30='https://www.info.gov.hk/gia/general/202611/30/P2026113000332.htm'
D='2026-12-16'
NOTE='<p><em>說明：本文整理截至 2026 年 12 月的公開文件，只供一般參考，並不構成法律意見；法例、標準與監管要求以官方最新公布為準。</em></p>'
FULL={}
FULL['hkma-pqc-quantum-preparedness']=dict(base='news__pqc-migration-fsc-guideline-2026',cat='後量子密碼',date=D,
title='金管局量子準備度指數（QPI）只有 2.3 分：香港金融機構的 PQC 準備工作',
seo='金管局 QPI 與 PQC 工具包：香港金融機構後量子密碼準備指南｜安律國際',
desc='金管局以 2030 年為目標，期望認可機構評估量子風險、建立密碼資產清單並制訂過渡路線圖。本文整理 QPI、PQC 工具包的重點，以及可以先做的四件事。',
body=f'''
<p><strong>先講答案：</strong>香港目前沒有法例強制機構在某個日期前改用後量子密碼（PQC），但金融管理局（金管局）已明確期望認可機構開始準備：評估量子風險、建立密碼資產清單、制訂過渡路線圖，並以 2030 年全面準備就緒為目標。首要工作不是換演算法，而是先弄清楚哪些系統用了什麼密碼技術。</p>
<h2>金管局做了什麼？</h2>
<ul>
<li><strong>2026 年 7 月 27 日：推出量子準備度指數（Quantum Preparedness Index，QPI）</strong><br/>首次評估整體得分為 2.3 分（滿分 10 分）。約一半認可機構未有完整規劃，32% 尚未開始；已有計劃的機構，平均預計需要 5.6 年完成。</li>
<li><strong>同日發出通函</strong><br/>期望認可機構評估自身的量子風險、建立密碼資產清單，並制訂過渡路線圖。</li>
<li><strong>2026 年 11 月 2 日：與香港科技大學推出後量子密碼學工具包（PQC Toolkit）</strong><br/>協助銀行按自身情況制訂相稱的過渡計劃，並提升密碼敏捷性。</li>
</ul>
<p>以 2030 年為目標，而已有計劃的機構平均也要 5.6 年，即是說：未開始的機構，時間已經不多。</p>
<h2>這是強制要求嗎？</h2>
<p>要分開三個層次看：</p>
<ul>
<li><strong>法例：</strong>香港現時沒有法例訂明 PQC 的完成日期。</li>
<li><strong>監管期望：</strong>金管局以通函向認可機構提出期望，並以 QPI 追蹤整體進度。</li>
<li><strong>參考工具：</strong>工具包內的 PACT 框架手冊寫明，它並不構成監管要求，屬參考性質。</li>
</ul>
<p>沒有罰則，不等於可以不理。監管機構既然定期量度進度，董事會與管理層就需要答得出「我們做到哪一步」。</p>
<h2>為什麼不等量子電腦成熟才做？</h2>
<p>現時網上銀行、支付網關與數碼證書所用的 RSA 與 ECC，理論上可被規模足夠的量子電腦破解。風險有兩種：</p>
<ul>
<li><strong>先截取、日後解密（Harvest Now, Decrypt Later，HNDL）</strong><br/>攻擊者現在截取並儲存加密資料，等量子電腦成熟後才解密。需要保密多年的客戶資料與交易紀錄，今日已有風險。</li>
<li><strong>現在信任、日後偽造（Trust Now, Forge Later，TNFL）</strong><br/>攻擊者日後推算出私鑰，偽造數碼簽署或證書，動搖交易的不可否認性。</li>
</ul>
<p>量子電腦的原理與 RSA 為何會被破解，見〈<a href="~/news/what-is-pqc-post-quantum-cryptography">後量子密碼（PQC）入門</a>〉。</p>
<h2>工具包的 PACT 框架：四個支柱</h2>
<p>工具包的參考手冊提出 PACT（PQC Accountability and Controlled Transition）框架，把工作分成四個支柱。四項工作可以同時進行，不必逐關通過。</p>
<ul>
<li><strong>治理過渡：</strong>訂明誰負責、向誰匯報。即使關鍵組件由供應商控制，機構內部的負責人仍須承擔責任。</li>
<li><strong>評估與規劃：</strong>盤點密碼資產，按影響與所需時間排優先次序，整合成路線圖。</li>
<li><strong>實施與淘汰：</strong>分批改用新演算法，並確保舊演算法真正停用。</li>
<li><strong>維護與調整：</strong>持續更新清單，跟隨標準與威脅變化調整計劃。</li>
</ul>
<h2>可以先做的四件事</h2>
<h3>1. 建立密碼資產清單</h3>
<p>列出哪些系統、用了什麼演算法、密鑰放在哪裏、由哪個供應商控制。範圍應包括伺服器、網絡設備、硬件安全模組（HSM）、應用程式、對外的 TLS 連線，以及第三方服務。結構化的清單亦稱為 CBOM（Cryptography Bill of Materials）。</p>
<h3>2. 排優先次序</h3>
<p>先問三個問題：資料要保密多少年？一旦失守影響有多大？系統改動要花多久？影響嚴重的系統，即使改動看似簡單，也值得及早開始。</p>
<h3>3. 提升密碼敏捷性</h3>
<p>密碼敏捷性（Crypto-agility）是指更換演算法時，不用大幅改寫系統。實務上可先處理寫死在程式碼內的演算法與密鑰，並把證書的申請、更新與撤銷自動化。</p>
<h3>4. 向供應商問清楚</h3>
<p>向雲端、支付網關、HSM、信用卡機與核心系統供應商查詢 PQC 支援時間表，並在新合約加入相關條款。面向監管機構與客戶的責任，始終在金融機構自己身上。</p>
<h2>與 PCI DSS 有什麼關係？</h2>
<p>PCI DSS v4.0.1 已有兩項要求與密碼資產清單方向一致，做好其中一項，另一項可以沿用：</p>
<ul>
<li><strong>要求 12.3.3：</strong>記錄使用中的加密套件與協定，至少每 12 個月檢視一次，並訂出應對密碼弱點的計劃。</li>
<li><strong>要求 4.2.1.1：</strong>維護用於保護主帳號（PAN）傳輸的受信任密鑰與證書清單。</li>
</ul>
<p>PCI SSC 亦於 2026 年 9 月在官方網誌談及後量子密碼，建議支付業及早了解自己用了哪些密碼技術。</p>
<h2>常見問題</h2>
<p><strong>Q：金管局有沒有訂下強制完成日期？</strong><br/>A：截至 2026 年 12 月，金管局以 2030 年全面準備就緒為目標，並未以法例訂明強制完成日期。</p>
<p><strong>Q：我們是支付服務商，不是銀行，需要理會嗎？</strong><br/>A：QPI 與通函的對象是認可機構。不過銀行盤點供應商時，支付網關、SVF 與技術服務商很可能會被問到 PQC 時間表，建議先準備好自己的密碼資產清單。</p>
<p><strong>Q：應該由哪裏開始？</strong><br/>A：由對外的 TLS 連線、證書與 HSM 開始最容易見效，再逐步擴展到內部系統與第三方服務。清單要持續更新，不是做一次就完。</p>
<p><strong>Q：現在要買新設備嗎？</strong><br/>A：不一定。PQC 演算法可以在現有硬件上執行，但要確認設備與軟件版本是否支援。建議先盤點，再配合正常更換週期安排。</p>
<h2>安律國際可以怎樣協助</h2>
<p>我們協助金融機構與支付服務商盤點密碼資產、檢視密碼敏捷性，並把 PQC 路線圖與 PCI DSS 的要求一併規劃。可以先透過頁底表單，與我們的 <a href="~/pci-dss-consulting">QSA 顧問團隊</a>討論現況。</p>
<h2>參考資料</h2>
<ul>
<li><a href="{HKMA}">香港金融管理局：量子準備（量子準備度指數、後量子密碼學工具包）</a></li>
<li><a href="{PACT}">金管局、香港科技大學：PACT Reference Manual（英文，2026 年 11 月）</a></li>
<li><a href="https://www.pcisecuritystandards.org/document_library/">PCI SSC 文件庫：PCI DSS v4.0.1</a></li>
</ul>'''+NOTE)
FULL['hong-kong-merchant-pci-dss-levels']=dict(base='news__who-need-pci-dss-compliance',cat='知識',date=D,
title='香港商戶 PCI DSS 等級怎樣分？要做 SAQ 還是找 QSA？',
seo='香港商戶 PCI DSS 等級、流程與收費：SAQ 還是 QSA 審核？｜安律國際',
desc='收單銀行要求你交 PCI DSS 合規證明？先看交易宗數屬哪個等級，再看要交 SAQ 還是 QSA 審核報告，以及首次合規要多久、收費大約多少。',
body=f'''
<p><strong>先講答案：</strong>單一卡組織年交易量超過 600 萬宗的商戶屬等級 1，要由合資格安全評估機構（QSA）審核；低於這個數目的商戶，多數每年填寫自我評估問卷（SAQ）便可。支付服務商的門檻低得多，年交易量超過 30 萬宗已屬等級 1。實際等級以收單銀行的通知為準。</p>
<h2>PCI DSS 是香港法例嗎？</h2>
<p>不是。PCI DSS 是支付卡行業的國際標準，由 Visa、Mastercard 等卡組織要求，再由收單銀行寫進商戶合約。不符合的後果主要來自合約，例如卡組織的罰款、較高的手續費，或被暫停收卡。</p>
<p>金管局對<a href="{RPS}">指定零售支付系統的附加指引</a>，要求系統營運者設立數據安全標準，並透過規則與合約往下傳至參與者、客戶及第三方服務代理；只有能證明持續符合標準的機構，才可儲存、處理或傳送卡資料。指引沒有點名 PCI DSS，但這正好解釋了收單銀行為什麼每年都要你交證明。</p>
<h2>商戶分幾多級？</h2>
<p>以下以 Visa 的規定為例，交易量按單一卡組織的年交易宗數計算：</p>
<ul>
<li><strong>等級 1：超過 600 萬宗</strong><br/>每年由 QSA 現場審核，提交合規報告（ROC）與合規證明（AOC），並每季做 ASV 掃描</li>
<li><strong>等級 2：100 萬至 600 萬宗</strong><br/>每年提交 SAQ 與 AOC，按 SAQ 類型每季做 ASV 掃描</li>
<li><strong>等級 3：少於 100 萬宗</strong><br/>每年提交 SAQ 與 AOC，按 SAQ 類型每季做 ASV 掃描</li>
</ul>
<p>Visa 自 2024 年起把原本的等級 3 與 4 合併；Mastercard 仍維持四級，而且等級 2 商戶若適用 SAQ A、A-EP 或 D，須另由 QSA 或內部安全審核員（ISA）協助驗證。</p>
<h2>支付服務商、網關、電子錢包屬哪一級？</h2>
<p>替其他企業處理、傳輸或儲存卡號，或可能影響卡號安全的公司，稱為服務供應商，例如支付網關、收款平台、電子錢包、網店系統、數據中心與雲端服務。</p>
<ul>
<li><strong>等級 1：每年超過 30 萬宗</strong><br/>每年由 QSA 審核並提交 ROC 與 AOC，每季做 ASV 掃描</li>
<li><strong>等級 2：30 萬宗或以下</strong><br/>每年提交 SAQ D（服務供應商版）與 AOC，每季做 ASV 掃描</li>
</ul>
<p>依 Mastercard 規定，第三方處理商、3DS 服務供應商、電子錢包營辦商與代碼服務供應商，不論交易量一律屬等級 1。即使屬等級 2，銀行或企業客戶也可以在合約中要求 QSA 簽署的 AOC，建議先問清楚。</p>
<h2>由開始到取得 AOC，要做什麼？</h2>
<ol>
<li><strong>確認等級與 SAQ 類型：</strong>向收單銀行查詢，或用 <a href="~/saq-diy">SAQ 選擇器</a>初步判斷。</li>
<li><strong>界定範圍：</strong>畫出卡號由哪裏進來、經過哪些系統、交到哪裏。</li>
<li><strong>差距分析：</strong>逐項對照要求，找出未做到的地方。</li>
<li><strong>改善：</strong>調整架構、補上控制措施、更新政策與程序。</li>
<li><strong>技術檢測：</strong>按要求做 ASV 掃描、內部掃描與滲透測試，並修補問題。</li>
<li><strong>審核或自評：</strong>等級 1 由 QSA 現場審核，中小型機構約需 3–5 天；其他等級填寫 SAQ。</li>
<li><strong>提交：</strong>把 AOC 交給收單銀行、卡組織或客戶。</li>
</ol>
<p>首次接受 QSA 審核，由開始到取得 AOC 一般約需 3–6 個月。</p>
<h2>收費大約多少？</h2>
<p>以中小型服務供應商首次審核為例，QSA 審核費約 HK$12–40 萬，不含差旅，也不含改善工程；範圍小、架構簡單的多數在較低一端。影響收費的主要因素有：</p>
<ul>
<li>伺服器、應用程式與作業系統的數量和種類</li>
<li>網段與安全設備有多複雜</li>
<li>接駁多少間收單銀行與服務供應商</li>
<li>有沒有儲存卡號、存放在多少個地方</li>
<li>門店、機房與辦公室的數目</li>
</ul>
<p>只需交 SAQ 的商戶，開支通常集中在 ASV 掃描與改善工作。各項參考金額見 <a href="~/pci-dss-compliance-for-dummies#cost">PCI DSS 懶人包</a>。</p>
<h2>常見問題</h2>
<p><strong>Q：我只有一間小店，用銀行的信用卡機收款，也要做嗎？</strong><br/>A：要。只要接受信用卡付款就適用，但範圍很小，多數只需填寫題目較少的 SAQ 類型。以收單銀行的指示為準。</p>
<p><strong>Q：網店把付款交給支付網關，還要做嗎？</strong><br/>A：要，但範圍會大幅縮小，多數適用 SAQ A。網站本身仍有被竄改的風險，見〈<a href="~/news/pci-dss-card-data-non-retention">網店不保存卡號就安全？</a>〉。</p>
<p><strong>Q：收單銀行沒有問過我，是否代表不用做？</strong><br/>A：不代表。責任寫在商戶合約與卡組織規則內，發生資料外洩時，未能證明合規的商戶要承擔的後果通常更重。</p>
<p><strong>Q：內地或海外的分店，可以一齊審核嗎？</strong><br/>A：可以。接觸卡號或可能影響卡號安全的地點都要納入範圍，可在界定範圍時一併規劃。</p>
<h2>參考資料</h2>
<ul>
<li><a href="https://www.pcisecuritystandards.org/document_library/">PCI SSC 文件庫：PCI DSS v4.0.1、SAQ 說明文件</a></li>
<li><a href="https://www.mastercard.com/global/en/business/overview/safety-and-security/security-recommendations/site-data-protection-PCI/merchants-need-to-know.html">Mastercard：商戶等級</a></li>
<li><a href="https://corporate.visa.com/en/resources/security-compliance.html">Visa：帳戶資料安全計劃</a></li>
<li><a href="{RPS}">金管局：指定零售支付系統監察附加指引</a></li>
</ul>'''+NOTE)
FULL['what-is-your-saq-type']=dict(base='news__what-is-your-saq-type',cat='知識',date=D,
title='PCI DSS SAQ 有哪幾種？按收款方式找出你的類型',
seo='PCI DSS SAQ 類型比較：香港網店、零售、餐飲用哪一種？｜安律國際',
desc='SAQ A、A-EP、B、B-IP、C、C-VT、P2PE、SPoC、D 怎樣分？按網店、信用卡機、電話訂購等收款方式逐一說明，並整理 2025 年 SAQ A 的改動與填寫五步驟。',
body='''
<p><strong>先講答案：</strong>SAQ（自我評估問卷）類型只看一件事：卡號在哪裏輸入、經過誰的系統。網店用支付網關的付款頁，多數是 SAQ A；實體店用銀行提供的獨立信用卡機，多數是 SAQ B 或 B-IP；自己儲存卡號，或同時有多種收款方式，一般是 SAQ D。最終以收單銀行確認為準。</p>
<h2>網店</h2>
<ul>
<li><strong>SAQ A：付款完全外判</strong><br/>顧客被轉到支付服務商的付款頁，或付款欄位全部由支付服務商的 iframe 提供，網站不接觸卡號</li>
<li><strong>SAQ A-EP：付款欄位在自己的網頁</strong><br/>卡號由瀏覽器直接送往支付服務商（例如 Direct Post 或 JavaScript），伺服器不接收卡號，但網站會影響付款安全</li>
<li><strong>SAQ D（商戶）：卡號經過自己的伺服器</strong><br/>例如自建 API 收取卡號後再轉交支付服務商</li>
</ul>
<h2>實體店</h2>
<ul>
<li><strong>SAQ B：</strong>只用撥號、獨立式信用卡機或壓卡機，不以電子方式儲存卡號</li>
<li><strong>SAQ B-IP：</strong>用經 PCI PTS 認可、以網絡連線的獨立信用卡機，並與其他系統隔離</li>
<li><strong>SAQ C：</strong>收銀或付款系統連接互聯網，不以電子方式儲存卡號</li>
<li><strong>SAQ P2PE：</strong>只用 PCI 列名的點對點加密方案，範圍最小</li>
<li><strong>SAQ SPoC：</strong>手機或平板配合 PCI 列名的外接安全讀卡器收款</li>
</ul>
<p>不用外接讀卡器、直接以手機感應收款（例如 Tap to Pay）屬於另一項標準 PCI MPoC，不適用 SAQ SPoC，請向收單銀行查詢應填哪一種。</p>
<h2>電話或郵購訂單</h2>
<ul>
<li><strong>SAQ C-VT：</strong>員工登入支付服務商的網頁虛擬終端，逐宗輸入卡號，不以電子方式儲存</li>
<li><strong>SAQ A：</strong>電話或郵購收款完全外判給第三方</li>
</ul>
<h2>服務供應商</h2>
<p>合資格自評的服務供應商，只有 SAQ D（服務供應商版）一種，涵蓋的要求最多。</p>
<h2>2025 年 SAQ A 改了什麼？</h2>
<p>PCI SSC 於 2025 年修訂 SAQ A，網店最容易忽略兩點：</p>
<ul>
<li><strong>用 iframe 嵌入付款表單的商戶：</strong>要能確認網站不受腳本攻擊影響。轉址型不適用這項條件（<a href="https://www.pcisecuritystandards.org/faqs/1588">PCI SSC FAQ 1588</a>）。</li>
<li><strong>外部漏洞掃描：</strong>轉址型與 iframe 型都要做 ASV 掃描（<a href="https://www.pcisecuritystandards.org/faqs/1604">FAQ 1604</a>）。</li>
</ul>
<p>問卷題目少了，但確認網站沒有被竄改的責任仍在商戶。做法見〈<a href="~/news/pci-dss-6-4-3-11-6-1-payment-page-scripts">PCI DSS 6.4.3 與 11.6.1：支付頁面腳本管理</a>〉。</p>
<h2>填寫 SAQ 的五個步驟</h2>
<ol>
<li><strong>選對類型：</strong>按實際收款流程判斷，不要只看產品名稱</li>
<li><strong>確認範圍：</strong>列出接觸卡號或影響付款安全的系統、人員與供應商</li>
<li><strong>逐項自評：</strong>對照要求，未做到的先改善</li>
<li><strong>填寫文件：</strong>完成問卷並保留證據</li>
<li><strong>簽署並提交：</strong>由獲授權的管理人員簽署 AOC，交給收單銀行</li>
</ol>
<h2>常見問題</h2>
<p><strong>Q：同時有網店和實體店，要填兩份嗎？</strong><br/>A：視乎收單銀行的要求。有些會接受按收款方式分開填寫，有些會要求合併填寫 SAQ D，應先確認。</p>
<p><strong>Q：支付網關已符合 PCI DSS，我還要填嗎？</strong><br/>A：要。網關的 AOC 只涵蓋它自己的服務，商戶仍要為自己的網站、信用卡機和員工操作負責。</p>
<p><strong>Q：填錯類型會怎樣？</strong><br/>A：收單銀行可能要求重新填寫；更大的問題是漏做了應做的控制措施。不確定時，可先用 <a href="~/saq-diy">SAQ 選擇器</a>初步判斷，再與 QSA 確認。</p>
<h2>參考資料</h2>
<ul>
<li><a href="https://www.pcisecuritystandards.org/document_library/">PCI SSC 文件庫：SAQ Instructions and Guidelines（v4.0.1）</a></li>
<li><a href="https://blog.pcisecuritystandards.org/faq-clarifies-new-saq-a-eligibility-criteria-for-e-commerce-merchants">PCI SSC 官方網誌：SAQ A 資格條件說明</a></li>
</ul>''')
FULL['pci-3ds-assessment-and-certification']=dict(base='news__pci-3ds-assessment-and-certification',cat='知識',date=D,
title='PCI 3DS 審核：香港哪些機構要做？網店只做 3DS 就夠？',
seo='PCI 3DS 審核指南：ACS、3DS Server、發卡機構與網店的分別｜安律國際',
desc='網店推行 3-D Secure 不等於要做 PCI 3DS 審核。本文說明 3DS Server、ACS、發卡機構與雲端供應商各自要通過什麼，以及 HSM 要求與七個準備步驟。',
body=f'''
<p><strong>先講答案：</strong>一般網店只需透過支付服務商推行 3-D Secure，不需要做 PCI 3DS 審核。需要審核的是營運 3DS 系統的機構，例如代管 ACS 的供應商與發卡處理機構，通常要同時符合 PCI DSS 與 PCI 3DS。</p>
<h2>3-D Secure 與 PCI 3DS 有什麼分別？</h2>
<ul>
<li><strong>EMV 3-D Secure：</strong>EMVCo 制定的協定，讓發卡機構在網上付款時確認付款人是否持卡人本人。現行規格為 2.3.1.1 版。</li>
<li><strong>PCI 3DS Core：</strong>PCI SSC 制定的安全標準，規範營運 3DS 系統（ACS、DS、3DS Server）的環境與資料安全。</li>
</ul>
<p>在香港，金管局對<a href="{RPS}">指定零售支付系統的附加指引</a>，把卡資料代碼化與 3-D Secure 驗證列為防範欺詐的措施例子，令卡資料即使外洩，也較難用於欺詐交易。</p>
<h2>誰需要做 PCI 3DS 審核？</h2>
<h3>3DS Server 營運者</h3>
<p>3DS Server 代管供應商或收單處理機構，其 3DS 環境需要通過 PCI DSS。自行營運 3DS Server 的商戶，同樣要符合 PCI DSS。</p>
<h3>ACS 營運者</h3>
<p>ACS 代管供應商與發卡處理機構，需要同時通過 PCI DSS 與 PCI 3DS（或通過 PCI 3DS 的第一及第二部分）。發卡機構若只為自己使用 ACS，兩項審核並非卡組織的強制要求，但應向所屬卡組織確認。</p>
<h3>雲端服務供應商</h3>
<p>把 3DS 系統放在雲端的機構，應先確認雲端供應商已通過 PCI 3DS 審核，並取得其 AOC 與責任分工表。</p>
<h2>HSM 要求什麼級別？</h2>
<p>ACS 與 DS 的指定密鑰，須以經 FIPS 140-2 Level 3 或以上認證，或獲 PCI PTS HSM 認可的硬件安全模組（HSM）管理。部分雲端密鑰服務只達 Level 2，並不符合。</p>
<p><strong>採購時留意：</strong>美國 NIST 已於 2026 年 9 月把所有 FIPS 140-2 證書移至歷史名單，新採購應優先選擇 FIPS 140-3 Level 3 或 PCI PTS HSM 認可的型號；現有設備能否繼續使用，請與 QSA 及卡組織確認。</p>
<h2>準備 PCI 3DS 審核的七個步驟</h2>
<ol>
<li><strong>確認 PCI DSS 狀態：</strong>PCI 3DS 第一部分是基線安全要求，第二部分是 3DS 專屬要求。3DS 環境已在 PCI DSS 範圍內並通過審核，可免重複第一部分。</li>
<li><strong>確認產品已獲 EMVCo 核准：</strong>使用供應商產品時，索取核准函。</li>
<li><strong>建立 3DS 環境：</strong>按標準配置系統、網絡與安全組件。</li>
<li><strong>保護 3DS 資料：</strong>依 PCI 3DS Data Matrix 檢查哪些資料不可儲存、哪些要加密。</li>
<li><strong>落實政策與程序：</strong>保留執行紀錄。</li>
<li><strong>完成技術測試：</strong>包括程式碼審核、API 測試、漏洞掃描與滲透測試。</li>
<li><strong>QSA 審核：</strong>由獲認可的 PCI 3DS 評估機構執行，現場審核一般 3–5 天。</li>
</ol>
<h2>常見問題</h2>
<p><strong>Q：網店推行 3DS 後，每次付款都要輸入驗證碼嗎？</strong><br/>A：不會。發卡機構會按交易風險判斷，低風險交易可以直接通過。</p>
<p><strong>Q：有了 3DS，是否不用做 PCI DSS？</strong><br/>A：不是。3DS 令偷來的卡號較難被盜用，但防不到付款頁被竄改，PCI DSS 的要求仍然適用。</p>
<p><strong>Q：PCI 3DS SDK 標準還有效嗎？</strong><br/>A：PCI SSC 已於 2026 年 10 月 31 日結束 PCI 3DS SDK 計劃。流動應用程式使用的 3DS SDK，仍須取得 EMVCo 核准。</p>
<p>服務詳情見 <a href="~/pci-3ds">PCI 3DS 審核服務</a>。</p>
<h2>參考資料</h2>
<ul>
<li><a href="https://www.pcisecuritystandards.org/document_library/">PCI SSC 文件庫：PCI 3DS Core Security Standard</a></li>
<li><a href="https://www.emvco.com/emv-technologies/3-d-secure/">EMVCo：EMV 3-D Secure</a></li>
<li><a href="https://csrc.nist.gov/Projects/FIPS-140-3-Transition-Effort">NIST：FIPS 140-3 過渡安排</a></li>
<li><a href="{RPS}">金管局：指定零售支付系統監察附加指引</a></li>
</ul>''')
FULL['pci-dss-v4-0-12-4-2-2']=dict(base='news__pci-dss-v4-0-12-4-2-2',cat='知識',date=D,
title='服務供應商怎樣做到 PCI DSS 要求 12.4.2？每季五項檢查',
seo='PCI DSS 要求 12.4.2：服務供應商每三個月的五項檢查｜安律國際',
desc='PCI DSS v4.0.1 要求 12.4.2 只適用於服務供應商：至少每三個月檢查員工有沒有按政策做事。本文整理五項檢查重點、12.4.2.1 的紀錄要求與常見錯誤。',
body='''
<p><strong>先講答案：</strong>PCI DSS v4.0.1 要求 12.4.2 只適用於服務供應商，例如支付網關、電子錢包與代管服務商。企業須至少每三個月檢查一次，確認員工有按照安全政策與操作程序工作，並由不負責該項工作的人執行檢查。</p>
<h2>每三個月要檢查哪五項？</h2>
<ul>
<li><strong>每日日誌檢視</strong><br/>確認日誌檢視按時完成、異常有人跟進。PCI DSS v4.0.1 要求以自動化機制檢視日誌，例如 SIEM 或日誌分析工具。</li>
<li><strong>網絡安全控制的配置檢視</strong><br/>防火牆等規則須至少每六個月檢視一次；每季檢查時，確認檢視有如期進行、變更經過批准並有測試。</li>
<li><strong>新系統套用配置標準</strong><br/>抽查新增的伺服器、網絡設備與資料庫，確認已按公司的安全配置標準設定。</li>
<li><strong>回應安全警示</strong><br/>抽查警示紀錄，確認按事故應變計劃處理，並有結案紀錄。</li>
<li><strong>變更管理程序</strong><br/>抽查變更紀錄，確認有影響評估、批准、測試與還原方案。</li>
</ul>
<h2>要求 12.4.2.1：要留什麼紀錄？</h2>
<ul>
<li>檢查結果</li>
<li>發現有工作未完成時，已採取的補救行動</li>
<li>由負責 PCI DSS 合規計劃的人員檢視並簽署</li>
</ul>
<h2>審核時常見的問題</h2>
<ul>
<li><strong>由當事人檢查自己的工作：</strong>防火牆管理員不應檢查自己的規則檢視。</li>
<li><strong>只有簽名，沒有抽查內容：</strong>應寫明抽查了哪些日子、哪些系統、看到什麼。</li>
<li><strong>年底一次過補做四季：</strong>QSA 會看紀錄的日期，補做的紀錄不能證明控制措施全年有效。</li>
</ul>
<h2>常見問題</h2>
<p><strong>Q：商戶需要做這項檢查嗎？</strong><br/>A：要求 12.4.2 只適用於服務供應商。商戶不用按這項要求提交紀錄，但同樣的做法有助避免政策寫了卻沒有人執行。</p>
<p><strong>Q：這與內部審核有什麼不同？</strong><br/>A：內部審核看整套制度；這項檢查只看上述日常工作有沒有如期完成，範圍較小、頻率較高。</p>
<p>想集中管理每季檢查的時間與證據，可參考 <a href="~/secucompliance">SecuCompliance</a>。</p>
<h2>參考資料</h2>
<ul><li><a href="https://www.pcisecuritystandards.org/document_library/">PCI SSC 文件庫：PCI DSS v4.0.1 要求 12.4.2、12.4.2.1</a></li></ul>''')
FULL['pci-approved-scanning-vendor-asv']=dict(base='news__pci-approved-scanning-vendor-asv',cat='知識',date=D,
title='ASV 掃描是什麼？香港商戶幾時需要做',
seo='ASV 掃描是什麼？PCI DSS 每季外部漏洞掃描與香港商戶須知｜安律國際',
desc='ASV 是 PCI SSC 認可的外部漏洞掃描供應商。本文說明香港哪些商戶要每三個月做 ASV 掃描、要掃描什麼、不合格怎麼辦，以及怎樣揀選供應商。',
body='''
<p><strong>先講答案：</strong>ASV（Approved Scanning Vendor）是 PCI SSC 認可的外部漏洞掃描供應商。PCI DSS v4.0.1 要求 11.3.2 訂明，適用的企業須至少每三個月由 ASV 掃描一次對外系統，並取得合格結果。用免費工具自己掃描，不能代替。</p>
<h2>香港哪些商戶要做？</h2>
<ul>
<li><strong>接受 QSA 審核的商戶與服務供應商：</strong>需要，每年至少四次。</li>
<li><strong>網店：</strong>不論顧客被轉到支付網關付款，還是用 iframe 嵌入付款表單，2025 年修訂後的 SAQ A 都包括 ASV 掃描（<a href="https://www.pcisecuritystandards.org/faqs/1604">PCI SSC FAQ 1604</a>）。</li>
<li><strong>只用獨立信用卡機的門店：</strong>視乎 SAQ 類型，部分類型不需要。以問卷內容與收單銀行的指示為準。</li>
</ul>
<h2>要掃描什麼？</h2>
<p>所有對外、可能接觸持卡人資料環境的 IP 與域名，而不只是首頁。常被漏掉的包括：</p>
<ul>
<li>支付頁面與管理後台</li>
<li>支付 API</li>
<li>對外開放的測試網站</li>
<li>VPN 與遠端管理主機</li>
</ul>
<h2>怎樣才算合格？</h2>
<p>一般而言，發現 CVSS 4.0 分或以上的漏洞即屬不合格，要修補後重新掃描，直至取得合格報告。若屬誤報，可向 ASV 提交證據申請覆核。常見原因與處理方法，見〈<a href="~/news/why-your-asv-scan-keeps-failing-cvss-thresholds-false-positives-what-to-fix">為什麼 ASV 掃描總是不通過</a>〉。</p>
<h2>ASV 與一般掃描工具有什麼不同？</h2>
<p>PCI SSC 認可的是整套服務，而不只是一個工具：</p>
<ul>
<li><strong>掃描方案：</strong>在 PCI SSC 的測試環境通過檢驗</li>
<li><strong>執行人員：</strong>每年通過 PCI SSC 的考核</li>
<li><strong>報告：</strong>有統一格式，收單銀行與 QSA 都能核對</li>
</ul>
<h2>揀選 ASV 時看什麼？</h2>
<ol>
<li>在 <a href="https://www.pcisecuritystandards.org/assessors_and_solutions/approved_scanning_vendors/">PCI SSC 官方名單</a>查證公司名稱</li>
<li>報價包括多少個 IP 或域名、是否包括重新掃描</li>
<li>誤報由誰處理、需時多久</li>
<li>能否以中文溝通修補次序</li>
</ol>
<p>安律國際於 2025 年 10 月列入 PCI SSC 官方 ASV 名單，同時具備 QSA、3DS 與 PIN Security 資格。掃描範圍與收費見 <a href="~/pci-asv-buy-online">ASV 掃描方案</a>。</p>
<h2>常見問題</h2>
<p><strong>Q：做了 ASV 掃描，是否等於符合 PCI DSS？</strong><br/>A：不等於。ASV 掃描只是其中一項要求，商戶還要完成 SAQ 或 QSA 審核。</p>
<p><strong>Q：漏了一季怎麼辦？</strong><br/>A：盡快補做並保留說明，同時通知收單銀行或 QSA，由他們判斷如何處理。</p>
<p><strong>Q：ASV 掃描可以代替滲透測試嗎？</strong><br/>A：不可以，兩者是不同要求，見〈<a href="~/news/pci-dss-vulnerability-scan-vs-penetration-test">漏洞掃描不是滲透測試</a>〉。</p>''')
FULL['iso-27701-hong-kong-privacy']=dict(base='news__who-protects-your-personal-privacy-understanding-the-iso-27701-privacy-information-management-system',cat='知識',date=D,
title='ISO 27701:2025 是什麼？與香港《私隱條例》有什麼關係',
seo='ISO 27701:2025 與香港《私隱條例》：私隱資訊管理系統入門｜安律國際',
desc='ISO 27701:2025 已成為獨立標準，不必先有 ISO 27001。本文說明它與香港《個人資料（私隱）條例》的關係、哪些企業適合推行，以及修例建議下可以先做的準備。',
body=f'''
<p><strong>先講答案：</strong>ISO/IEC 27701 是私隱資訊管理系統（PIMS）的國際標準，2025 年新版可以單獨推行，不必先取得 ISO 27001。它不是香港法例，取得證書也不等於自動符合《個人資料（私隱）條例》，但能幫企業有系統地做到條例要求，並留下證據。</p>
<h2>ISO 27701 與 ISO 27001 有什麼分別？</h2>
<ul>
<li><strong>ISO 27001：</strong>管理所有資訊的安全，重點是保密、完整與可用</li>
<li><strong>ISO 27701：</strong>管理個人資料，重點是為什麼收集、怎樣使用、保留多久、交給誰，以及當事人的權利</li>
</ul>
<p>舊版 ISO 27701 是 ISO 27001 的延伸，必須一併推行；2025 年 10 月發布的新版已改為獨立標準。已持有舊版證書的企業，應向認證機構查詢過渡安排。</p>
<h2>與香港《私隱條例》怎樣對應？</h2>
<p><a href="{PDPO}">《個人資料（私隱）條例》（第 486 章）</a>的核心是六項保障資料原則。以下是常見的對應方式：</p>
<ul>
<li><strong>第 1 原則：收集目的及方式</strong><br/>列明每項資料的用途，不收集超出需要的資料</li>
<li><strong>第 2 原則：準確性與保留期間</strong><br/>訂明保留期限，到期刪除，並要求資料處理者照做</li>
<li><strong>第 3 原則：使用</strong><br/>改變用途前取得同意</li>
<li><strong>第 4 原則：保安</strong><br/>採取切實可行的保安措施，並以合約或其他方法規範資料處理者</li>
<li><strong>第 5 原則：公開</strong><br/>公開私隱政策與做法</li>
<li><strong>第 6 原則：查閱及改正</strong><br/>有程序處理當事人的要求，並在法定期限內回覆</li>
</ul>
<h2>修例建議說了什麼？</h2>
<p>2026 年 12 月，政府就修訂《私隱條例》提出建議。重點包括：</p>
<ul>
<li>知悉資料外洩後 48 小時內，向私隱專員公署及受影響人士通報</li>
<li>引入行政罰款，上限為 800 萬港元；若上年度本地營業額超過 8,000 萬港元，則為本地營業額的 10%</li>
<li>直接規管資料處理者</li>
<li>要求訂明並公開個人資料的保留期限政策</li>
</ul>
<p><strong>留意：以上是建議，不是現行法例。</strong>截至 2026 年 12 月，向公署通報資料外洩仍屬自願性質，但公署強烈建議通報。</p>
<h2>哪些企業適合推行？</h2>
<ul>
<li>持有大量會員資料的零售、電商與服務業</li>
<li>代客戶處理個人資料的供應商，例如雲端、客戶服務、薪酬與市場推廣服務</li>
<li>處理敏感資料的醫療、教育與金融機構</li>
<li>有歐盟客戶、需要同時回應 GDPR 的企業</li>
</ul>
<p>規模較小的企業不一定要取得證書，可先做個人資料盤點與事故應變計劃。</p>
<h2>可以先做的五件事</h2>
<ol>
<li>列出持有哪些個人資料、放在哪裏、誰可以存取</li>
<li>找出沒有用途或已過期的資料，安排刪除</li>
<li>列出所有接觸個人資料的外判商，檢查合約有沒有保安與通報條款</li>
<li>寫好資料外洩應變計劃，訂明誰判斷、誰通報</li>
<li>每年至少演習一次，測試能否在 48 小時內整理好所需資料</li>
</ol>
<h2>常見問題</h2>
<p><strong>Q：取得 ISO 27701 證書，就符合《私隱條例》嗎？</strong><br/>A：不能這樣說。證書證明管理系統符合標準，是否符合法例仍要看實際處理個人資料的情況。</p>
<p><strong>Q：未有 ISO 27001，可以直接做 ISO 27701 嗎？</strong><br/>A：可以，2025 年新版是獨立標準。</p>
<p><strong>Q：安律國際會發出證書嗎？</strong><br/>A：不會。我們提供<a href="~/personaldata">推行輔導</a>，認證由獨立的認證機構執行。</p>
<h2>參考資料</h2>
<ul>
<li><a href="{PDPO}">電子版香港法例：第 486 章《個人資料（私隱）條例》</a></li>
<li><a href="https://www.pcpd.org.hk/">香港個人資料私隱專員公署</a></li>
<li><a href="{GOV30}">政府新聞公報：強化網絡安全措施、加強維護市民個人資料（2026 年 11 月 30 日）</a></li>
</ul>'''+NOTE)
