
from typing import List, Dict

stock_list = [
  {
    "name": "Dow Jones",
    "symbol": "DJI"
  },
  {
    "name": "NASDAQ",
    "symbol": "IXIC"
  },
  {
    "name": "S&P 500",
    "symbol": "SPX"
  },
  {
    "name": "S&P 500 Mini-SPX",
    "symbol": "XSP"
  },
  {
    "name": "Agilent",
    "symbol": "A"
  },
  {
    "name": "Alcoa",
    "symbol": "AA"
  },
  {
    "name": "Alternative Access First Priority CLO Bond ETF",
    "symbol": "AAA"
  },
  {
    "name": "Amplius Aggressive Asset Allocation ETF",
    "symbol": "AAAA"
  },
  {
    "name": "Goldman Sachs Physical Gold ETF",
    "symbol": "AAAU"
  },
  {
    "name": "Artius II Acquisition Inc",
    "symbol": "AACB"
  },
  {
    "name": "Artius II Acquisition Inc",
    "symbol": "AACBR"
  },
  {
    "name": "Artius II Acquisition Corp.",
    "symbol": "AACBU"
  },
  {
    "name": "ATA Creativity Global",
    "symbol": "AACG"
  },
  {
    "name": "ARMADA ACQUISITION CORP II",
    "symbol": "AACI"
  },
  {
    "name": "ARMADA ACQUISITION CORP II UNIT 1 COM & 1 WT EXP",
    "symbol": "AACIU"
  },
  {
    "name": "Armada Acquisition Corp. I Warrant",
    "symbol": "AACIW"
  },
  {
    "name": "Artius Acquisition Inc Warrant",
    "symbol": "AACQW"
  },
  {
    "name": "Ares Acquisition Corp II",
    "symbol": "AACT"
  },
  {
    "name": "ARES ACQUISITION CORPORATION II UNIT 1 CL A & 1/2 WT",
    "symbol": "AACT.U"
  },
  {
    "name": "ARES ACQUISITION CORPORATION II C/WTS (TO PUR COM)",
    "symbol": "AACT.WS"
  },
  {
    "name": "AdvisorShares Dorsey Wright ADR ETF",
    "symbol": "AADR"
  },
  {
    "name": "American Airlines",
    "symbol": "AAL"
  },
  {
    "name": "Leverage Shares 2X Long AAL Daily ETF",
    "symbol": "AALG"
  },
  {
    "name": "AA Mission Acquisition Corp.",
    "symbol": "AAM"
  },
  {
    "name": "AA Mission Acquisition Redeemable Units Class A",
    "symbol": "AAM.U"
  },
  {
    "name": "AA MISSION ACQUISITION CORP",
    "symbol": "AAM.WS"
  },
  {
    "name": "Atlantic American",
    "symbol": "AAME"
  },
  {
    "name": "Acadian Asset Management Inc.",
    "symbol": "AAMI"
  },
  {
    "name": "Applied Optoelectronics",
    "symbol": "AAOI"
  },
  {
    "name": "AAON Inc",
    "symbol": "AAON"
  },
  {
    "name": "Advance Auto Parts",
    "symbol": "AAP"
  },
  {
    "name": "GraniteShares 2x Long AAPL Daily ETF",
    "symbol": "AAPB"
  },
  {
    "name": "Direxion Daily AAPL Bear 1X Shares",
    "symbol": "AAPD"
  },
  {
    "name": "ASCENTAGE PHARMA GROUP",
    "symbol": "AAPG"
  },
  {
    "name": "Apple",
    "symbol": "AAPL"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 2 Yr to April 2026",
    "symbol": "AAPR"
  },
  {
    "name": "Direxion Daily AAPL Bull 2X Shares",
    "symbol": "AAPU"
  },
  {
    "name": "Roundhill AAPL WeeklyPay ETF",
    "symbol": "AAPW"
  },
  {
    "name": "T-Rex 2X Long Apple Daily Target ETF",
    "symbol": "AAPX"
  },
  {
    "name": "KURV YIELD PREMIUM STRATEGY APPLE (AAPL) ETF",
    "symbol": "AAPY"
  },
  {
    "name": "Aardvark Therapeutics",
    "symbol": "AARD"
  },
  {
    "name": "American Assets",
    "symbol": "AAT"
  },
  {
    "name": "Allied Gold Corp.",
    "symbol": "AAUC"
  },
  {
    "name": "Alpha Architect US Equity ETF",
    "symbol": "AAUS"
  },
  {
    "name": "Alpha Architect Global Factor Equity ETF",
    "symbol": "AAVM"
  },
  {
    "name": "iShares MSCI All Country Asia ex Japan ETF",
    "symbol": "AAXJ"
  },
  {
    "name": "AllianceBernstein Holding LP",
    "symbol": "AB"
  },
  {
    "name": "AMERICAN BATTERY TECHNOLOGY CO",
    "symbol": "ABAT"
  },
  {
    "name": "AbbVie",
    "symbol": "ABBV"
  },
  {
    "name": "Ameris",
    "symbol": "ABCB"
  },
  {
    "name": "AbCellera Biologics",
    "symbol": "ABCL"
  },
  {
    "name": "Alpha Blue Capital US Small Mid Cap Dynamic ETF",
    "symbol": "ABCS"
  },
  {
    "name": "Abeona Therapeutics",
    "symbol": "ABEO"
  },
  {
    "name": "Absolute Select Value ETF",
    "symbol": "ABEQ"
  },
  {
    "name": "Ambev SA",
    "symbol": "ABEV"
  },
  {
    "name": "ABACUS FCF LEADERS ETF",
    "symbol": "ABFL"
  },
  {
    "name": "Asbury",
    "symbol": "ABG"
  },
  {
    "name": "VictoryShares Pioneer Asset-Based Income ETF",
    "symbol": "ABI"
  },
  {
    "name": "Argent Large Cap ETF",
    "symbol": "ABIG"
  },
  {
    "name": "Abacus Global Management",
    "symbol": "ABL"
  },
  {
    "name": "ABACUS FCF REAL ASSETS LEADERS ETF",
    "symbol": "ABLD"
  },
  {
    "name": "ABACUS FCF INTERNATIONAL LEADERS ETF",
    "symbol": "ABLG"
  },
  {
    "name": "ABACUS LIFE INC 9.875% SENIOR NOTES 15/11/2028 USD25",
    "symbol": "ABLLL"
  },
  {
    "name": "Abacus Global Management",
    "symbol": "ABLLW"
  },
  {
    "name": "Abacus FCF Small Cap Leaders ETF",
    "symbol": "ABLS"
  },
  {
    "name": "able view global",
    "symbol": "ABLV"
  },
  {
    "name": "ABLVW ABLE VIEW GLOBAL INC C/WTS 30/09/2028 (TO PUR COM)",
    "symbol": "ABLVW"
  },
  {
    "name": "ABM Industries Inc",
    "symbol": "ABM"
  },
  {
    "name": "Airbnb, Inc.",
    "symbol": "ABNB"
  },
  {
    "name": "YieldMax ABNB Option Income Strategy ETF",
    "symbol": "ABNY"
  },
  {
    "name": "Acumen Pharmaceuticals, Inc.",
    "symbol": "ABOS"
  },
  {
    "name": "ABACUS FCF INNOVATION LEADERS ETF",
    "symbol": "ABOT"
  },
  {
    "name": "ABPRO HLDGS INC",
    "symbol": "ABP"
  },
  {
    "name": "Atlantic Coastal Acquisition II Equity Warrant Exp 13th Jan 2027 Warrant",
    "symbol": "ABPWW"
  },
  {
    "name": "Arbor",
    "symbol": "ABR"
  },
  {
    "name": "Absci Corporation.",
    "symbol": "ABSI"
  },
  {
    "name": "Abbott Laboratories",
    "symbol": "ABT"
  },
  {
    "name": "Abits",
    "symbol": "ABTS"
  },
  {
    "name": "Arbutus Biopharma",
    "symbol": "ABUS"
  },
  {
    "name": "ABVC BioPharma, Inc.",
    "symbol": "ABVC"
  },
  {
    "name": "Above Food Ingredients Inc",
    "symbol": "ABVE"
  },
  {
    "name": "ABOVE FOOD INGREDIENTS INC COM NPV",
    "symbol": "ABVEW"
  },
  {
    "name": "Abivax S.A.",
    "symbol": "ABVX"
  },
  {
    "name": "Abacus Flexible Bond Leaders ETF",
    "symbol": "ABXB"
  },
  {
    "name": "Associated Capital",
    "symbol": "AC"
  },
  {
    "name": "Arcosa Inc",
    "symbol": "ACA"
  },
  {
    "name": "Acri Capital Acquisition Equity Warrants Exp 1st Feb 2029 Warrant",
    "symbol": "ACACW"
  },
  {
    "name": "ACADIA Pharmaceuticals",
    "symbol": "ACAD"
  },
  {
    "name": "Atlantic Coastal Acquisition Corp",
    "symbol": "ACAH"
  },
  {
    "name": "Atlantic Coastal Acquisition Corp.",
    "symbol": "ACAHU"
  },
  {
    "name": "Atlantic Coastal Acquisition Corp. Warrant",
    "symbol": "ACAHW"
  },
  {
    "name": "Acamar Partners Acquisition Corp",
    "symbol": "ACAMW"
  },
  {
    "name": "American Capital",
    "symbol": "ACAS"
  },
  {
    "name": "Aurora Cannabis Inc",
    "symbol": "ACB"
  },
  {
    "name": "Ace Global Business Acquisition Ltd",
    "symbol": "ACBA"
  },
  {
    "name": "Ace Global Business Acquisition Ltd Warrant",
    "symbol": "ACBAW"
  },
  {
    "name": "ACCO Brands Corp",
    "symbol": "ACCO"
  },
  {
    "name": "ACCESS NEWSWIRE INC",
    "symbol": "ACCS"
  },
  {
    "name": "ProFrac Holding Corp.",
    "symbol": "ACDC"
  },
  {
    "name": "Accel Entertainment Inc",
    "symbol": "ACEL"
  },
  {
    "name": "ALPS Clean Energy ETF",
    "symbol": "ACES"
  },
  {
    "name": "Adicet Bio, Inc.",
    "symbol": "ACET"
  },
  {
    "name": "Acorn Energy, Inc.",
    "symbol": "ACFN"
  },
  {
    "name": "Arch Capital",
    "symbol": "ACGL"
  },
  {
    "name": "Arch Capital Group Ltd.",
    "symbol": "ACGLN"
  },
  {
    "name": "Arch Capital Group Ltd.-Depositary Shares 1/1,000th 5.45%",
    "symbol": "ACGLO"
  },
  {
    "name": "Aceragen, Inc.",
    "symbol": "ACGN"
  },
  {
    "name": "American Century Large Cap Growth ETF",
    "symbol": "ACGR"
  },
  {
    "name": "Acadia Healthcare",
    "symbol": "ACHC"
  },
  {
    "name": "Achilles Therapeutics plc",
    "symbol": "ACHL"
  },
  {
    "name": "Archer Aviation Inc.",
    "symbol": "ACHR"
  },
  {
    "name": "Archer Aviation Inc. WTS 2026/09/16 11.5C",
    "symbol": "ACHR.WS"
  },
  {
    "name": "Achieve Life Sciences, Inc.",
    "symbol": "ACHV"
  },
  {
    "name": "Albertsons Companies, Inc.",
    "symbol": "ACI"
  },
  {
    "name": "American Coastal Insurance Corporation",
    "symbol": "ACIC"
  },
  {
    "name": "Aptus Collared Investment Opportunity ETF",
    "symbol": "ACIO"
  },
  {
    "name": "AC Immune SA",
    "symbol": "ACIU"
  },
  {
    "name": "ACI Worldwide Inc",
    "symbol": "ACIW"
  },
  {
    "name": "AMERICAN CENTURY LARGE CAP EQUITY ETF",
    "symbol": "ACLC"
  },
  {
    "name": "TCW AAA CLO ETF",
    "symbol": "ACLO"
  },
  {
    "name": "Axcelis",
    "symbol": "ACLS"
  },
  {
    "name": "ARCELLX, INC.",
    "symbol": "ACLX"
  },
  {
    "name": "AECOM",
    "symbol": "ACM"
  },
  {
    "name": "Acm Research Inc.",
    "symbol": "ACMR"
  },
  {
    "name": "Accenture PLC",
    "symbol": "ACN"
  },
  {
    "name": "ACNB Corp",
    "symbol": "ACNB"
  },
  {
    "name": "Marketwise Inc Warrant",
    "symbol": "ACND.WS"
  },
  {
    "name": "Ascent Industries Co.",
    "symbol": "ACNT"
  },
  {
    "name": "ALPHA COGNITION INC",
    "symbol": "ACOG"
  },
  {
    "name": "ACLARION, INC",
    "symbol": "ACON"
  },
  {
    "name": "Aclarion, Inc.",
    "symbol": "ACONU"
  },
  {
    "name": "Aclarion Equity Warrant Exp 1st Dec 2026 Warrant",
    "symbol": "ACONW"
  },
  {
    "name": "Aberdeen Income Credit Strategies Fund",
    "symbol": "ACP"
  },
  {
    "name": "ACRES Commercial Realty Corp.",
    "symbol": "ACR"
  },
  {
    "name": "Ares Commercial Real Estate",
    "symbol": "ACRE"
  },
  {
    "name": "Aclaris Therapeutics",
    "symbol": "ACRS"
  },
  {
    "name": "Acrivon Therapeutics, Inc.",
    "symbol": "ACRV"
  },
  {
    "name": "American Customer Satisfaction ETF",
    "symbol": "ACSI"
  },
  {
    "name": "Enact Holdings Inc.",
    "symbol": "ACT"
  },
  {
    "name": "ArcLight Clean Transition Corp.",
    "symbol": "ACTCU"
  },
  {
    "name": "Acacia Research",
    "symbol": "ACTG"
  },
  {
    "name": "Actuate Therapeutics Inc",
    "symbol": "ACTU"
  },
  {
    "name": "LeaderShares Activist Leaders ETF",
    "symbol": "ACTV"
  },
  {
    "name": "Acme United",
    "symbol": "ACU"
  },
  {
    "name": "Virtus AllianzGI Diversified Income & Convertible Fund",
    "symbol": "ACV"
  },
  {
    "name": "ACV Auctions Inc.",
    "symbol": "ACVA"
  },
  {
    "name": "American Conservative Values ETF",
    "symbol": "ACVF"
  },
  {
    "name": "Advent Convertible Bond ETF",
    "symbol": "ACVT"
  },
  {
    "name": "iShares MSCI ACWI ETF",
    "symbol": "ACWI"
  },
  {
    "name": "iShares MSCI Global Min Vol Factor ETF",
    "symbol": "ACWV"
  },
  {
    "name": "iShares MSCI ACWI ex U.S. ETF",
    "symbol": "ACWX"
  },
  {
    "name": "Acurx Pharmaceuticals, LLC*",
    "symbol": "ACXP"
  },
  {
    "name": "Adagene",
    "symbol": "ADAG"
  },
  {
    "name": "Adaptimmune Therapeutics PLC",
    "symbol": "ADAP"
  },
  {
    "name": "Adobe",
    "symbol": "ADBE"
  },
  {
    "name": "Leverage Shares 2X Long ADBE Daily ETF",
    "symbol": "ADBG"
  },
  {
    "name": "Agree",
    "symbol": "ADC"
  },
  {
    "name": "ADC Therapeutics SA",
    "symbol": "ADCT"
  },
  {
    "name": "Color Star Technology Co. Ltd",
    "symbol": "ADD"
  },
  {
    "name": "Adeia",
    "symbol": "ADEA"
  },
  {
    "name": "26 Capital Acquisition Corp",
    "symbol": "ADER"
  },
  {
    "name": "Anfield Dynamic Fixed Income ETF",
    "symbol": "ADFI"
  },
  {
    "name": "Adagio Medical Holdings, Inc.",
    "symbol": "ADGM"
  },
  {
    "name": "Analog Devices",
    "symbol": "ADI"
  },
  {
    "name": "Adial Pharmaceuticals",
    "symbol": "ADIL"
  },
  {
    "name": "SmartETFs Asia Pacific Dividend Builder ETF",
    "symbol": "ADIV"
  },
  {
    "name": "Archer-Daniels Midland",
    "symbol": "ADM"
  },
  {
    "name": "ADMA Biologics",
    "symbol": "ADMA"
  },
  {
    "name": "Aptus Drawdown Managed Equity ETF",
    "symbol": "ADME"
  },
  {
    "name": "Adamas Pharmaceuticals",
    "symbol": "ADMS"
  },
  {
    "name": "Advent Technologies Holdings, Inc.",
    "symbol": "ADN"
  },
  {
    "name": "Adient PLC",
    "symbol": "ADNT"
  },
  {
    "name": "Advent Technologies Holdings, Inc. Warrant",
    "symbol": "ADNWW"
  },
  {
    "name": "Edoc Acquisition Corp Warrant 2027/11/30 11.5C",
    "symbol": "ADOCW"
  },
  {
    "name": "Automatic Data Processing Inc",
    "symbol": "ADP"
  },
  {
    "name": "Adaptive Biotechnologies Corp",
    "symbol": "ADPT"
  },
  {
    "name": "ADAPTIV SELECT ETF",
    "symbol": "ADPV"
  },
  {
    "name": "ADS TEC ENERGY PLC",
    "symbol": "ADSE"
  },
  {
    "name": "ADS TEC ENERGY PLC C/WTS (TO PUR COM)",
    "symbol": "ADSEW"
  },
  {
    "name": "Autodesk",
    "symbol": "ADSK"
  },
  {
    "name": "Adt Inc.",
    "symbol": "ADT"
  },
  {
    "name": "Adtran",
    "symbol": "ADTN"
  },
  {
    "name": "ADiTx Therapeutics",
    "symbol": "ADTX"
  },
  {
    "name": "Aduro Clean Technologies (Uplisting)",
    "symbol": "ADUR"
  },
  {
    "name": "Addus HomeCare",
    "symbol": "ADUS"
  },
  {
    "name": "Advantage Solutions Inc.",
    "symbol": "ADV"
  },
  {
    "name": "Advanced Biomed Inc.",
    "symbol": "ADVB"
  },
  {
    "name": "Matthews Asia Dividend Active ETF",
    "symbol": "ADVE"
  },
  {
    "name": "Adverum Biotechnologies",
    "symbol": "ADVM"
  },
  {
    "name": "Advantage Solutions Inc.",
    "symbol": "ADVWW"
  },
  {
    "name": "Adams Diversified Equity Fund",
    "symbol": "ADX"
  },
  {
    "name": "Addex Therapeutics Ltd",
    "symbol": "ADXN"
  },
  {
    "name": "AEBI SCHMIDT HOLDING AG",
    "symbol": "AEBI"
  },
  {
    "name": "Ameren",
    "symbol": "AEE"
  },
  {
    "name": "Aberdeen Emerging Markets Equity Income Fund, Inc.",
    "symbol": "AEF"
  },
  {
    "name": "Aegon Funding Company LLC",
    "symbol": "AEFC"
  },
  {
    "name": "Aegon NV",
    "symbol": "AEG"
  },
  {
    "name": "Aesther Healthcare Acquisition Corp",
    "symbol": "AEHAU"
  },
  {
    "name": "Antelope Enterprise Holdings Limited",
    "symbol": "AEHL"
  },
  {
    "name": "Aehr Test",
    "symbol": "AEHR"
  },
  {
    "name": "Alset EHome International Inc.",
    "symbol": "AEI"
  },
  {
    "name": "Advanced",
    "symbol": "AEIS"
  },
  {
    "name": "Agnico Eagle Mines",
    "symbol": "AEM"
  },
  {
    "name": "Aethlon Medical",
    "symbol": "AEMD"
  },
  {
    "name": "Anfield Enhanced Market ETF",
    "symbol": "AEMS"
  },
  {
    "name": "Alliance Entertainment Holding Corp.",
    "symbol": "AENT"
  },
  {
    "name": "Alliance Entertainment Holding Corporation",
    "symbol": "AENTW"
  },
  {
    "name": "American Eagle Outfitters",
    "symbol": "AEO"
  },
  {
    "name": "AEON Biopharma",
    "symbol": "AEON"
  },
  {
    "name": "American Electric Power",
    "symbol": "AEP"
  },
  {
    "name": "American Electric Power Company Inc",
    "symbol": "AEPPL"
  },
  {
    "name": "AMERICAN ELEC PWR 6.125% CORPORATE UNITS 15/08/2025",
    "symbol": "AEPPZ"
  },
  {
    "name": "AerCap Holdings NV",
    "symbol": "AER"
  },
  {
    "name": "Aeries Technology, Inc.",
    "symbol": "AERT"
  },
  {
    "name": "Worldwide Webb Acquisition Equity Warrant Exp 20th Oct 2026 Warrant",
    "symbol": "AERTW"
  },
  {
    "name": "AES Corp",
    "symbol": "AES"
  },
  {
    "name": "Atlas Energy Solutions Inc.",
    "symbol": "AESI"
  },
  {
    "name": "Anfield U.S. Equity Sector Rotation ETF",
    "symbol": "AESR"
  },
  {
    "name": "BITWISE ETHEREUM STRATEGY ETF",
    "symbol": "AETH"
  },
  {
    "name": "Aeva Technologies Inc.",
    "symbol": "AEVA"
  },
  {
    "name": "Aeva Technologies Inc. Warrant",
    "symbol": "AEVAW"
  },
  {
    "name": "AudioEye, Inc.",
    "symbol": "AEYE"
  },
  {
    "name": "AllianceBernstein National Municipal Income Fund",
    "symbol": "AFB"
  },
  {
    "name": "Affinity Bancshares, Inc.",
    "symbol": "AFBI"
  },
  {
    "name": "Advanced Flower Capital Inc",
    "symbol": "AFCG"
  },
  {
    "name": "AFC Gamma Inc",
    "symbol": "AFCGV"
  },
  {
    "name": "American",
    "symbol": "AFG"
  },
  {
    "name": "American Financial Group Inc",
    "symbol": "AFGB"
  },
  {
    "name": "American Financial Group, Inc.",
    "symbol": "AFGC"
  },
  {
    "name": "American Financial Group Inc",
    "symbol": "AFGD"
  },
  {
    "name": "American Financial Group Inc",
    "symbol": "AFGE"
  },
  {
    "name": "Anfield Universal Fixed Income Etf",
    "symbol": "AFIF"
  },
  {
    "name": "Allspring Broad Market Core Bond Etf",
    "symbol": "AFIX"
  },
  {
    "name": "Aimei Health Technology Co Ltd",
    "symbol": "AFJK"
  },
  {
    "name": "AIMEI HEALTH TECHNOLOGY CO LTD COM USD0.0001 (SUB/RIGHTS 17/11/2028)",
    "symbol": "AFJKR"
  },
  {
    "name": "Aimei Health Technology Co., Ltd",
    "symbol": "AFJKU"
  },
  {
    "name": "VanEck Africa Index ETF",
    "symbol": "AFK"
  },
  {
    "name": "Aflac",
    "symbol": "AFL"
  },
  {
    "name": "First Trust Active Factor Large Cap ETF",
    "symbol": "AFLG"
  },
  {
    "name": "First Trust Active Factor Mid Cap ETF",
    "symbol": "AFMC"
  },
  {
    "name": "ARS Focused Opportunities Strategy ETF",
    "symbol": "AFOS"
  },
  {
    "name": "Forafric Global",
    "symbol": "AFRI"
  },
  {
    "name": "Forafric Global",
    "symbol": "AFRIW"
  },
  {
    "name": "Affirm Holdings, Inc.",
    "symbol": "AFRM"
  },
  {
    "name": "ABRDN FOCUSED US SMALL CAP ACTIVE ETF",
    "symbol": "AFSC"
  },
  {
    "name": "First Trust Active Factor Small Cap ETF",
    "symbol": "AFSM"
  },
  {
    "name": "Afya Limited",
    "symbol": "AFYA"
  },
  {
    "name": "First Majestic Silver",
    "symbol": "AG"
  },
  {
    "name": "ALLIED GAMING & ENTMT INC",
    "symbol": "AGAE"
  },
  {
    "name": "AGCO Corp",
    "symbol": "AGCO"
  },
  {
    "name": "Alpine Global Dynamic Dividend Fund",
    "symbol": "AGD"
  },
  {
    "name": "ABRDN EMERGING MARKETS DIVIDEND ACTIVE ETF",
    "symbol": "AGEM"
  },
  {
    "name": "Agenus",
    "symbol": "AGEN"
  },
  {
    "name": "Agrify",
    "symbol": "AGFY"
  },
  {
    "name": "iShares Core U.S. Aggregate Bond ETF",
    "symbol": "AGG"
  },
  {
    "name": "Astoria Dynamic Core US Fixed Income ETF",
    "symbol": "AGGA"
  },
  {
    "name": "Simplify Aggregate Bond ETF",
    "symbol": "AGGH"
  },
  {
    "name": "Harbor Disciplined Bond ETF",
    "symbol": "AGGS"
  },
  {
    "name": "WisdomTree Yield Enhanced U.S. Aggregate Bond Fund",
    "symbol": "AGGY"
  },
  {
    "name": "Aureus Greenway Holdings Inc.",
    "symbol": "AGH"
  },
  {
    "name": "Alamos",
    "symbol": "AGI"
  },
  {
    "name": "iShares Inflation Hedged U.S. Aggregate Bond ETF",
    "symbol": "AGIH"
  },
  {
    "name": "AgiiPlus",
    "symbol": "AGII"
  },
  {
    "name": "Agios Pharmaceuticals",
    "symbol": "AGIO"
  },
  {
    "name": "KraneShares Artificial Intelligence and Technology ETF",
    "symbol": "AGIX"
  },
  {
    "name": "agilon health, inc.",
    "symbol": "AGL"
  },
  {
    "name": "Federal Agricultural Mortgage",
    "symbol": "AGM"
  },
  {
    "name": "Federal Agricultural Mortgage Corp",
    "symbol": "AGM.A"
  },
  {
    "name": "AGM Group Holding Inc.",
    "symbol": "AGMH"
  },
  {
    "name": "Themes Silver Miners ETF",
    "symbol": "AGMI"
  },
  {
    "name": "AGNC Investment Corp",
    "symbol": "AGNC"
  },
  {
    "name": "AGNC INVESTMENT CORP DEP SHS REPSTG 1/1000TH PFD SER G",
    "symbol": "AGNCL"
  },
  {
    "name": "AGNC Investment Corp",
    "symbol": "AGNCM"
  },
  {
    "name": "AGNC Investment Corp. - 1/1,000th  7.00%",
    "symbol": "AGNCN"
  },
  {
    "name": "AGNC Investment Corp.",
    "symbol": "AGNCO"
  },
  {
    "name": "AGNC Investment Corp",
    "symbol": "AGNCP"
  },
  {
    "name": "Global X Aging Population ETF",
    "symbol": "AGNG"
  },
  {
    "name": "Assured Guaranty",
    "symbol": "AGO"
  },
  {
    "name": "Adaptive Alpha Opportunities ETF",
    "symbol": "AGOX"
  },
  {
    "name": "ProShares Ultra Silver",
    "symbol": "AGQ"
  },
  {
    "name": "FIRST TRUST ACTIVE GLOBAL QUALITY INCOME ETF",
    "symbol": "AGQI"
  },
  {
    "name": "Avangrid",
    "symbol": "AGR"
  },
  {
    "name": "iShares Interest Rate Hedged U.S. Aggregate Bond ETF",
    "symbol": "AGRH"
  },
  {
    "name": "AGRIFORCE GROWING SYSTEMS LTD.",
    "symbol": "AGRI"
  },
  {
    "name": "AgriFORCE Growing Systems Ltd Warrant",
    "symbol": "AGRIW"
  },
  {
    "name": "Adecoagro SA",
    "symbol": "AGRO"
  },
  {
    "name": "ALLSPRING LT LARGE GROWTH ETF",
    "symbol": "AGRW"
  },
  {
    "name": "Agroz Inc",
    "symbol": "AGRZ"
  },
  {
    "name": "Applied Genetic",
    "symbol": "AGTC"
  },
  {
    "name": "Argan",
    "symbol": "AGX"
  },
  {
    "name": "Agilysys",
    "symbol": "AGYS"
  },
  {
    "name": "iShares Agency Bond ETF",
    "symbol": "AGZ"
  },
  {
    "name": "WisdomTree Interest Rate Hedged U.S. Aggregate Bond Fund",
    "symbol": "AGZD"
  },
  {
    "name": "AdaptHealth Corp.",
    "symbol": "AHCO"
  },
  {
    "name": "Akso Health Group",
    "symbol": "AHG"
  },
  {
    "name": "Armada Hoffler Properties",
    "symbol": "AHH"
  },
  {
    "name": "ADVANCED HEALTH INTELLIGENCE LTD SPON ADS EACH REP 7 ORD SHS",
    "symbol": "AHI"
  },
  {
    "name": "Aspen Insurance Holdings Ltd.",
    "symbol": "AHL"
  },
  {
    "name": "American Beacon AHL Trend ETF",
    "symbol": "AHLT"
  },
  {
    "name": "AmeriHome, Inc.",
    "symbol": "AHM"
  },
  {
    "name": "American Healthcare REIT",
    "symbol": "AHR"
  },
  {
    "name": "Ashford Hospitality",
    "symbol": "AHT"
  },
  {
    "name": "American Century Select High Yield ETF",
    "symbol": "AHYB"
  },
  {
    "name": "C3.ai, Inc.",
    "symbol": "AI"
  },
  {
    "name": "iShares Asia 50 ETF",
    "symbol": "AIA"
  },
  {
    "name": "AIB Acquisition Corp",
    "symbol": "AIB"
  },
  {
    "name": "Direxion Daily AI and Big Data Bear 2X Shares",
    "symbol": "AIBD"
  },
  {
    "name": "Direxion Daily AI and Big Data Bull 2X Shares",
    "symbol": "AIBU"
  },
  {
    "name": "Amplify AI Powered Equity ETF",
    "symbol": "AIEQ"
  },
  {
    "name": "TCW Artificial Intelligence ETF",
    "symbol": "AIFD"
  },
  {
    "name": "Aifeex Nexus Acquisition Corporation",
    "symbol": "AIFE"
  },
  {
    "name": "Aifeex Nexus Acquisition Corporation",
    "symbol": "AIFER"
  },
  {
    "name": "Aifeex Nexus Acquisition Corporation",
    "symbol": "AIFEU"
  },
  {
    "name": "Firefly Neuroscience, Inc.",
    "symbol": "AIFF"
  },
  {
    "name": "AIX Inc.",
    "symbol": "AIFU"
  },
  {
    "name": "American International Group Inc",
    "symbol": "AIG"
  },
  {
    "name": "Senmiao Technology",
    "symbol": "AIHS"
  },
  {
    "name": "American Integrity Insurance Group, Inc.",
    "symbol": "AII"
  },
  {
    "name": "AIM ImmunoTech Inc.",
    "symbol": "AIM"
  },
  {
    "name": "AINOS Inc.",
    "symbol": "AIMD"
  },
  {
    "name": "Ainos Equity Warrants Exp 29 July 2027",
    "symbol": "AIMDW"
  },
  {
    "name": "Albany",
    "symbol": "AIN"
  },
  {
    "name": "Allspring Income Plus Etf",
    "symbol": "AINP"
  },
  {
    "name": "Virtus AllianzGI Artificial Intelligence & Technology Opportunities Fund",
    "symbol": "AIO"
  },
  {
    "name": "AllianzIM U.S. Equity Buffer100 Protection ETF",
    "symbol": "AIOO"
  },
  {
    "name": "PowerFleet, Inc.",
    "symbol": "AIOT"
  },
  {
    "name": "Arteris, Inc.",
    "symbol": "AIP"
  },
  {
    "name": "REX AI EQUITY PREMIUM INCOME ETF",
    "symbol": "AIPI"
  },
  {
    "name": "Defiance AI and Power Infrastructure ETF",
    "symbol": "AIPO"
  },
  {
    "name": "Global X Artificial Intelligence & Technology ETF",
    "symbol": "AIQ"
  },
  {
    "name": "AAR Corp",
    "symbol": "AIR"
  },
  {
    "name": "Apartment Income REIT Corp",
    "symbol": "AIRC"
  },
  {
    "name": "reAlpha Tech Corp.",
    "symbol": "AIRE"
  },
  {
    "name": "Airgain",
    "symbol": "AIRG"
  },
  {
    "name": "Air Industries",
    "symbol": "AIRI"
  },
  {
    "name": "Montana Technologies Corporation",
    "symbol": "AIRJ"
  },
  {
    "name": "MONTANA TECHNOLOGIES CORP C/WTS 14/03/2029(TO PUR COM)",
    "symbol": "AIRJW"
  },
  {
    "name": "THEMES AIRLINES ETF",
    "symbol": "AIRL"
  },
  {
    "name": "Air Methods",
    "symbol": "AIRM"
  },
  {
    "name": "AIRO Group Holdings",
    "symbol": "AIRO"
  },
  {
    "name": "First Trust RBA American Industrial Renaissance ETF",
    "symbol": "AIRR"
  },
  {
    "name": "Airsculpt Technologies",
    "symbol": "AIRS"
  },
  {
    "name": "Air T",
    "symbol": "AIRT"
  },
  {
    "name": "Air T",
    "symbol": "AIRTP"
  },
  {
    "name": "VistaShares Artificial Intelligence Supercycle ETF",
    "symbol": "AIS"
  },
  {
    "name": "Airship AI",
    "symbol": "AISP"
  },
  {
    "name": "AIRSHIP AI HOLDINGS INC C/WTS 21/12/2028(TO PUR COM)",
    "symbol": "AISPW"
  },
  {
    "name": "Applied Industrial",
    "symbol": "AIT"
  },
  {
    "name": "AI TRANSPORTATION ACQUISITION CORP",
    "symbol": "AITR"
  },
  {
    "name": "AI TRANSPORTATION ACQUISITION CORP COM USD0.0001 (SUB/RIGHTS)",
    "symbol": "AITRR"
  },
  {
    "name": "AI Transportation Acquisition Corp.",
    "symbol": "AITRU"
  },
  {
    "name": "Meta Data",
    "symbol": "AIU"
  },
  {
    "name": "Apartment Investment & Management",
    "symbol": "AIV"
  },
  {
    "name": "Amplify Bloomberg AI Value Chain ETF",
    "symbol": "AIVC"
  },
  {
    "name": "WisdomTree International AI Enhanced Value Fund",
    "symbol": "AIVI"
  },
  {
    "name": "WisdomTree U.S. AI Enhanced Value Fund",
    "symbol": "AIVL"
  },
  {
    "name": "Xiao I Corp",
    "symbol": "AIXI"
  },
  {
    "name": "YIELDMAX AI OPTION INCOME STRATEGY ETF",
    "symbol": "AIYY"
  },
  {
    "name": "Assurant",
    "symbol": "AIZ"
  },
  {
    "name": "Assurant Inc",
    "symbol": "AIZN"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 2 Yr to January 2026",
    "symbol": "AJAN"
  },
  {
    "name": "Arthur J. Gallagher",
    "symbol": "AJG"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 2 Yr to July 2026",
    "symbol": "AJUL"
  },
  {
    "name": "Great Ajax Corp",
    "symbol": "AJXA"
  },
  {
    "name": "a.k.a. Brands Holding Corp.",
    "symbol": "AKA"
  },
  {
    "name": "THE FRONTIER ECONOMIC FUND",
    "symbol": "AKAF"
  },
  {
    "name": "Akamai",
    "symbol": "AKAM"
  },
  {
    "name": "Akanda Corp",
    "symbol": "AKAN"
  },
  {
    "name": "Akebia Therapeutics",
    "symbol": "AKBA"
  },
  {
    "name": "Embotelladora Andina SA",
    "symbol": "AKO.A"
  },
  {
    "name": "Embotelladora Andina SA",
    "symbol": "AKO.B"
  },
  {
    "name": "Acadia",
    "symbol": "AKR"
  },
  {
    "name": "Akero Therapeutics",
    "symbol": "AKRO"
  },
  {
    "name": "Akari Therapeutics PLC",
    "symbol": "AKTX"
  },
  {
    "name": "Air Lease",
    "symbol": "AL"
  },
  {
    "name": "Astera Labs, Inc.",
    "symbol": "ALAB"
  },
  {
    "name": "Alberton Acquisition Corp Warrant 2023/11/21 11.5C",
    "symbol": "ALACW"
  },
  {
    "name": "Alger AI Enablers & Adopters ETF",
    "symbol": "ALAI"
  },
  {
    "name": "ALARUM TECHNOLOGIES LTD SPON ADS EACH REP 10 ORD SHS (POST SPLT)",
    "symbol": "ALAR"
  },
  {
    "name": "Albemarle",
    "symbol": "ALB"
  },
  {
    "name": "ALBEMARLE CORP 7.25% DEP SHS REP 1/20TH SER A",
    "symbol": "ALB.PRA"
  },
  {
    "name": "Albireo Pharma, Inc.",
    "symbol": "ALBO"
  },
  {
    "name": "Avalon GloboCare",
    "symbol": "ALBT"
  },
  {
    "name": "Alcon Inc.",
    "symbol": "ALC"
  },
  {
    "name": "Alico",
    "symbol": "ALCO"
  },
  {
    "name": "Alchemy Investments Acquisition Corp 1",
    "symbol": "ALCY"
  },
  {
    "name": "Alchemy Investments Acquisition Corp. 1",
    "symbol": "ALCYU"
  },
  {
    "name": "ALCHEMY INVTS ACQUISITION CORP 1 C/WTS 30/11/2027 (TO PUR ORD)",
    "symbol": "ALCYW"
  },
  {
    "name": "Aldel Financial II Inc",
    "symbol": "ALDF"
  },
  {
    "name": "ALDEL FINL II INC UNIT 26/09/2031 (1 CL A COM & 1/2 WT EXP",
    "symbol": "ALDFU"
  },
  {
    "name": "ALDEL FINL II INC C/WTS 26/09/2031 (TO PUR COM)",
    "symbol": "ALDFW"
  },
  {
    "name": "Aldeyra Therapeutics",
    "symbol": "ALDX"
  },
  {
    "name": "ALLETE Inc",
    "symbol": "ALE"
  },
  {
    "name": "Alector Inc.",
    "symbol": "ALEC"
  },
  {
    "name": "Alexander & Baldwin",
    "symbol": "ALEX"
  },
  {
    "name": "Centurion Acquisition Corp",
    "symbol": "ALF"
  },
  {
    "name": "Centurion Acquisition Corp.",
    "symbol": "ALFUU"
  },
  {
    "name": "CENTURION ACQUISITION CORP C/WTS EXP 31/05/2032 (TO PUR COM)",
    "symbol": "ALFUW"
  },
  {
    "name": "Alamo",
    "symbol": "ALG"
  },
  {
    "name": "Allegro MicroSystems, Inc.",
    "symbol": "ALGM"
  },
  {
    "name": "Align Technology",
    "symbol": "ALGN"
  },
  {
    "name": "Aligos Therapeutics, Inc.",
    "symbol": "ALGS"
  },
  {
    "name": "Allegiant Travel",
    "symbol": "ALGT"
  },
  {
    "name": "Alignment Healthcare, Inc.",
    "symbol": "ALHC"
  },
  {
    "name": "Argent Focused Small Cap ETF",
    "symbol": "ALIL"
  },
  {
    "name": "Alight, Inc.",
    "symbol": "ALIT"
  },
  {
    "name": "Alaska Air",
    "symbol": "ALK"
  },
  {
    "name": "Alkermes PLC",
    "symbol": "ALKS"
  },
  {
    "name": "Alkami Technology, Inc.",
    "symbol": "ALKT"
  },
  {
    "name": "Allstate",
    "symbol": "ALL"
  },
  {
    "name": "Allegion PLC",
    "symbol": "ALLE"
  },
  {
    "name": "Allego Warrant",
    "symbol": "ALLG.WS"
  },
  {
    "name": "Allogene Therapeutics Inc.",
    "symbol": "ALLO"
  },
  {
    "name": "Allarity Therapeutics Inc",
    "symbol": "ALLR"
  },
  {
    "name": "Allot",
    "symbol": "ALLT"
  },
  {
    "name": "SPDR BRIDGEWATER ALL WEATHER ETF",
    "symbol": "ALLW"
  },
  {
    "name": "Ally",
    "symbol": "ALLY"
  },
  {
    "name": "Almonty Industries Inc. (NASDAQ Uplisting)",
    "symbol": "ALM"
  },
  {
    "name": "Alumis Inc.",
    "symbol": "ALMS"
  },
  {
    "name": "Aeluma, Inc.",
    "symbol": "ALMU"
  },
  {
    "name": "Adlai Nortye Ltd.",
    "symbol": "ALN"
  },
  {
    "name": "Allient Inc.",
    "symbol": "ALNT"
  },
  {
    "name": "Alnylam Pharmaceuticals",
    "symbol": "ALNY"
  },
  {
    "name": "AstroNova",
    "symbol": "ALOT"
  },
  {
    "name": "Allspring LT Large Core ETF",
    "symbol": "ALRG"
  },
  {
    "name": "Alarm.com",
    "symbol": "ALRM"
  },
  {
    "name": "Alerus Financial Corp",
    "symbol": "ALRS"
  },
  {
    "name": "Alaska",
    "symbol": "ALSK"
  },
  {
    "name": "Allison Transmission",
    "symbol": "ALSN"
  },
  {
    "name": "Altimmune, Inc.",
    "symbol": "ALT"
  },
  {
    "name": "Alta Equipment Group Inc",
    "symbol": "ALTG"
  },
  {
    "name": "AlTi Global",
    "symbol": "ALTI"
  },
  {
    "name": "Pacer Lunt Large Cap Alternator ETF",
    "symbol": "ALTL"
  },
  {
    "name": "Alto Ingredients, Inc.",
    "symbol": "ALTO"
  },
  {
    "name": "PROSHARES MORNINGSTAR ALTERNATIVES SOLUTION ETF",
    "symbol": "ALTS"
  },
  {
    "name": "Altitude Acquisition Corp.",
    "symbol": "ALTU"
  },
  {
    "name": "Altitude Acquisition Corp",
    "symbol": "ALTUW"
  },
  {
    "name": "Global X Alternative Income ETF",
    "symbol": "ALTY"
  },
  {
    "name": "ALLURION TECHNOLOGIES",
    "symbol": "ALUR"
  },
  {
    "name": "ALLURION TECHNOLOGIES INC C/WTS 31/07/2029 (TO PUR COM)",
    "symbol": "ALUR.WS"
  },
  {
    "name": "Autoliv",
    "symbol": "ALV"
  },
  {
    "name": "Alvotech",
    "symbol": "ALVO"
  },
  {
    "name": "ALVOTECH C/WTS (TO PUR COM)",
    "symbol": "ALVOW"
  },
  {
    "name": "Alexander's",
    "symbol": "ALX"
  },
  {
    "name": "ALX Oncology Holdings",
    "symbol": "ALXO"
  },
  {
    "name": "Alzamend Neuro, Inc",
    "symbol": "ALZN"
  },
  {
    "name": "Antero Midstream Corporation",
    "symbol": "AM"
  },
  {
    "name": "AMALGAMATED FINANCIAL CORP",
    "symbol": "AMAL"
  },
  {
    "name": "Applied Materials",
    "symbol": "AMAT"
  },
  {
    "name": "RH HEDGED MULTI-ASSET INCOME ETF",
    "symbol": "AMAX"
  },
  {
    "name": "Ambarella",
    "symbol": "AMBA"
  },
  {
    "name": "Ambac",
    "symbol": "AMBC"
  },
  {
    "name": "Ambipar Emergency Response",
    "symbol": "AMBI"
  },
  {
    "name": "AMBIPAR EMERGENCY RESPONSE C/WTS (TO PUR COM)",
    "symbol": "AMBI.WS"
  },
  {
    "name": "Ambow Education Holding",
    "symbol": "AMBO"
  },
  {
    "name": "Ardagh Metal Packaging S.A.",
    "symbol": "AMBP"
  },
  {
    "name": "ARDAGH METAL PACKAGING SA C/WTS 04/08/2026 (TO PUR COM)",
    "symbol": "AMBP.WS"
  },
  {
    "name": "Ambiq Micro",
    "symbol": "AMBQ"
  },
  {
    "name": "Amber International Holding",
    "symbol": "AMBR"
  },
  {
    "name": "AMC Entertainment",
    "symbol": "AMC"
  },
  {
    "name": "Applied Micro Circuits",
    "symbol": "AMCC"
  },
  {
    "name": "Amcor plc",
    "symbol": "AMCR"
  },
  {
    "name": "AMC Networks",
    "symbol": "AMCX"
  },
  {
    "name": "Advanced Micro Devices",
    "symbol": "AMD"
  },
  {
    "name": "Direxion Daily AMD Bear 1X Shares",
    "symbol": "AMDD"
  },
  {
    "name": "Leverage Shares 2X Long AMD Daily ETF",
    "symbol": "AMDG"
  },
  {
    "name": "Amphitrite Digital",
    "symbol": "AMDI"
  },
  {
    "name": "GRANITESHARES 2X LONG AMD DAILY ETF",
    "symbol": "AMDL"
  },
  {
    "name": "GRANITESHARES 1X SHORT AMD DAILY ETF",
    "symbol": "AMDS"
  },
  {
    "name": "Roundhill AMD WeeklyPay ETF",
    "symbol": "AMDW"
  },
  {
    "name": "YieldMax AMD Option Income Strategy ETF",
    "symbol": "AMDY"
  },
  {
    "name": "Ametek Inc",
    "symbol": "AME"
  },
  {
    "name": "Amedisys",
    "symbol": "AMED"
  },
  {
    "name": "Affiliated Managers",
    "symbol": "AMG"
  },
  {
    "name": "Amgen",
    "symbol": "AMGN"
  },
  {
    "name": "Prospect Energy Holdings Corp.",
    "symbol": "AMGSU"
  },
  {
    "name": "American Homes 4 Rent",
    "symbol": "AMH"
  },
  {
    "name": "ARGENT MID CAP ETF",
    "symbol": "AMID"
  },
  {
    "name": "Autonomix Medical Inc",
    "symbol": "AMIX"
  },
  {
    "name": "Alerian MLP ETN",
    "symbol": "AMJB"
  },
  {
    "name": "AssetMark Financial Holdings, Inc.",
    "symbol": "AMK"
  },
  {
    "name": "Amkor Technology",
    "symbol": "AMKR"
  },
  {
    "name": "Alerian MLP ETF",
    "symbol": "AMLP"
  },
  {
    "name": "Amylyx Pharmaceuticals",
    "symbol": "AMLX"
  },
  {
    "name": "AMN Healthcare Services Inc",
    "symbol": "AMN"
  },
  {
    "name": "Alpha Modus Holdings, Inc.",
    "symbol": "AMOD"
  },
  {
    "name": "Alpha Modus Holdings, Inc.",
    "symbol": "AMODW"
  },
  {
    "name": "QRAFT AI-Enhanced U.S. Large Cap Momentum ETF",
    "symbol": "AMOM"
  },
  {
    "name": "Ameriprise",
    "symbol": "AMP"
  },
  {
    "name": "Amplitech Group Inc.",
    "symbol": "AMPG"
  },
  {
    "name": "AMPLITECH GROUP INC. C/WTS 26/02/2026(TO PUR COM)",
    "symbol": "AMPGW"
  },
  {
    "name": "Amphastar Pharmaceuticals",
    "symbol": "AMPH"
  },
  {
    "name": "AmplitudeE, Inc.",
    "symbol": "AMPL"
  },
  {
    "name": "Altus Power",
    "symbol": "AMPS"
  },
  {
    "name": "Amprius Technologies Operating Inc",
    "symbol": "AMPX"
  },
  {
    "name": "AMPRIUS TECHNOLOGIES INC C/WTS (TO PUR COM)",
    "symbol": "AMPX.WS"
  },
  {
    "name": "Amplify Energy Corp.",
    "symbol": "AMPY"
  },
  {
    "name": "Alpha Metallurgical Resources Inc",
    "symbol": "AMR"
  },
  {
    "name": "Ameresco",
    "symbol": "AMRC"
  },
  {
    "name": "A-Mark Precious Metals",
    "symbol": "AMRK"
  },
  {
    "name": "Amarin Corp PLC",
    "symbol": "AMRN"
  },
  {
    "name": "Amneal Pharmaceuticals, Inc.",
    "symbol": "AMRX"
  },
  {
    "name": "Amrize Ltd",
    "symbol": "AMRZ"
  },
  {
    "name": "American Shared Hospital Services",
    "symbol": "AMS"
  },
  {
    "name": "American Superconductor",
    "symbol": "AMSC"
  },
  {
    "name": "Amerisafe Inc",
    "symbol": "AMSF"
  },
  {
    "name": "Amesite Inc.",
    "symbol": "AMST"
  },
  {
    "name": "American Tower",
    "symbol": "AMT"
  },
  {
    "name": "Amerant Bancorp",
    "symbol": "AMTB"
  },
  {
    "name": "Amtd Idea",
    "symbol": "AMTD"
  },
  {
    "name": "Applied Molecular Transport Inc.",
    "symbol": "AMTI"
  },
  {
    "name": "Amentum Holdings, Inc.",
    "symbol": "AMTM"
  },
  {
    "name": "Aemetis",
    "symbol": "AMTX"
  },
  {
    "name": "ETRACS Alerian MLP Index ETN Series B",
    "symbol": "AMUB"
  },
  {
    "name": "Direxion Daily AMD Bull 2X Shares",
    "symbol": "AMUU"
  },
  {
    "name": "American Woodmark",
    "symbol": "AMWD"
  },
  {
    "name": "American Well Corp",
    "symbol": "AMWL"
  },
  {
    "name": "America Movil SAB de CV",
    "symbol": "AMX"
  },
  {
    "name": "Infracap Mlp ETF",
    "symbol": "AMZA"
  },
  {
    "name": "DIREXION DAILY AMZN BEAR 1X SHARES",
    "symbol": "AMZD"
  },
  {
    "name": "Amaze Holdings Inc.",
    "symbol": "AMZE"
  },
  {
    "name": "Amazon.com",
    "symbol": "AMZN"
  },
  {
    "name": "KURV YIELD PREMIUM STRATEGY AMAZON (AMZN) ETF",
    "symbol": "AMZP"
  },
  {
    "name": "DIREXION DAILY AMZN BULL 2X SHARES",
    "symbol": "AMZU"
  },
  {
    "name": "Roundhill AMZN WeeklyPay ETF",
    "symbol": "AMZW"
  },
  {
    "name": "YIELDMAX AMZN OPTION INCOME STRATEGY ETF",
    "symbol": "AMZY"
  },
  {
    "name": "GRANITESHARES 2X LONG AMZN DAILY ETF",
    "symbol": "AMZZ"
  },
  {
    "name": "AutoNation",
    "symbol": "AN"
  },
  {
    "name": "Anaptysbio Inc",
    "symbol": "ANAB"
  },
  {
    "name": "Andina Acquisition Corp",
    "symbol": "ANDAR"
  },
  {
    "name": "Andersons",
    "symbol": "ANDE"
  },
  {
    "name": "Anebulo Pharmaceuticals, Inc.",
    "symbol": "ANEB"
  },
  {
    "name": "Arista Networks",
    "symbol": "ANET"
  },
  {
    "name": "ProShares MSCI Transformational Changes ETF",
    "symbol": "ANEW"
  },
  {
    "name": "Abercrombie & Fitch",
    "symbol": "ANF"
  },
  {
    "name": "Anghami Inc.",
    "symbol": "ANGH"
  },
  {
    "name": "ANGHAMI INC C/WTS 03/02/2027 (TO PUR COM)",
    "symbol": "ANGHW"
  },
  {
    "name": "Angi Inc",
    "symbol": "ANGI"
  },
  {
    "name": "Angi Inc",
    "symbol": "ANGIV"
  },
  {
    "name": "VanEck Fallen Angel High Yield Bond ETF",
    "symbol": "ANGL"
  },
  {
    "name": "AngioDynamics",
    "symbol": "ANGO"
  },
  {
    "name": "Anika Therapeutics",
    "symbol": "ANIK"
  },
  {
    "name": "ANI Pharmaceuticals",
    "symbol": "ANIP"
  },
  {
    "name": "Anixa Biosciences",
    "symbol": "ANIX"
  },
  {
    "name": "Adlai Nortye Biopharma Co. Ltd.",
    "symbol": "ANL"
  },
  {
    "name": "AleAnna Inc",
    "symbol": "ANNA"
  },
  {
    "name": "Swiftmerge Acquisition Corp Warrant",
    "symbol": "ANNAW"
  },
  {
    "name": "Annexon, Inc.",
    "symbol": "ANNX"
  },
  {
    "name": "Rich Sparkle Holdings Limited",
    "symbol": "ANPA"
  },
  {
    "name": "Alto Neuroscience",
    "symbol": "ANRO"
  },
  {
    "name": "Agriculture & Natural Solutions Acquisition Corporation",
    "symbol": "ANSC"
  },
  {
    "name": "Agriculture & Natural Solutions Acquisition Corp.",
    "symbol": "ANSCU"
  },
  {
    "name": "AGRICULTURE & NAT SOLUTIONS ACQ COR C/WTS 01/10/2028 (TO PUR COM)",
    "symbol": "ANSCW"
  },
  {
    "name": "Antalpha Platform Holding Company",
    "symbol": "ANTA"
  },
  {
    "name": "AIRNET TECHNOLOGY INC SPON ADS EACH REP 400 ORD SHS",
    "symbol": "ANTE"
  },
  {
    "name": "AN2 Therapeutics, Inc.",
    "symbol": "ANTX"
  },
  {
    "name": "Annovis Bio, Inc.",
    "symbol": "ANVS"
  },
  {
    "name": "Sphere 3D",
    "symbol": "ANY"
  },
  {
    "name": "iShares Core 80/20 Aggressive Allocation ETF",
    "symbol": "AOA"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 2 Yr to October 2026",
    "symbol": "AOCT"
  },
  {
    "name": "Alpine Total Dynamic Dividend Fund",
    "symbol": "AOD"
  },
  {
    "name": "ANGEL OAK HIGH YIELD OPPORTUNITIES ETF",
    "symbol": "AOHY"
  },
  {
    "name": "iShares Core 30/70 Conservative Allocation ETF",
    "symbol": "AOK"
  },
  {
    "name": "iShares Core 40/60 Moderate Allocation ETF",
    "symbol": "AOM"
  },
  {
    "name": "Angel Oak Mortgage REIT Inc",
    "symbol": "AOMD"
  },
  {
    "name": "ANGEL OAK MORTGAGE REIT INC 9.75% NTS DUE 01/06/2030 USD25",
    "symbol": "AOMD.PR"
  },
  {
    "name": "ANGEL OAK MORTGAGE REIT INC 9.500% NTS DUE 30/07/2029",
    "symbol": "AOMN"
  },
  {
    "name": "ANGEL OAK MORTGAGE REIT INC",
    "symbol": "AOMR"
  },
  {
    "name": "Aon PLC",
    "symbol": "AON"
  },
  {
    "name": "iShares Core 60/40 Balanced Allocation ETF",
    "symbol": "AOR"
  },
  {
    "name": "Artivion",
    "symbol": "AORT"
  },
  {
    "name": "A.O. Smith",
    "symbol": "AOS"
  },
  {
    "name": "Alpha & Omega Semiconductor",
    "symbol": "AOSL"
  },
  {
    "name": "AOT Growth & Innovation ETF",
    "symbol": "AOTG"
  },
  {
    "name": "American Outdoor Brands, Inc.",
    "symbol": "AOUT"
  },
  {
    "name": "Ampco-Pittsburgh",
    "symbol": "AP"
  },
  {
    "name": "AMPCO-PITTSBURGH CORP C/WTS 01/08/2025 (TO PUR COM) SER A",
    "symbol": "AP.WS"
  },
  {
    "name": "apache",
    "symbol": "APA"
  },
  {
    "name": "Artisan Partners Asset Management",
    "symbol": "APAM"
  },
  {
    "name": "ACTIVEPASSIVE CORE BOND ETF",
    "symbol": "APCB"
  },
  {
    "name": "Air Products & Chemicals",
    "symbol": "APD"
  },
  {
    "name": "Applied DNA Sciences",
    "symbol": "APDN"
  },
  {
    "name": "STKd 100% MSTR & 100% COIN ETF",
    "symbol": "APED"
  },
  {
    "name": "American Public Education",
    "symbol": "APEI"
  },
  {
    "name": "APi Group Corp",
    "symbol": "APG"
  },
  {
    "name": "Apogee Therapeutics",
    "symbol": "APGE"
  },
  {
    "name": "Amphenol",
    "symbol": "APH"
  },
  {
    "name": "Agora, Inc.",
    "symbol": "API"
  },
  {
    "name": "ACTIVEPASSIVE INTERNATIONAL EQUITY ETF",
    "symbol": "APIE"
  },
  {
    "name": "APPLIED DIGITAL CORP",
    "symbol": "APLD"
  },
  {
    "name": "Apple Hospitality",
    "symbol": "APLE"
  },
  {
    "name": "Apollomics Inc",
    "symbol": "APLM"
  },
  {
    "name": "Apollomics",
    "symbol": "APLMW"
  },
  {
    "name": "Apellis Pharmaceuticals Inc.",
    "symbol": "APLS"
  },
  {
    "name": "Applied Therapeutics Inc.",
    "symbol": "APLT"
  },
  {
    "name": "Allspring Core Plus ETF",
    "symbol": "APLU"
  },
  {
    "name": "YieldMax AAPL Option Income Strategy ETF",
    "symbol": "APLY"
  },
  {
    "name": "Aptorum Group Ltd",
    "symbol": "APM"
  },
  {
    "name": "ACTIVEPASSIVE INTERMEDIATE MUNICIPAL BOND ETF",
    "symbol": "APMU"
  },
  {
    "name": "Apollo Global Management LLC",
    "symbol": "APO"
  },
  {
    "name": "APOLLO GLOBAL MANAGEMENT INC 6.75% CONV PFD STK SER A",
    "symbol": "APO-A"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 6 Mo Apr/Oct",
    "symbol": "APOC"
  },
  {
    "name": "Apogee Enterprises",
    "symbol": "APOG"
  },
  {
    "name": "Apollo Education",
    "symbol": "APOL"
  },
  {
    "name": "Apollo Global Management Inc",
    "symbol": "APOS"
  },
  {
    "name": "AppLovin Corporation",
    "symbol": "APP"
  },
  {
    "name": "AppFolio",
    "symbol": "APPF"
  },
  {
    "name": "Appian Corp",
    "symbol": "APPN"
  },
  {
    "name": "Digital Turbine",
    "symbol": "APPS"
  },
  {
    "name": "Tradr 2X Long APP Daily ETF",
    "symbol": "APPX"
  },
  {
    "name": "Aprea Therapeutics, Inc.",
    "symbol": "APRE"
  },
  {
    "name": "Innovator Premium Income 20 Barrier ETF - April",
    "symbol": "APRH"
  },
  {
    "name": "APRINOIA Therapeutics Inc.",
    "symbol": "APRI"
  },
  {
    "name": "Innovator Premium Income 30 Barrier ETF - April",
    "symbol": "APRJ"
  },
  {
    "name": "PGIM S&P 500 Buffer 12 ETF - April",
    "symbol": "APRP"
  },
  {
    "name": "AllianzIM U.S. Large Cap Buffer10 Apr ETF",
    "symbol": "APRT"
  },
  {
    "name": "AllianzIM U.S. Large Cap Buffer20 Apr ETF",
    "symbol": "APRW"
  },
  {
    "name": "TrueShares Structured Outcome (April) ETF",
    "symbol": "APRZ"
  },
  {
    "name": "Alpha Pro Tech",
    "symbol": "APT"
  },
  {
    "name": "Aptiv PLC",
    "symbol": "APTV"
  },
  {
    "name": "ACTIVEPASSIVE U.S. EQUITY ETF",
    "symbol": "APUE"
  },
  {
    "name": "Apimeds Pharmaceutical  U.S, Inc.",
    "symbol": "APUS"
  },
  {
    "name": "Aptevo Therapeutics",
    "symbol": "APVO"
  },
  {
    "name": "Asia Pacific Wire",
    "symbol": "APWC"
  },
  {
    "name": "APx Acquisition Corp. I",
    "symbol": "APXIU"
  },
  {
    "name": "APx Acquisition Corp. I Warrant",
    "symbol": "APXIW"
  },
  {
    "name": "FT Vest US Equity Max Buffer ETF - April",
    "symbol": "APXM"
  },
  {
    "name": "Apex Technology Acquisition Corp Unit",
    "symbol": "APXTU"
  },
  {
    "name": "Apyx Medical Inc",
    "symbol": "APYX"
  },
  {
    "name": "AquaBounty Technologies, Inc.",
    "symbol": "AQB"
  },
  {
    "name": "iShares MSCI Global Quality Factor ETF",
    "symbol": "AQLT"
  },
  {
    "name": "Aqua Metals",
    "symbol": "AQMS"
  },
  {
    "name": "Algonquin Power & Utilities Corp",
    "symbol": "AQN"
  },
  {
    "name": "ALGONQUIN POWER & UTILITIES CORP 6.875% FIX TO FLT RAT SUB NTS SER 2018 A",
    "symbol": "AQNA"
  },
  {
    "name": "Algonquin Power & Utilities Corp.",
    "symbol": "AQNB"
  },
  {
    "name": "Aquestive Therapeutics Inc.",
    "symbol": "AQST"
  },
  {
    "name": "Global X Clean Water ETF",
    "symbol": "AQWA"
  },
  {
    "name": "Antero Resources",
    "symbol": "AR"
  },
  {
    "name": "Arrive AI Inc",
    "symbol": "ARAI"
  },
  {
    "name": "Accuray",
    "symbol": "ARAY"
  },
  {
    "name": "AltShares Merger Arbitrage ETF",
    "symbol": "ARB"
  },
  {
    "name": "ARB IOT Group Ltd",
    "symbol": "ARBB"
  },
  {
    "name": "Arbe Robotics Ltd.",
    "symbol": "ARBE"
  },
  {
    "name": "Arbe Robotics Ltd. WTS 2026/10/07 11.5C",
    "symbol": "ARBEW"
  },
  {
    "name": "Argo Blockchain Plc",
    "symbol": "ARBK"
  },
  {
    "name": "Argo Blockchain PLC",
    "symbol": "ARBKL"
  },
  {
    "name": "ARC Document Solutions",
    "symbol": "ARC"
  },
  {
    "name": "ArcBest",
    "symbol": "ARCB"
  },
  {
    "name": "Ares Capital",
    "symbol": "ARCC"
  },
  {
    "name": "Arch Resources Inc.",
    "symbol": "ARCH"
  },
  {
    "name": "Arrow Reserve Capital Management ETF",
    "symbol": "ARCM"
  },
  {
    "name": "Arcos Dorados",
    "symbol": "ARCO"
  },
  {
    "name": "Arcturus Therapeutics Ltd.",
    "symbol": "ARCT"
  },
  {
    "name": "Tradr 2X Long ACHR Daily ETF",
    "symbol": "ARCX"
  },
  {
    "name": "Ares Dynamic Credit Allocation Fund, Inc.",
    "symbol": "ARDC"
  },
  {
    "name": "Ardent Health Partners (2024 New Filing)",
    "symbol": "ARDT"
  },
  {
    "name": "Ardelyx",
    "symbol": "ARDX"
  },
  {
    "name": "Alexandria Real Estate Equities",
    "symbol": "ARE"
  },
  {
    "name": "Harbor AlphaEdge Next Generation REITs ETF",
    "symbol": "AREA"
  },
  {
    "name": "American Rebel Holdings, Inc.",
    "symbol": "AREB"
  },
  {
    "name": "American Rebel Holdings Equity Warrants Exp 21st Jan 2027 Warrant",
    "symbol": "AREBW"
  },
  {
    "name": "American Resources Corporation",
    "symbol": "AREC"
  },
  {
    "name": "The Arena Group (aka theMaven, Inc.)",
    "symbol": "AREN"
  },
  {
    "name": "Ares Management LP",
    "symbol": "ARES"
  },
  {
    "name": "Argo Group US Inc",
    "symbol": "ARGD"
  },
  {
    "name": "Argo",
    "symbol": "ARGO"
  },
  {
    "name": "Global X MSCI Argentina ETF",
    "symbol": "ARGT"
  },
  {
    "name": "Argenx SE",
    "symbol": "ARGX"
  },
  {
    "name": "Arhaus, Inc.",
    "symbol": "ARHS"
  },
  {
    "name": "Apollo Commercial Real Estate Finance",
    "symbol": "ARI"
  },
  {
    "name": "Aris Water Solutions, Inc.",
    "symbol": "ARIS"
  },
  {
    "name": "ARK 21SHARES ACTIVE BITCOIN FUTURES STRATEGY ETF",
    "symbol": "ARKA"
  },
  {
    "name": "ARK 21Shares Bitcoin ETF",
    "symbol": "ARKB"
  },
  {
    "name": "ARK 21SHARES ACTIVE ON-CHAIN BITCOIN STRATEGY ETF",
    "symbol": "ARKC"
  },
  {
    "name": "ARK 21SHARES BLOCKCHAIN AND DIGITAL ECONOMY INNOVATION ETF",
    "symbol": "ARKD"
  },
  {
    "name": "ARK Fintech Innovation ETF",
    "symbol": "ARKF"
  },
  {
    "name": "ARK Genomic Revolution ETF",
    "symbol": "ARKG"
  },
  {
    "name": "ARK Innovation ETF",
    "symbol": "ARKK"
  },
  {
    "name": "ARKO Corp",
    "symbol": "ARKO"
  },
  {
    "name": "ARKO Corp Warrant",
    "symbol": "ARKOW"
  },
  {
    "name": "ARK Autonomous Technology & Robotics ETF",
    "symbol": "ARKQ"
  },
  {
    "name": "Ark Restaurants",
    "symbol": "ARKR"
  },
  {
    "name": "ARK Next Generation Internet ETF",
    "symbol": "ARKW"
  },
  {
    "name": "ARK Space Exploration & Innovation ETF",
    "symbol": "ARKX"
  },
  {
    "name": "ARK 21SHARES ACTIVE BITCOIN ETHEREUM STRATEGY ETF",
    "symbol": "ARKY"
  },
  {
    "name": "ARK 21SHARES ACTIVE ETHEREUM FUTURES STRATEGY ETF",
    "symbol": "ARKZ"
  },
  {
    "name": "American Realty Investors",
    "symbol": "ARL"
  },
  {
    "name": "Arlo Technologies Inc.",
    "symbol": "ARLO"
  },
  {
    "name": "Alliance Resource Partners LP",
    "symbol": "ARLP"
  },
  {
    "name": "AllianzIM U.S. Equity Buffer15 Uncapped Apr ETF",
    "symbol": "ARLU"
  },
  {
    "name": "ARM Holdings",
    "symbol": "ARM"
  },
  {
    "name": "Leverage Shares 2X Long ARM Daily ETF",
    "symbol": "ARMG"
  },
  {
    "name": "Arm Holdings PLC ADRhedged",
    "symbol": "ARMH"
  },
  {
    "name": "Aramark",
    "symbol": "ARMK"
  },
  {
    "name": "Aris Mining",
    "symbol": "ARMN"
  },
  {
    "name": "Armata Pharmaceuticals, Inc.",
    "symbol": "ARMP"
  },
  {
    "name": "T-Rex 2X Long ARM Daily Target ETF",
    "symbol": "ARMU"
  },
  {
    "name": "Arconic Corporation",
    "symbol": "ARNC"
  },
  {
    "name": "Archrock",
    "symbol": "AROC"
  },
  {
    "name": "Arrow",
    "symbol": "AROW"
  },
  {
    "name": "PMV ADAPTIVE RISK PARITY ETF",
    "symbol": "ARP"
  },
  {
    "name": "Arq Inc.",
    "symbol": "ARQ"
  },
  {
    "name": "Arqit Quantum Inc.",
    "symbol": "ARQQ"
  },
  {
    "name": "Arqit Quantum Inc. Warrant",
    "symbol": "ARQQW"
  },
  {
    "name": "Arcutis Biotherapeutics Inc.",
    "symbol": "ARQT"
  },
  {
    "name": "ARMOUR Residential REIT Inc",
    "symbol": "ARR"
  },
  {
    "name": "Arrowroot Acquisition Corp.",
    "symbol": "ARRWU"
  },
  {
    "name": "Array Technologies Inc.",
    "symbol": "ARRY"
  },
  {
    "name": "Artelo Biosciences, Inc.",
    "symbol": "ARTL"
  },
  {
    "name": "Artelo Biosciences Equity Warrant Exp 20 June 2024",
    "symbol": "ARTLW"
  },
  {
    "name": "Artesian Resources",
    "symbol": "ARTNA"
  },
  {
    "name": "Artiva Biotherapeutics, Inc.",
    "symbol": "ARTV"
  },
  {
    "name": "Art's-Way Manufacturing",
    "symbol": "ARTW"
  },
  {
    "name": "ISHARES FUTURE AI & TECH ETF",
    "symbol": "ARTY"
  },
  {
    "name": "Arvinas Holding Company LLC",
    "symbol": "ARVN"
  },
  {
    "name": "First Trust Indxx Metaverse ETF",
    "symbol": "ARVR"
  },
  {
    "name": "Arrow Electronics",
    "symbol": "ARW"
  },
  {
    "name": "Arowana",
    "symbol": "ARWA"
  },
  {
    "name": "Arrowhead Pharmaceuticals",
    "symbol": "ARWR"
  },
  {
    "name": "Accelerant Holdings",
    "symbol": "ARX"
  },
  {
    "name": "ARYA Sciences Acquisition Corp II Unit",
    "symbol": "ARYBU"
  },
  {
    "name": "Amer Sports, Inc.",
    "symbol": "AS"
  },
  {
    "name": "ASA Gold and Precious Metals Limited",
    "symbol": "ASA"
  },
  {
    "name": "Asana, Inc.",
    "symbol": "ASAN"
  },
  {
    "name": "Associated Banc-Corp",
    "symbol": "ASB"
  },
  {
    "name": "ASBA ASSOCIATED BANC-CORP 6.625% FIXED RT RESET SUB NOTES 2033",
    "symbol": "ASBA"
  },
  {
    "name": "Aspire Biopharma Holdings Inc.",
    "symbol": "ASBP"
  },
  {
    "name": "ASPIRE BIOPHARMA HOLDINGS INC C/WTS 18/02/2030 (TO PUR COM)",
    "symbol": "ASBPW"
  },
  {
    "name": "Ardmore Shipping",
    "symbol": "ASC"
  },
  {
    "name": "A SPAC I Acquisition Corp. Warrant",
    "symbol": "ASCAR"
  },
  {
    "name": "A SPAC I Acquisition Corp. Warrant",
    "symbol": "ASCAW"
  },
  {
    "name": "A SPAC II Acquisition Equity Warrant Exp 15th Oct 2026 Warrant",
    "symbol": "ASCBW"
  },
  {
    "name": "Allspring SMID Core ETF",
    "symbol": "ASCE"
  },
  {
    "name": "Global X FTSE Southeast Asia ETF",
    "symbol": "ASEA"
  },
  {
    "name": "FlexShares Real Assets Allocation Index Fund",
    "symbol": "ASET"
  },
  {
    "name": "Liberty All-Star Growth",
    "symbol": "ASG"
  },
  {
    "name": "ABRDN GLOBAL INFRASTRUCTURE INCM FD",
    "symbol": "ASGI"
  },
  {
    "name": "ASGN Inc",
    "symbol": "ASGN"
  },
  {
    "name": "Ashland",
    "symbol": "ASH"
  },
  {
    "name": "Xtrackers Harvest CSI 300 China A-Shares ETF",
    "symbol": "ASHR"
  },
  {
    "name": "Xtrackers Harvest CSI 500 China A-Shares Small Cap ETF",
    "symbol": "ASHS"
  },
  {
    "name": "Matthews Pacific Tiger Active ETF",
    "symbol": "ASIA"
  },
  {
    "name": "Ategrity Specialty Holdings",
    "symbol": "ASIC"
  },
  {
    "name": "AdvanSix Inc.",
    "symbol": "ASIX"
  },
  {
    "name": "AerSale Corporation",
    "symbol": "ASLE"
  },
  {
    "name": "ASLAN PHARMACEUTICALS LIMITED SPON ADS EACH REP 25 ORD SHS (P/S)",
    "symbol": "ASLN"
  },
  {
    "name": "ALLSPRING SPECIAL LARGE VALUE ETF",
    "symbol": "ASLV"
  },
  {
    "name": "Avino Silver & Gold Mines",
    "symbol": "ASM"
  },
  {
    "name": "Assembly Biosciences",
    "symbol": "ASMB"
  },
  {
    "name": "Virtus Alpha Simplex Managed Futures ETF",
    "symbol": "ASMF"
  },
  {
    "name": "Leverage Shares 2X Long ASML Daily ETF",
    "symbol": "ASMG"
  },
  {
    "name": "ASML Holding NV ADRhedged TM",
    "symbol": "ASMH"
  },
  {
    "name": "ASML Holding NV",
    "symbol": "ASML"
  },
  {
    "name": "Ascendis Pharma A/S",
    "symbol": "ASND"
  },
  {
    "name": "Actelis Networks",
    "symbol": "ASNS"
  },
  {
    "name": "Academy Sports & Outdoors, Inc.",
    "symbol": "ASO"
  },
  {
    "name": "A SPAC III Acquisition Corp",
    "symbol": "ASPC"
  },
  {
    "name": "A SPAC III Acquisition Corp",
    "symbol": "ASPCR"
  },
  {
    "name": "A SPAC III Acquisition Corp",
    "symbol": "ASPCU"
  },
  {
    "name": "Aspire Global Inc.",
    "symbol": "ASPG"
  },
  {
    "name": "ASP Isotopes Inc.",
    "symbol": "ASPI"
  },
  {
    "name": "Aspen Aerogels",
    "symbol": "ASPN"
  },
  {
    "name": "Abri SPAC 2, Inc.",
    "symbol": "ASPPU"
  },
  {
    "name": "Altisource Portfolio Solutions SA",
    "symbol": "ASPS"
  },
  {
    "name": "ALTISOURCE PORTFOLIO SOLUTIONS S A C/WTS 30/04/2032 (TO PUR COM)",
    "symbol": "ASPSW"
  },
  {
    "name": "ALTISOURCE PORTFOLIO SOLUTIONS S A C/WTS 02/04/2029(TO PUR COM)",
    "symbol": "ASPSZ"
  },
  {
    "name": "Grupo Aeroportuario del Sureste SAB de CV",
    "symbol": "ASR"
  },
  {
    "name": "Assertio Holdings, Inc.",
    "symbol": "ASRT"
  },
  {
    "name": "AmeriServ",
    "symbol": "ASRV"
  },
  {
    "name": "Asset Entities Inc.",
    "symbol": "ASST"
  },
  {
    "name": "Astrotech",
    "symbol": "ASTC"
  },
  {
    "name": "Astec",
    "symbol": "ASTE"
  },
  {
    "name": "Astrana Health",
    "symbol": "ASTH"
  },
  {
    "name": "Ascent Solar Technologies, Inc.",
    "symbol": "ASTI"
  },
  {
    "name": "Algoma Steel Inc.",
    "symbol": "ASTL"
  },
  {
    "name": "Algoma Steel Inc. WTS",
    "symbol": "ASTLW"
  },
  {
    "name": "AST SpaceMobile, Inc.",
    "symbol": "ASTS"
  },
  {
    "name": "Tradr 2X Long ASTS Daily ETF",
    "symbol": "ASTX"
  },
  {
    "name": "Asure",
    "symbol": "ASUR"
  },
  {
    "name": "ASE Technology",
    "symbol": "ASX"
  },
  {
    "name": "Asensus Surgical, Inc.",
    "symbol": "ASXC"
  },
  {
    "name": "Amtech",
    "symbol": "ASYS"
  },
  {
    "name": "ATAI Life Sciences B.V.*",
    "symbol": "ATAI"
  },
  {
    "name": "Aurora Technology Acquistion Corp. Warrant",
    "symbol": "ATAKR"
  },
  {
    "name": "Aurora Technology Acquistion Corp.",
    "symbol": "ATAKU"
  },
  {
    "name": "Atour Lifestyle Holdings Limited",
    "symbol": "ATAT"
  },
  {
    "name": "AtlasClear",
    "symbol": "ATCH"
  },
  {
    "name": "Atlas Corp.",
    "symbol": "ATCO"
  },
  {
    "name": "Atlas Corp.",
    "symbol": "ATCOL"
  },
  {
    "name": "Alphatec",
    "symbol": "ATEC"
  },
  {
    "name": "Athena Technology Acquisition Corp. II Warrant",
    "symbol": "ATEK.WS"
  },
  {
    "name": "A10 Networks",
    "symbol": "ATEN"
  },
  {
    "name": "Aterian Inc.",
    "symbol": "ATER"
  },
  {
    "name": "Anterix",
    "symbol": "ATEX"
  },
  {
    "name": "Alger 35 ETF",
    "symbol": "ATFV"
  },
  {
    "name": "DeVry Education",
    "symbol": "ATGE"
  },
  {
    "name": "Alpha Technology Group Limited",
    "symbol": "ATGL"
  },
  {
    "name": "Athira Pharma, Inc.",
    "symbol": "ATHA"
  },
  {
    "name": "Alterity Therapeutics Limited",
    "symbol": "ATHE"
  },
  {
    "name": "Autohome",
    "symbol": "ATHM"
  },
  {
    "name": "Aether Holding, Inc.",
    "symbol": "ATHR"
  },
  {
    "name": "ATHENE HOLDING LTD 7.250% FXD RATE RST JR SUB DEB DUE 2064",
    "symbol": "ATHS"
  },
  {
    "name": "ATI Inc",
    "symbol": "ATI"
  },
  {
    "name": "Archimedes Tech SPAC Partners II Co",
    "symbol": "ATII"
  },
  {
    "name": "Archimedes Tech SPAC Partners II Co.",
    "symbol": "ATIIU"
  },
  {
    "name": "ARCHIMEDES TECH SPAC PARTNERS II CO C/WTS 02/05/2030 (TO PUR COM)",
    "symbol": "ATIIW"
  },
  {
    "name": "Atkore Inc.",
    "symbol": "ATKR"
  },
  {
    "name": "Atlanticus",
    "symbol": "ATLC"
  },
  {
    "name": "Atlanticus Holdings Corporation",
    "symbol": "ATLCL"
  },
  {
    "name": "Atlanticus Holdings Corp",
    "symbol": "ATLCP"
  },
  {
    "name": "ATLANTICUS HLDGS CORP 9.25% BDS 31/01/29 USD25",
    "symbol": "ATLCZ"
  },
  {
    "name": "Atlantic International Corp.",
    "symbol": "ATLN"
  },
  {
    "name": "Ames National",
    "symbol": "ATLO"
  },
  {
    "name": "Atlas Lithium Corporation",
    "symbol": "ATLX"
  },
  {
    "name": "ALPHATIME ACQUISITION CORP",
    "symbol": "ATMC"
  },
  {
    "name": "Alphatime Acquisition Corp",
    "symbol": "ATMCR"
  },
  {
    "name": "ALPHATIME ACQUISITION CORP UNIT 1 O UNIT 1 ORD SHS 1 RED WT EXP & 1 RT",
    "symbol": "ATMCU"
  },
  {
    "name": "ALPHATIME ACQUISITION CORP C/WTS 01/03/2028 (TO PUR ORD)",
    "symbol": "ATMCW"
  },
  {
    "name": "iPath Select MLP ETN",
    "symbol": "ATMP"
  },
  {
    "name": "Atmus Filtration Technologies Inc.",
    "symbol": "ATMU"
  },
  {
    "name": "ATMUS FILTRATION TECHNOLOGIES INC",
    "symbol": "ATMU.WI"
  },
  {
    "name": "ALPHAVEST ACQUISITION CORP",
    "symbol": "ATMV"
  },
  {
    "name": "ALPHAVEST ACQUISITION CORP ORD USD0.0001(S/RIGHTS 06/19/2024)",
    "symbol": "ATMVR"
  },
  {
    "name": "ALPHAVEST ACQUISITION CORP UNITS 1 ORD SHS & 1 RT 1/10 SHS",
    "symbol": "ATMVU"
  },
  {
    "name": "180 Life Sciences Corp",
    "symbol": "ATNF"
  },
  {
    "name": "180 Life Sciences Corp Warrant",
    "symbol": "ATNFW"
  },
  {
    "name": "ATN International Inc",
    "symbol": "ATNI"
  },
  {
    "name": "Actinium Pharmaceuticals",
    "symbol": "ATNM"
  },
  {
    "name": "Atmos",
    "symbol": "ATO"
  },
  {
    "name": "Atomera Inc",
    "symbol": "ATOM"
  },
  {
    "name": "Atossa Genetics",
    "symbol": "ATOS"
  },
  {
    "name": "Agape ATP Corp.",
    "symbol": "ATPC"
  },
  {
    "name": "AptarGroup",
    "symbol": "ATR"
  },
  {
    "name": "Atara Biotherapeutics",
    "symbol": "ATRA"
  },
  {
    "name": "AtriCure",
    "symbol": "ATRC"
  },
  {
    "name": "Astronics",
    "symbol": "ATRO"
  },
  {
    "name": "ATS Corp.",
    "symbol": "ATS"
  },
  {
    "name": "Altice USA Inc.",
    "symbol": "ATUS"
  },
  {
    "name": "Acorn",
    "symbol": "ATV"
  },
  {
    "name": "Addentax Group Corp",
    "symbol": "ATXG"
  },
  {
    "name": "Astria Therapeutics Inc",
    "symbol": "ATXS"
  },
  {
    "name": "ATYR PHARMA INC",
    "symbol": "ATYR"
  },
  {
    "name": "Anglogold Ashanti",
    "symbol": "AU"
  },
  {
    "name": "Union Bankshares",
    "symbol": "AUB"
  },
  {
    "name": "ATLANTIC UNION BANKSHARES CORP 6.875% DEP SH RP 1/400 NON CU PR PF SR A",
    "symbol": "AUB-A"
  },
  {
    "name": "Auburn National",
    "symbol": "AUBN"
  },
  {
    "name": "AudioCodes",
    "symbol": "AUDC"
  },
  {
    "name": "FT Vest U.S. Equity Max Buffer ETF - August",
    "symbol": "AUGM"
  },
  {
    "name": "Aura Minerals Inc.",
    "symbol": "AUGO"
  },
  {
    "name": "PGIM S&P 500 Buffer 12 ETF - August",
    "symbol": "AUGP"
  },
  {
    "name": "ALLIANZIM U.S. LARGE CAP BUFFER10 AUG ETF",
    "symbol": "AUGT"
  },
  {
    "name": "AllianzIM U.S. Equity Buffer15 Uncapped Aug ETF",
    "symbol": "AUGU"
  },
  {
    "name": "AllianzIM U.S. Large Cap Buffer20 Aug ETF",
    "symbol": "AUGW"
  },
  {
    "name": "TrueShares Structured Outcome (August) ETF",
    "symbol": "AUGZ"
  },
  {
    "name": "authID",
    "symbol": "AUID"
  },
  {
    "name": "THEMES GOLD MINERS ETF",
    "symbol": "AUMI"
  },
  {
    "name": "Auna S.A.",
    "symbol": "AUNA"
  },
  {
    "name": "Aurinia Pharmaceuticals",
    "symbol": "AUPH"
  },
  {
    "name": "Aurora Innovation",
    "symbol": "AUR"
  },
  {
    "name": "Aura Biosciences, Inc.",
    "symbol": "AURA"
  },
  {
    "name": "Aurora Innovation WTS 2026/11/03 11.5C",
    "symbol": "AUROW"
  },
  {
    "name": "Global X Adaptive U.S. Factor ETF",
    "symbol": "AUSF"
  },
  {
    "name": "Allspring Ultra Short Municipal ETF",
    "symbol": "AUSM"
  },
  {
    "name": "Austin Gold Corp.",
    "symbol": "AUST"
  },
  {
    "name": "Autolus Therapeutics PLC",
    "symbol": "AUTL"
  },
  {
    "name": "Auddia Inc.",
    "symbol": "AUUD"
  },
  {
    "name": "AUDDIA INC C/WTS 19/02/2025(TO PUR COM)",
    "symbol": "AUUDW"
  },
  {
    "name": "Avista",
    "symbol": "AVA"
  },
  {
    "name": "Aveanna Healthcare Holdings Inc.",
    "symbol": "AVAH"
  },
  {
    "name": "Grupo Aval Acciones y Valores SA",
    "symbol": "AVAL"
  },
  {
    "name": "Avanti Acquisition Corp",
    "symbol": "AVAN"
  },
  {
    "name": "Avanti Acquisition Corp.",
    "symbol": "AVAN.U"
  },
  {
    "name": "AeroVironment",
    "symbol": "AVAV"
  },
  {
    "name": "AvalonBay Communities",
    "symbol": "AVB"
  },
  {
    "name": "ArriVent BioPharma",
    "symbol": "AVBP"
  },
  {
    "name": "American Vanguard",
    "symbol": "AVD"
  },
  {
    "name": "Avantis International Equity ETF",
    "symbol": "AVDE"
  },
  {
    "name": "Avadel Pharmaceuticals plc",
    "symbol": "AVDL"
  },
  {
    "name": "Avantis International Small Cap Equity ETF",
    "symbol": "AVDS"
  },
  {
    "name": "Avantis International Small Cap Value ETF",
    "symbol": "AVDV"
  },
  {
    "name": "AvidXchange Holdings, Inc",
    "symbol": "AVDX"
  },
  {
    "name": "AVANTIS EMERGING MARKETS SMALL CAP EQUITY ETF",
    "symbol": "AVEE"
  },
  {
    "name": "Avantis Emerging Markets Equity ETF",
    "symbol": "AVEM"
  },
  {
    "name": "Avantis Emerging Markets Value ETF",
    "symbol": "AVES"
  },
  {
    "name": "Avantis Credit ETF",
    "symbol": "AVGB"
  },
  {
    "name": "Avantis All Equity Markets ETF",
    "symbol": "AVGE"
  },
  {
    "name": "Leverage Shares 2X Long AVGO Daily ETF",
    "symbol": "AVGG"
  },
  {
    "name": "Broadcom",
    "symbol": "AVGO"
  },
  {
    "name": "BROADCOM INC PFD SER A 22",
    "symbol": "AVGOP"
  },
  {
    "name": "Avinger",
    "symbol": "AVGR"
  },
  {
    "name": "GraniteShares 2x Long AVGO Daily ETF",
    "symbol": "AVGU"
  },
  {
    "name": "Avantis All Equity Markets Value ETF",
    "symbol": "AVGV"
  },
  {
    "name": "Roundhill AVGO WeeklyPay ETF",
    "symbol": "AVGW"
  },
  {
    "name": "DEFIANCE DAILY TARGET 2X LONG AVGO ETF",
    "symbol": "AVGX"
  },
  {
    "name": "Avantis Inflation Focused Equity ETF",
    "symbol": "AVIE"
  },
  {
    "name": "Avantis Core Fixed Income ETF",
    "symbol": "AVIG"
  },
  {
    "name": "Atea Pharmaceuticals, Inc.",
    "symbol": "AVIR"
  },
  {
    "name": "AVANTIS INTERNATIONAL LARGE CAP VALUE ETF",
    "symbol": "AVIV"
  },
  {
    "name": "Advent Claymore Convertible Securities & Income Fund",
    "symbol": "AVK"
  },
  {
    "name": "Direxion Daily AVGO Bull 2X Shares",
    "symbol": "AVL"
  },
  {
    "name": "Avantis U.S. Large Cap Equity ETF",
    "symbol": "AVLC"
  },
  {
    "name": "Avantis U.S. Large Cap Value ETF",
    "symbol": "AVLV"
  },
  {
    "name": "Avantis Moderate Allocation ETF",
    "symbol": "AVMA"
  },
  {
    "name": "AVANTIS U.S. MID CAP EQUITY ETF",
    "symbol": "AVMC"
  },
  {
    "name": "Avantis Core Municipal Fixed Income ETF",
    "symbol": "AVMU"
  },
  {
    "name": "AVANTIS U.S. MID CAP VALUE ETF",
    "symbol": "AVMV"
  },
  {
    "name": "Avantis All International Markets Equity ETF",
    "symbol": "AVNM"
  },
  {
    "name": "AVANOS MEDICAL",
    "symbol": "AVNS"
  },
  {
    "name": "Avient Corp",
    "symbol": "AVNT"
  },
  {
    "name": "Avantis All International Markets Value ETF",
    "symbol": "AVNV"
  },
  {
    "name": "Aviat Networks",
    "symbol": "AVNW"
  },
  {
    "name": "Mission Produce, Inc.",
    "symbol": "AVO"
  },
  {
    "name": "AvePoint Inc.",
    "symbol": "AVPT"
  },
  {
    "name": "Anteris Technologies Global (NASDAQ Uplisting/Dual Listing)",
    "symbol": "AVR"
  },
  {
    "name": "Avantis Real Estate ETF",
    "symbol": "AVRE"
  },
  {
    "name": "Direxion Daily AVGO Bear 1X Shares",
    "symbol": "AVS"
  },
  {
    "name": "AVANTIS U.S. SMALL CAP EQUITY ETF",
    "symbol": "AVSC"
  },
  {
    "name": "AVANTIS RESPONSIBLE INTERNATIONAL EQUITY ETF",
    "symbol": "AVSD"
  },
  {
    "name": "AVANTIS RESPONSIBLE EMERGING MARKETS EQUITY ETF",
    "symbol": "AVSE"
  },
  {
    "name": "Avantis Short-Term Fixed Income ETF",
    "symbol": "AVSF"
  },
  {
    "name": "AVANTIS RESPONSIBLE U.S. EQUITY ETF",
    "symbol": "AVSU"
  },
  {
    "name": "Avnet",
    "symbol": "AVT"
  },
  {
    "name": "Avantax",
    "symbol": "AVTA"
  },
  {
    "name": "Avantor, Inc.",
    "symbol": "AVTR"
  },
  {
    "name": "Avalo Therapeutics Inc",
    "symbol": "AVTX"
  },
  {
    "name": "AVANTIS U.S. QUALITY ETF",
    "symbol": "AVUQ"
  },
  {
    "name": "Avantis U.S. Equity ETF",
    "symbol": "AVUS"
  },
  {
    "name": "Avantis U.S. Small Cap Value ETF",
    "symbol": "AVUV"
  },
  {
    "name": "Avantis Emerging Markets ex-China Equity ETF",
    "symbol": "AVXC"
  },
  {
    "name": "Anavex Life Sciences",
    "symbol": "AVXL"
  },
  {
    "name": "Avery Dennison",
    "symbol": "AVY"
  },
  {
    "name": "Amplify Travel Tech ETF",
    "symbol": "AWAY"
  },
  {
    "name": "ALGER WEATHERBIE ENDURING GROWTH ETF",
    "symbol": "AWEG"
  },
  {
    "name": "AllianceBernstein Global High Income Fund Inc.",
    "symbol": "AWF"
  },
  {
    "name": "Armstrong World",
    "symbol": "AWI"
  },
  {
    "name": "American Water",
    "symbol": "AWK"
  },
  {
    "name": "Alpine Global Premier Property",
    "symbol": "AWP"
  },
  {
    "name": "American States Water",
    "symbol": "AWR"
  },
  {
    "name": "Aware",
    "symbol": "AWRE"
  },
  {
    "name": "Avalon",
    "symbol": "AWX"
  },
  {
    "name": "Axos Financial Inc",
    "symbol": "AX"
  },
  {
    "name": "AxoGen",
    "symbol": "AXGN"
  },
  {
    "name": "Axiom Intelligence Acquisition Corp. I",
    "symbol": "AXIAU"
  },
  {
    "name": "AXIL Brands",
    "symbol": "AXIL"
  },
  {
    "name": "Axiom Intelligence Acquisition Corp. I",
    "symbol": "AXINU"
  },
  {
    "name": "American Axle & Mfg",
    "symbol": "AXL"
  },
  {
    "name": "Axon Enterprise, Inc.",
    "symbol": "AXON"
  },
  {
    "name": "American Express",
    "symbol": "AXP"
  },
  {
    "name": "Amrep",
    "symbol": "AXR"
  },
  {
    "name": "Axis Capital",
    "symbol": "AXS"
  },
  {
    "name": "Axsome Therapeutics",
    "symbol": "AXSM"
  },
  {
    "name": "Axalta Coating",
    "symbol": "AXTA"
  },
  {
    "name": "AXT Inc",
    "symbol": "AXTI"
  },
  {
    "name": "Acuity",
    "symbol": "AYI"
  },
  {
    "name": "AYRO, Inc.",
    "symbol": "AYRO"
  },
  {
    "name": "Aytu BioScience, Inc.",
    "symbol": "AYTU"
  },
  {
    "name": "Alteryx Inc.",
    "symbol": "AYX"
  },
  {
    "name": "A2Z Cust2Mate Solutions Corp",
    "symbol": "AZ"
  },
  {
    "name": "Autozi Internet Technology (Global) Ltd.",
    "symbol": "AZI"
  },
  {
    "name": "AstraZeneca PLC",
    "symbol": "AZN"
  },
  {
    "name": "ASTRAZENECA PLC ADRhedged",
    "symbol": "AZNH"
  },
  {
    "name": "AutoZone",
    "symbol": "AZO"
  },
  {
    "name": "Azenta",
    "symbol": "AZTA"
  },
  {
    "name": "Aztlan Global Stock Selection Dm SMID ETF",
    "symbol": "AZTD"
  },
  {
    "name": "Azitra Inc",
    "symbol": "AZTR"
  },
  {
    "name": "AZZ Inc",
    "symbol": "AZZ"
  },
  {
    "name": "Barrick Mining Corporation",
    "symbol": "B"
  },
  {
    "name": "Boeing",
    "symbol": "BA"
  },
  {
    "name": "Invesco Taxable Municipal Bond ETF",
    "symbol": "BAB"
  },
  {
    "name": "Alibaba",
    "symbol": "BABA"
  },
  {
    "name": "YIELDMAX BABA OPTION INCOME STRATEGY ETF",
    "symbol": "BABO"
  },
  {
    "name": "GRANITESHARES 2X LONG BABA DAILY ETF",
    "symbol": "BABX"
  },
  {
    "name": "Bank of America",
    "symbol": "BAC"
  },
  {
    "name": "Bank of America Corp",
    "symbol": "BAC-N"
  },
  {
    "name": "BANK OF AMERICA CORPORATION DEP SHS REP 1/1000TH NON CUM PFD SER SS",
    "symbol": "BAC-S"
  },
  {
    "name": "Blue Acquisition Corp",
    "symbol": "BACCU"
  },
  {
    "name": "Bleichroeder Acquisition Corp I",
    "symbol": "BACQ"
  },
  {
    "name": "Bleichroeder Acquisition Corp I",
    "symbol": "BACQR"
  },
  {
    "name": "Bleichroeder Acquisition Corp. I",
    "symbol": "BACQU"
  },
  {
    "name": "Bridger Aerospace",
    "symbol": "BAER"
  },
  {
    "name": "BRIDGER AEROSPACE GROUP HOLDIGS INC C/WTS 10/01/2025 (TO PUR COM)",
    "symbol": "BAERW"
  },
  {
    "name": "Brown Advisory Flexible Equity ETF",
    "symbol": "BAFE"
  },
  {
    "name": "Bayfirst Financial Corp",
    "symbol": "BAFN"
  },
  {
    "name": "Amplify Bitcoin Max Income Covered Call ETF",
    "symbol": "BAGY"
  },
  {
    "name": "Booz Allen Hamilton",
    "symbol": "BAH"
  },
  {
    "name": "iShares A.I. Innovation and Tech Active ETF",
    "symbol": "BAI"
  },
  {
    "name": "Braskem SA",
    "symbol": "BAK"
  },
  {
    "name": "iShares Advantage Large Cap Income ETF",
    "symbol": "BALI"
  },
  {
    "name": "Ball Corp.",
    "symbol": "BALL"
  },
  {
    "name": "Innovator Defined Wealth Shield ETF",
    "symbol": "BALT"
  },
  {
    "name": "BALLYS CORPORATION",
    "symbol": "BALY"
  },
  {
    "name": "BROOKFIELD ASSET MANAGEMENT LTD",
    "symbol": "BAM"
  },
  {
    "name": "Brookstone Active ETF",
    "symbol": "BAMA"
  },
  {
    "name": "Brookstone Intermediate Bond ETF",
    "symbol": "BAMB"
  },
  {
    "name": "Brookstone Dividend Stock ETF",
    "symbol": "BAMD"
  },
  {
    "name": "Brookstone Growth Stock ETF",
    "symbol": "BAMG"
  },
  {
    "name": "Brookstone Opportunities ETF",
    "symbol": "BAMO"
  },
  {
    "name": "Brookstone Ultra-Short Bond ETF",
    "symbol": "BAMU"
  },
  {
    "name": "Brookstone Value Stock ETF",
    "symbol": "BAMV"
  },
  {
    "name": "Brookstone Yield ETF",
    "symbol": "BAMY"
  },
  {
    "name": "Banc of California",
    "symbol": "BANC"
  },
  {
    "name": "BANC OF CALIFORNIA INC 7.75% DEP SHS EACH REP 1/40TH INT IN 1 S",
    "symbol": "BANC-F"
  },
  {
    "name": "Bandwidth Inc.",
    "symbol": "BAND"
  },
  {
    "name": "BancFirst",
    "symbol": "BANF"
  },
  {
    "name": "BFC Capital Trust II PFD TR 7.20%",
    "symbol": "BANFP"
  },
  {
    "name": "CBL International Limited",
    "symbol": "BANL"
  },
  {
    "name": "Banner",
    "symbol": "BANR"
  },
  {
    "name": "StoneCastle",
    "symbol": "BANX"
  },
  {
    "name": "Baosheng Media Group Holdings",
    "symbol": "BAOS"
  },
  {
    "name": "Credicorp",
    "symbol": "BAP"
  },
  {
    "name": "Innovator U.S. Equity Buffer ETF - April",
    "symbol": "BAPR"
  },
  {
    "name": "GraniteShares Gold Trust",
    "symbol": "BAR"
  },
  {
    "name": "The Original Bark Corp.",
    "symbol": "BARK"
  },
  {
    "name": "The Original Bark Corp. Warrant",
    "symbol": "BARK.WS"
  },
  {
    "name": "Couchbase, Inc.",
    "symbol": "BASE"
  },
  {
    "name": "BROWN ADVISORY SUSTAINABLE GROWTH ETF",
    "symbol": "BASG"
  },
  {
    "name": "BROWN ADVISORY SUSTAINABLE VALUE ETF",
    "symbol": "BASV"
  },
  {
    "name": "Battalion Oil Corp",
    "symbol": "BATL"
  },
  {
    "name": "Atlanta Braves-A",
    "symbol": "BATRA"
  },
  {
    "name": "Atlanta Braves-C",
    "symbol": "BATRK"
  },
  {
    "name": "Amplify Lithium & Battery Technology ETF",
    "symbol": "BATT"
  },
  {
    "name": "Innovator U.S. Equity Buffer ETF - August",
    "symbol": "BAUG"
  },
  {
    "name": "Baxter",
    "symbol": "BAX"
  },
  {
    "name": "BAYVIEW ACQUISITION CORPORATION",
    "symbol": "BAYA"
  },
  {
    "name": "BAYVIEW ACQUISITION CORPORATION",
    "symbol": "BAYAR"
  },
  {
    "name": "BAYVIEW ACQUISITION CORP UNIT",
    "symbol": "BAYAU"
  },
  {
    "name": "BlackBerry",
    "symbol": "BB"
  },
  {
    "name": "JPMORGAN BETABUILDERS U.S. AGGREGATE BOND ETF",
    "symbol": "BBAG"
  },
  {
    "name": "BigBear.ai Holdings",
    "symbol": "BBAI"
  },
  {
    "name": "BigBear.ai Holdings Warrant 2026/12/08 11.5C",
    "symbol": "BBAI.WS"
  },
  {
    "name": "BBVA Banco Frances SA",
    "symbol": "BBAR"
  },
  {
    "name": "JPMorgan BetaBuilders Developed Asia Pacific ex-Japan ETF",
    "symbol": "BBAX"
  },
  {
    "name": "BondBloxx BBB Rated 5-10 Year Corporate Bond ETF",
    "symbol": "BBBI"
  },
  {
    "name": "BondBloxx BBB Rated 10+ Year Corporate Bond ETF",
    "symbol": "BBBL"
  },
  {
    "name": "BondBloxx BBB Rated 1-5 Year Corporate Bond ETF",
    "symbol": "BBBS"
  },
  {
    "name": "Virtus LifeSci Biotech Clinical Trials ETF",
    "symbol": "BBC"
  },
  {
    "name": "JPMorgan BetaBuilders Canada ETF",
    "symbol": "BBCA"
  },
  {
    "name": "JPMORGAN BETABUILDERS USD INVESTMENT GRADE CORPORATE BOND ETF",
    "symbol": "BBCB"
  },
  {
    "name": "Concrete Pumping Holdings",
    "symbol": "BBCP"
  },
  {
    "name": "Bank Bradesco SA",
    "symbol": "BBD"
  },
  {
    "name": "Barings BDC Inc",
    "symbol": "BBDC"
  },
  {
    "name": "Bank Bradesco SA",
    "symbol": "BBDO"
  },
  {
    "name": "JPMORGAN BETABUILDERS EMERGING MARKETS EQUITY ETF",
    "symbol": "BBEM"
  },
  {
    "name": "JPMorgan BetaBuilders Europe ETF",
    "symbol": "BBEU"
  },
  {
    "name": "Beasley Broadcast",
    "symbol": "BBGI"
  },
  {
    "name": "VanEck Biotech ETF",
    "symbol": "BBH"
  },
  {
    "name": "JPMORGAN BETABUILDERS USD HIGH YIELD CORPORATE BOND ETF",
    "symbol": "BBHY"
  },
  {
    "name": "JPMorgan BetaBuilders U.S. Treasury Bond 3-10 Year ETF",
    "symbol": "BBIB"
  },
  {
    "name": "JPMorgan BetaBuilders International Equity ETF",
    "symbol": "BBIN"
  },
  {
    "name": "BridgeBio Pharma, Inc.",
    "symbol": "BBIO"
  },
  {
    "name": "JPMorgan BetaBuilders Japan ETF",
    "symbol": "BBJP"
  },
  {
    "name": "JPMorgan BetaBuilders U.S. Treasury Bond 20+ Year ETF",
    "symbol": "BBLB"
  },
  {
    "name": "Bone Biologics Corp",
    "symbol": "BBLG"
  },
  {
    "name": "Bone Biologics Corp",
    "symbol": "BBLGW"
  },
  {
    "name": "Babylon Holdings Ltd. Warrant 2026/10/21 11.5C",
    "symbol": "BBLN.WS"
  },
  {
    "name": "EA BRIDGEWAY BLUE CHIP ETF",
    "symbol": "BBLU"
  },
  {
    "name": "JPMorgan BetaBuilders U.S. Mid Cap Equity ETF",
    "symbol": "BBMC"
  },
  {
    "name": "BlackRock Taxable Municipal Bond Trust",
    "symbol": "BBN"
  },
  {
    "name": "Beta Bionics, Inc.",
    "symbol": "BBNX"
  },
  {
    "name": "Virtus LifeSci Biotech Products ETF",
    "symbol": "BBP"
  },
  {
    "name": "JPMorgan BetaBuilders MSCI US REIT ETF",
    "symbol": "BBRE"
  },
  {
    "name": "JPMorgan BetaBuilders U.S. Treasury Bond 1-3 Year ETF",
    "symbol": "BBSB"
  },
  {
    "name": "JPMorgan BetaBuilders U.S. Small Cap Equity ETF",
    "symbol": "BBSC"
  },
  {
    "name": "Barrett Business",
    "symbol": "BBSI"
  },
  {
    "name": "Brookfield Business Partners LP",
    "symbol": "BBU"
  },
  {
    "name": "Brookfield Business Corp",
    "symbol": "BBUC"
  },
  {
    "name": "JPMorgan BetaBuilders U.S. Equity ETF",
    "symbol": "BBUS"
  },
  {
    "name": "Banco Bilbao Vizcaya Argentaria SA",
    "symbol": "BBVA"
  },
  {
    "name": "Build-A-Bear Workshop",
    "symbol": "BBW"
  },
  {
    "name": "Bath & Body Works Inc.",
    "symbol": "BBWI"
  },
  {
    "name": "Best Buy",
    "symbol": "BBY"
  },
  {
    "name": "Brunswick",
    "symbol": "BC"
  },
  {
    "name": "BioAtla, Inc.",
    "symbol": "BCAB"
  },
  {
    "name": "Bank of Southern California NA",
    "symbol": "BCAL"
  },
  {
    "name": "BLACKROCK CAPITAL ALLOCATION TERM TRUST",
    "symbol": "BCAT"
  },
  {
    "name": "Bicara Therapeutics",
    "symbol": "BCAX"
  },
  {
    "name": "BCB Bancorp Inc",
    "symbol": "BCBP"
  },
  {
    "name": "Boise Cascade",
    "symbol": "BCC"
  },
  {
    "name": "Global X Bitcoin Covered Call ETF",
    "symbol": "BCCC"
  },
  {
    "name": "abrdn Bloomberg All Commodity Longer Dated Strategy K-1 Free ETF",
    "symbol": "BCD"
  },
  {
    "name": "BioCardia",
    "symbol": "BCDA"
  },
  {
    "name": "BIOCARDIA INC",
    "symbol": "BCDAW"
  },
  {
    "name": "Horizon Kinetics Blockchain Development ETF",
    "symbol": "BCDF"
  },
  {
    "name": "Bce Inc",
    "symbol": "BCE"
  },
  {
    "name": "Binah Capital Group Inc",
    "symbol": "BCG"
  },
  {
    "name": "BINAH CAP GROUP INC C/WTS 15/03/2029 (TO PUR COM)",
    "symbol": "BCGWW"
  },
  {
    "name": "Banco De Chile",
    "symbol": "BCH"
  },
  {
    "name": "GMO Beyond China ETF",
    "symbol": "BCHI"
  },
  {
    "name": "Principal Focused Blue Chip ETF",
    "symbol": "BCHP"
  },
  {
    "name": "abrdn Bloomberg All Commodity Strategy K-1 Free ETF",
    "symbol": "BCI"
  },
  {
    "name": "Bancreek International Large Cap ETF",
    "symbol": "BCIL"
  },
  {
    "name": "abrdn Bloomberg Industrial Metals Strategy K-1 Free ETF",
    "symbol": "BCIM"
  },
  {
    "name": "iShares BBB-B CLO Active ETF",
    "symbol": "BCLO"
  },
  {
    "name": "Baycom",
    "symbol": "BCML"
  },
  {
    "name": "Brink's",
    "symbol": "BCO"
  },
  {
    "name": "GRAYSCALE BITCOIN ADOPTERS ETF",
    "symbol": "BCOR"
  },
  {
    "name": "Balchem",
    "symbol": "BCPC"
  },
  {
    "name": "Biocryst Pharmaceuticals",
    "symbol": "BCRX"
  },
  {
    "name": "Barclays PLC",
    "symbol": "BCS"
  },
  {
    "name": "Blockchain Coinvestors Acquisition Corp I",
    "symbol": "BCSA"
  },
  {
    "name": "Blockchain Coinvestors Acquisition Corp I Warrant",
    "symbol": "BCSAW"
  },
  {
    "name": "Bain Capital Specialty Finance",
    "symbol": "BCSF"
  },
  {
    "name": "BriaCell Therapeutics Corp.",
    "symbol": "BCTX"
  },
  {
    "name": "BriaCell Therapeutics Corp. Warrant",
    "symbol": "BCTXW"
  },
  {
    "name": "BRIACELL THERAPEUTICS CORP C/WTS (TO PUR COM)",
    "symbol": "BCTXZ"
  },
  {
    "name": "Bancreek US Large Cap ETF",
    "symbol": "BCUS"
  },
  {
    "name": "Bancroft Fund",
    "symbol": "BCV"
  },
  {
    "name": "Bancroft Fund",
    "symbol": "BCV-A"
  },
  {
    "name": "BlackRock Resources & Commodities Strategy Trust",
    "symbol": "BCX"
  },
  {
    "name": "Bicycle Therapeutics Limited",
    "symbol": "BCYC"
  },
  {
    "name": "Bluemonte Core Bond ETF",
    "symbol": "BDBT"
  },
  {
    "name": "Belden",
    "symbol": "BDC"
  },
  {
    "name": "ETRACS Quarterly Pay 1.5x Leveraged MarketVector BDC Liquid Index ETN",
    "symbol": "BDCX"
  },
  {
    "name": "ETRACS MarketVector Business Development Companies Liquid Index ETN",
    "symbol": "BDCZ"
  },
  {
    "name": "Innovator U.S. Equity Buffer ETF - December",
    "symbol": "BDEC"
  },
  {
    "name": "BRIDGES CAPITAL TACTICAL ETF",
    "symbol": "BDGS"
  },
  {
    "name": "AAM BRENTVIEW DIVIDEND GROWTH ETF",
    "symbol": "BDIV"
  },
  {
    "name": "BlackRock Enhanced Equity Dividend Fund",
    "symbol": "BDJ"
  },
  {
    "name": "Flanigan'S Enterprises",
    "symbol": "BDL"
  },
  {
    "name": "Baird Medical Investment Holdings Ltd",
    "symbol": "BDMD"
  },
  {
    "name": "BAIRD MEDICAL INVESTMENT HLDGS LTD C/WTS 01/10/2029 (TO PUR COM)",
    "symbol": "BDMDW"
  },
  {
    "name": "Brandywine",
    "symbol": "BDN"
  },
  {
    "name": "BIODEXA PHARMACEUTICALS PLC SPON ADS EACH REP 5 ORD",
    "symbol": "BDRX"
  },
  {
    "name": "Breakwave Dry Bulk Shipping ETF",
    "symbol": "BDRY"
  },
  {
    "name": "Biodesix, Inc.",
    "symbol": "BDSX"
  },
  {
    "name": "Black Diamond Therapeutics, Inc.",
    "symbol": "BDTX"
  },
  {
    "name": "iMGP Berkshire Dividend Growth ETF",
    "symbol": "BDVG"
  },
  {
    "name": "Becton Dickinson",
    "symbol": "BDX"
  },
  {
    "name": "Bloom Energy Corp",
    "symbol": "BE"
  },
  {
    "name": "Bold Eagle Acquisition Corp",
    "symbol": "BEAG"
  },
  {
    "name": "BOLD EAGLE ACQUISITION CORP COM USD0.0001 CL A",
    "symbol": "BEAGR"
  },
  {
    "name": "Bold Eagle Acquisition (ex-Spinning Eagle)",
    "symbol": "BEAGU"
  },
  {
    "name": "Beam Therapeutics, Inc.",
    "symbol": "BEAM"
  },
  {
    "name": "Heartbeam Inc",
    "symbol": "BEAT"
  },
  {
    "name": "Heartbeam Inc Warrant",
    "symbol": "BEATW"
  },
  {
    "name": "B/E Aerospace",
    "symbol": "BEAV"
  },
  {
    "name": "Bright Scholar Education Holdings Ltd",
    "symbol": "BEDU"
  },
  {
    "name": "AdvisorShares Hotel ETF",
    "symbol": "BEDZ"
  },
  {
    "name": "Beam Global",
    "symbol": "BEEM"
  },
  {
    "name": "Beam Global Warrants",
    "symbol": "BEEMW"
  },
  {
    "name": "Mobile Infrastructure Corporation New",
    "symbol": "BEEP"
  },
  {
    "name": "The BeeHive Fund",
    "symbol": "BEEX"
  },
  {
    "name": "Honeytree U.S. Equity ETF",
    "symbol": "BEEZ"
  },
  {
    "name": "RAREVIEW 2X BULL CRYPTOCURRENCY & PRECIOUS METALS ETF",
    "symbol": "BEGS"
  },
  {
    "name": "KE Holdings Inc.",
    "symbol": "BEKE"
  },
  {
    "name": "Bel Fuse",
    "symbol": "BELFA"
  },
  {
    "name": "Bel Fuse",
    "symbol": "BELFB"
  },
  {
    "name": "iShares Long-Term U.S. Equity Active ETF",
    "symbol": "BELT"
  },
  {
    "name": "ISHARES J.P. MORGAN BROAD USD EMERGING MARKETS BOND ETF",
    "symbol": "BEMB"
  },
  {
    "name": "Franklin Resources",
    "symbol": "BEN"
  },
  {
    "name": "Beneficient",
    "symbol": "BENF"
  },
  {
    "name": "BENEFICIENT C/WTS 07/06/2028 (TO PUR COM)",
    "symbol": "BENFW"
  },
  {
    "name": "HORIZON LANDMARK ETF",
    "symbol": "BENJ"
  },
  {
    "name": "Brookfield Renewable Partners LP",
    "symbol": "BEP"
  },
  {
    "name": "Brookfield Renewable Corp.",
    "symbol": "BEPC"
  },
  {
    "name": "Brookfield BRP Holdings Inc.",
    "symbol": "BEPH"
  },
  {
    "name": "Brookfield BRP Holdings (Canada) Inc",
    "symbol": "BEPI"
  },
  {
    "name": "BROOKFIELD BRP HLDGS INC 7.250% PERPETUAL SUBORDINATED NOTES",
    "symbol": "BEPJ"
  },
  {
    "name": "BROOKFIELD BRP HLDGS INC 7.250% PERPETUAL SUBORDINATED NOTES",
    "symbol": "BEPJ.PR"
  },
  {
    "name": "MicroSectors FANG & Innovation -3X Inverse Leveraged ETN",
    "symbol": "BERZ"
  },
  {
    "name": "Bastion Energy ETF",
    "symbol": "BESF"
  },
  {
    "name": "ProShares Bitcoin & Ether Equal Weight ETF",
    "symbol": "BETE"
  },
  {
    "name": "ProShares Bitcoin & Ether Market Cap Weight ETF",
    "symbol": "BETH"
  },
  {
    "name": "BETTER HOME & FINANCE HOLDING",
    "symbol": "BETR"
  },
  {
    "name": "Better Home & Finance Holding Company",
    "symbol": "BETRW"
  },
  {
    "name": "Bit Brother Limited",
    "symbol": "BETS"
  },
  {
    "name": "Roundhill Sports Betting & iGaming ETF",
    "symbol": "BETZ"
  },
  {
    "name": "Brown-Forman",
    "symbol": "BF.A"
  },
  {
    "name": "Brown-Forman",
    "symbol": "BF.B"
  },
  {
    "name": "Battery Future Acquisition Corp. Warrant",
    "symbol": "BFAC.WS"
  },
  {
    "name": "Bright Horizons Family Solutions",
    "symbol": "BFAM"
  },
  {
    "name": "FT Vest Bitcoin Strategy Floor15 ETF - April",
    "symbol": "BFAP"
  },
  {
    "name": "Bank First National Corporation",
    "symbol": "BFC"
  },
  {
    "name": "Innovator U.S. Equity Buffer ETF - February",
    "symbol": "BFEB"
  },
  {
    "name": "Bread Financial Holdings, Inc.",
    "symbol": "BFH"
  },
  {
    "name": "BankFinancial",
    "symbol": "BFIN"
  },
  {
    "name": "Global X Health & Wellness ETF",
    "symbol": "BFIT"
  },
  {
    "name": "BUILD BOND INNOVATION ETF",
    "symbol": "BFIX"
  },
  {
    "name": "FT Vest Bitcoin Strategy Floor15 ETF - July",
    "symbol": "BFJL"
  },
  {
    "name": "BlackRock Municipal Income Trust",
    "symbol": "BFK"
  },
  {
    "name": "Butterfly Network Inc",
    "symbol": "BFLY"
  },
  {
    "name": "Butterfly Network Inc Warrant 2025/06/29 11.5C",
    "symbol": "BFLY.WS"
  },
  {
    "name": "Barron's 400 ETF",
    "symbol": "BFOR"
  },
  {
    "name": "Westwood LBRTY Global Equity ETF",
    "symbol": "BFRE"
  },
  {
    "name": "Bullfrog AI Holdings, Inc.",
    "symbol": "BFRG"
  },
  {
    "name": "BULLFROG AI HOLDINGS INC",
    "symbol": "BFRGW"
  },
  {
    "name": "Biofrontera Inc",
    "symbol": "BFRI"
  },
  {
    "name": "Biofrontera Inc Warrant",
    "symbol": "BFRIW"
  },
  {
    "name": "Innovator Equity Managed 100 Buffer ETF",
    "symbol": "BFRZ"
  },
  {
    "name": "Saul Centers",
    "symbol": "BFS"
  },
  {
    "name": "Business First Bancshares, Inc.",
    "symbol": "BFST"
  },
  {
    "name": "BlackRock California Municipal Income Trust",
    "symbol": "BFZ"
  },
  {
    "name": "Bunge",
    "symbol": "BG"
  },
  {
    "name": "BLACKSTONE STRATEGIC CREDIT 2027 TERM FUND",
    "symbol": "BGB"
  },
  {
    "name": "BGC GROUP",
    "symbol": "BGC"
  },
  {
    "name": "BAHL & GAYNOR DIVIDEND ETF",
    "symbol": "BGDV"
  },
  {
    "name": "Big 5 Sporting Goods",
    "symbol": "BGFV"
  },
  {
    "name": "Babson Capital Global Short Duration High Yield Fund",
    "symbol": "BGH"
  },
  {
    "name": "Birks",
    "symbol": "BGI"
  },
  {
    "name": "Bahl & Gaynor Income Growth ETF",
    "symbol": "BGIG"
  },
  {
    "name": "Bgin Blockchain Ltd.",
    "symbol": "BGIN"
  },
  {
    "name": "Blue Gold Ltd",
    "symbol": "BGL"
  },
  {
    "name": "BioNexus Gene Lab Corp.",
    "symbol": "BGLC"
  },
  {
    "name": "FT Vest Gold Strategy Quarterly Buffer ETF",
    "symbol": "BGLD"
  },
  {
    "name": "BLUE GOLD LIMITED C/WTS 01/04/2030(TO PUR COM)",
    "symbol": "BGLWW"
  },
  {
    "name": "BGM Group Ltd",
    "symbol": "BGM"
  },
  {
    "name": "BlackRock Energy & Resources Trust",
    "symbol": "BGR"
  },
  {
    "name": "iShares USD Green Bond ETF",
    "symbol": "BGRN"
  },
  {
    "name": "iShares Large Cap Growth Active ETF",
    "symbol": "BGRO"
  },
  {
    "name": "B&G Foods Inc",
    "symbol": "BGS"
  },
  {
    "name": "BG Staffing",
    "symbol": "BGSF"
  },
  {
    "name": "BlackRock Floating Rate Income Trust Fund",
    "symbol": "BGT"
  },
  {
    "name": "Blackstone/GSO Long-Short Credit Income Fund",
    "symbol": "BGX"
  },
  {
    "name": "BlackRock International Growth & Income Trust",
    "symbol": "BGY"
  },
  {
    "name": "Biglari",
    "symbol": "BH"
  },
  {
    "name": "Biglari Holdings Inc.",
    "symbol": "BH.A"
  },
  {
    "name": "Blue Hat Interactive Entertainment Technology",
    "symbol": "BHAT"
  },
  {
    "name": "Bar Harbor Bankshares",
    "symbol": "BHB"
  },
  {
    "name": "Bausch Health Companies Inc",
    "symbol": "BHC"
  },
  {
    "name": "Benchmark Electronics",
    "symbol": "BHE"
  },
  {
    "name": "Brighthouse Financial Inc",
    "symbol": "BHF"
  },
  {
    "name": " Brighthouse Financial Inc",
    "symbol": "BHFAL"
  },
  {
    "name": "Brighthouse Financial Inc",
    "symbol": "BHFAM"
  },
  {
    "name": "Brighthouse Financial Inc",
    "symbol": "BHFAN"
  },
  {
    "name": "Brighthouse Financial Inc",
    "symbol": "BHFAO"
  },
  {
    "name": "Brighthouse Financial Inc",
    "symbol": "BHFAP"
  },
  {
    "name": "Benson Hill WTS",
    "symbol": "BHIL.WS"
  },
  {
    "name": "BlackRock Core Bond Trust",
    "symbol": "BHK"
  },
  {
    "name": "Berkshire Hills",
    "symbol": "BHLB"
  },
  {
    "name": "Bluerock Homes Trust",
    "symbol": "BHM"
  },
  {
    "name": "BHP Billiton",
    "symbol": "BHP"
  },
  {
    "name": "Braemar Hotels & Resorts Inc.",
    "symbol": "BHR"
  },
  {
    "name": "Burke & Herbert Financial Services Corp.",
    "symbol": "BHRB"
  },
  {
    "name": "BIOHARVEST SCIENCES INC",
    "symbol": "BHST"
  },
  {
    "name": "BlackRock Virginia Municipal Bond Trust",
    "symbol": "BHV"
  },
  {
    "name": "Biohaven Pharmaceutical Holding Co Ltd.",
    "symbol": "BHVN"
  },
  {
    "name": "XTRACKERS USD HIGH YIELD BB-B EX FINANCIALS ETF",
    "symbol": "BHYB"
  },
  {
    "name": "bioAffinity Technologies, Inc.",
    "symbol": "BIAF"
  },
  {
    "name": "bioAffinity Technologies Equity Warrants Exp 23 June 2027 Warrant",
    "symbol": "BIAFW"
  },
  {
    "name": "ProShares Ultra Nasdaq Biotechnology",
    "symbol": "BIB"
  },
  {
    "name": "Inspire 100 ETF",
    "symbol": "BIBL"
  },
  {
    "name": "BlackRock International Dividend ETF",
    "symbol": "BIDD"
  },
  {
    "name": "Baidu",
    "symbol": "BIDU"
  },
  {
    "name": "BigCommerce Holdings",
    "symbol": "BIGC"
  },
  {
    "name": "YieldMax Target 12 Big 50 Option Income ETF",
    "symbol": "BIGY"
  },
  {
    "name": "Biogen",
    "symbol": "BIIB"
  },
  {
    "name": "SPDR Bloomberg 1-3 Month T-Bill ETF",
    "symbol": "BIL"
  },
  {
    "name": "MACQUARIE GLOBAL LISTED INFRASTRUCTURE ETF",
    "symbol": "BILD"
  },
  {
    "name": "Bilibili Inc.",
    "symbol": "BILI"
  },
  {
    "name": "BILL HOLDINGS INC",
    "symbol": "BILL"
  },
  {
    "name": "SPDR Bloomberg 3-12 Month T-Bill ETF",
    "symbol": "BILS"
  },
  {
    "name": "PIMCO Ultra Short Government Active ETF",
    "symbol": "BILZ"
  },
  {
    "name": "iShares Flexible Income Active ETF",
    "symbol": "BINC"
  },
  {
    "name": "Bluemonte Global Equity ETF",
    "symbol": "BINT"
  },
  {
    "name": "BRANDES INTERNATIONAL ETF",
    "symbol": "BINV"
  },
  {
    "name": "Bio-Rad Laboratories",
    "symbol": "BIO"
  },
  {
    "name": "Bio-Rad Laboratories",
    "symbol": "BIO.B"
  },
  {
    "name": "BioAge Labs Inc.",
    "symbol": "BIOA"
  },
  {
    "name": "Bioceres Crop Solutions Corp.",
    "symbol": "BIOX"
  },
  {
    "name": "Brookfield Infrastructure Partners LP",
    "symbol": "BIP"
  },
  {
    "name": "Brookfield Infrastructure Corp",
    "symbol": "BIPC"
  },
  {
    "name": "Brookfield Infrastructure Finance ULC",
    "symbol": "BIPH"
  },
  {
    "name": "BIP Bermuda Holdings I Ltd",
    "symbol": "BIPI"
  },
  {
    "name": "BROOKFIELD INFRA FIN ULC 7.250% SUB NTS 31/05/2084 USD25",
    "symbol": "BIPJ"
  },
  {
    "name": "Allbirds, Inc.",
    "symbol": "BIRD"
  },
  {
    "name": "Birkenstock Holding plc",
    "symbol": "BIRK"
  },
  {
    "name": "ProShares UltraShort Nasdaq Biotechnology",
    "symbol": "BIS"
  },
  {
    "name": "Blackrock Multi-Sector Income Trust",
    "symbol": "BIT"
  },
  {
    "name": "Bitwise Bitcoin ETF",
    "symbol": "BITB"
  },
  {
    "name": "BITWISE BITCOIN STRATEGY OPTIMUM ROLL ETF",
    "symbol": "BITC"
  },
  {
    "name": "Bitfarms Ltd.",
    "symbol": "BITF"
  },
  {
    "name": "ProShares Short Bitcoin ETF",
    "symbol": "BITI"
  },
  {
    "name": "ProShares Bitcoin ETF",
    "symbol": "BITO"
  },
  {
    "name": "Bitwise Crypto Industry Innovators ETF",
    "symbol": "BITQ"
  },
  {
    "name": "GLOBAL X BLOCKCHAIN & BITCOIN STRATEGY ETF",
    "symbol": "BITS"
  },
  {
    "name": "ProShares Ultra Bitcoin ETF",
    "symbol": "BITU"
  },
  {
    "name": "2X BITCOIN STRATEGY ETF",
    "symbol": "BITX"
  },
  {
    "name": "Amplify Bitcoin 24% Premium Income ETF",
    "symbol": "BITY"
  },
  {
    "name": "Vanguard Intermediate-Term Bond ETF",
    "symbol": "BIV"
  },
  {
    "name": "BioVie Inc",
    "symbol": "BIVI"
  },
  {
    "name": "Baiya International Group Inc",
    "symbol": "BIYA"
  },
  {
    "name": "VanECk BDC Income ETF",
    "symbol": "BIZD"
  },
  {
    "name": "BJ's Wholesale Club Holdings Inc.",
    "symbol": "BJ"
  },
  {
    "name": "Innovator U.S. Equity Buffer ETF - January",
    "symbol": "BJAN"
  },
  {
    "name": "Bluejay Diagnostics Inc",
    "symbol": "BJDX"
  },
  {
    "name": "VanEck Gaming ETF",
    "symbol": "BJK"
  },
  {
    "name": "BJ's Restaurants",
    "symbol": "BJRI"
  },
  {
    "name": "Innovator U.S. Equity Buffer ETF - July",
    "symbol": "BJUL"
  },
  {
    "name": "Innovator U.S. Equity Buffer ETF - June",
    "symbol": "BJUN"
  },
  {
    "name": "Bank of New York Mellon",
    "symbol": "BK"
  },
  {
    "name": "BANK OF NEW YORK MELLON CORP DEP SHS REPG 1/4000TH INT SER K PFD",
    "symbol": "BK.PRK"
  },
  {
    "name": "BNY Mellon Core Bond ETF",
    "symbol": "BKAG"
  },
  {
    "name": "BlackRock Capital Investment",
    "symbol": "BKCC"
  },
  {
    "name": "BNY MELLON CONCENTRATED GROWTH ETF",
    "symbol": "BKCG"
  },
  {
    "name": "Global X Blockchain ETF",
    "symbol": "BKCH"
  },
  {
    "name": "BNY MELLON CONCENTRATED INTERNATIONAL ETF",
    "symbol": "BKCI"
  },
  {
    "name": "Brookdale Senior Living",
    "symbol": "BKD"
  },
  {
    "name": "BNY MELLON DYNAMIC VALUE ETF",
    "symbol": "BKDV"
  },
  {
    "name": "Buckle",
    "symbol": "BKE"
  },
  {
    "name": "BNY Mellon Emerging Markets Equity ETF",
    "symbol": "BKEM"
  },
  {
    "name": "iShares MSCI BIC ETF",
    "symbol": "BKF"
  },
  {
    "name": "BNY MELLON GLOBAL INFRASTRUCTURE INCOME ETF",
    "symbol": "BKGI"
  },
  {
    "name": "Black Hills",
    "symbol": "BKH"
  },
  {
    "name": "Black Hawk Acquisition Corp",
    "symbol": "BKHA"
  },
  {
    "name": "Black Hawk Acquisition Corp",
    "symbol": "BKHAR"
  },
  {
    "name": "Black Hawk Acquisition Corp.",
    "symbol": "BKHAU"
  },
  {
    "name": "BNY Mellon High Yield ETF",
    "symbol": "BKHY"
  },
  {
    "name": "BNY Mellon International Equity ETF",
    "symbol": "BKIE"
  },
  {
    "name": "BNY MELLON INNOVATORS ETF",
    "symbol": "BKIV"
  },
  {
    "name": "Bakkt Holdings, Inc.",
    "symbol": "BKKT"
  },
  {
    "name": "Bakkt Holdings, Inc. WTS 2026/07/01 11.5C",
    "symbol": "BKKT.WS"
  },
  {
    "name": "BNY Mellon US Large Cap Core Equity ETF",
    "symbol": "BKLC"
  },
  {
    "name": "Invesco Senior Loan ETF",
    "symbol": "BKLN"
  },
  {
    "name": "BNY Mellon US Mid Cap Core Equity ETF",
    "symbol": "BKMC"
  },
  {
    "name": "BlackRock Investment Quality Municipal",
    "symbol": "BKN"
  },
  {
    "name": "Booking Holdings",
    "symbol": "BKNG"
  },
  {
    "name": "Baker Hughes",
    "symbol": "BKR"
  },
  {
    "name": "BNY Mellon US Small Cap Core Equity ETF",
    "symbol": "BKSE"
  },
  {
    "name": "BlackSky Technology Inc.",
    "symbol": "BKSY"
  },
  {
    "name": "BlackSky Technology Inc. Warrant",
    "symbol": "BKSY.WS"
  },
  {
    "name": "BlackRock Income Trust",
    "symbol": "BKT"
  },
  {
    "name": "BK Technologies, Inc...",
    "symbol": "BKTI"
  },
  {
    "name": "BankUnited",
    "symbol": "BKU"
  },
  {
    "name": "BNY Mellon Ultra Short Income ETF",
    "symbol": "BKUI"
  },
  {
    "name": "BKV Corp.",
    "symbol": "BKV"
  },
  {
    "name": "BNY MELLON WOMEN'S OPPORTUNITIES ETF",
    "symbol": "BKWO"
  },
  {
    "name": "KBW Bank Index",
    "symbol": "BKX"
  },
  {
    "name": "BIO-key International, Inc.",
    "symbol": "BKYI"
  },
  {
    "name": "Blackline Inc.",
    "symbol": "BL"
  },
  {
    "name": "Bellevue Life Sciences Acquisition Corp",
    "symbol": "BLACR"
  },
  {
    "name": "Blue Bird",
    "symbol": "BLBD"
  },
  {
    "name": "Blackboxstocks Inc.",
    "symbol": "BLBX"
  },
  {
    "name": "Siren Nasdaq NexGen Economy ETF",
    "symbol": "BLCN"
  },
  {
    "name": "Bausch + Lomb Corp.",
    "symbol": "BLCO"
  },
  {
    "name": "iShares Large Cap Core Active ETF",
    "symbol": "BLCR"
  },
  {
    "name": "iShares Large Cap Value Active ETF",
    "symbol": "BLCV"
  },
  {
    "name": "TopBuild",
    "symbol": "BLD"
  },
  {
    "name": "Blade Air Mobility In.",
    "symbol": "BLDE"
  },
  {
    "name": "BLADE AIR MOBILITY INC C/WTS 07/05/2026 (TO PUR COM)",
    "symbol": "BLDEW"
  },
  {
    "name": "Cambria Global Real Estate ETF",
    "symbol": "BLDG"
  },
  {
    "name": "Ballard Power",
    "symbol": "BLDP"
  },
  {
    "name": "Builders FirstSource",
    "symbol": "BLDR"
  },
  {
    "name": "BlackRock Municipal Income Trust II",
    "symbol": "BLE"
  },
  {
    "name": "Inspire Global Hope ETF",
    "symbol": "BLES"
  },
  {
    "name": "Bleuacacia Ltd",
    "symbol": "BLEU"
  },
  {
    "name": "Bleuacacia Ltd",
    "symbol": "BLEUU"
  },
  {
    "name": "Bleuacacia Ltd Warrant",
    "symbol": "BLEUW"
  },
  {
    "name": "BioLife Solutions",
    "symbol": "BLFS"
  },
  {
    "name": "Blue Foundry Bancorp",
    "symbol": "BLFY"
  },
  {
    "name": "Bluemonte Large Cap Growth ETF",
    "symbol": "BLGR"
  },
  {
    "name": "Bridgeline Digital",
    "symbol": "BLIN"
  },
  {
    "name": "BeLive",
    "symbol": "BLIV"
  },
  {
    "name": "BlackRock",
    "symbol": "BLK"
  },
  {
    "name": "Blackbaud",
    "symbol": "BLKB"
  },
  {
    "name": "Invesco Alerian Galaxy Blockchain Users and Decentralized Commerce ETF",
    "symbol": "BLKC"
  },
  {
    "name": "JPMorgan Sustainable Infrastructure ETF",
    "symbol": "BLLD"
  },
  {
    "name": "Bloomin",
    "symbol": "BLMN"
  },
  {
    "name": "BloomZ, Inc.",
    "symbol": "BLMZ"
  },
  {
    "name": "Blend Labs, Inc.",
    "symbol": "BLND"
  },
  {
    "name": "Beeline Holdings",
    "symbol": "BLNE"
  },
  {
    "name": "Blink Charging",
    "symbol": "BLNK"
  },
  {
    "name": "Amplify Transformational Data Sharing ETF",
    "symbol": "BLOK"
  },
  {
    "name": "Nicholas Crypto Income ETF",
    "symbol": "BLOX"
  },
  {
    "name": "BioLine Rx",
    "symbol": "BLRX"
  },
  {
    "name": "Bluemonte Short Term Bond ETF",
    "symbol": "BLST"
  },
  {
    "name": "Bluemonte Long Term Bond ETF",
    "symbol": "BLTD"
  },
  {
    "name": "Belite Bio, Inc.",
    "symbol": "BLTE"
  },
  {
    "name": "BlueRiver Acquisition Corp. Warrant",
    "symbol": "BLUA.WS"
  },
  {
    "name": "Bluemonte Large Cap Core ETF",
    "symbol": "BLUC"
  },
  {
    "name": "Bluemonte Diversified Income ETF",
    "symbol": "BLUI"
  },
  {
    "name": "Blue Water Acquisition Corp III",
    "symbol": "BLUWU"
  },
  {
    "name": "Bluemonte Dynamic Total Market ETF",
    "symbol": "BLUX"
  },
  {
    "name": "Vanguard Long-Term Bond ETF",
    "symbol": "BLV"
  },
  {
    "name": "BeLive Holdings",
    "symbol": "BLVE"
  },
  {
    "name": "BlackRock Limited Duration Income",
    "symbol": "BLW"
  },
  {
    "name": "Banco Latinoamericano de Comercio Exterior SA",
    "symbol": "BLX"
  },
  {
    "name": "Backblaze, Inc.",
    "symbol": "BLZE"
  },
  {
    "name": "Banco Macro SA",
    "symbol": "BMA"
  },
  {
    "name": "Black Mountain Acquisition Corp.",
    "symbol": "BMAC"
  },
  {
    "name": "Black Mountain Acquisition Corp.",
    "symbol": "BMAC.U"
  },
  {
    "name": "Innovator U.S. Equity Buffer ETF - March",
    "symbol": "BMAR"
  },
  {
    "name": "REX Bitcoin Corporate Treasury Convertible Bond ETF",
    "symbol": "BMAX"
  },
  {
    "name": "Innovator U.S. Equity Buffer ETF - May",
    "symbol": "BMAY"
  },
  {
    "name": "Bumble Inc.",
    "symbol": "BMBL"
  },
  {
    "name": "VictoryShares WestEnd Economic Cycle Bond ETF",
    "symbol": "BMDL"
  },
  {
    "name": "BlackRock Health Sciences Trust",
    "symbol": "BME"
  },
  {
    "name": "Biomea Fusion, Inc.",
    "symbol": "BMEA"
  },
  {
    "name": "iShares Health Innovation Active ETF",
    "symbol": "BMED"
  },
  {
    "name": "BLACKROCK HEALTH SCIENCES TERM TRST",
    "symbol": "BMEZ"
  },
  {
    "name": "Basel Medical Group Ltd",
    "symbol": "BMGL"
  },
  {
    "name": "Bluemount Holdings Limited",
    "symbol": "BMHL"
  },
  {
    "name": "Badger Meter",
    "symbol": "BMI"
  },
  {
    "name": "BMO Dorsey Wright MLP Index ETN",
    "symbol": "BMLP"
  },
  {
    "name": "BlackRock 2037 Municipal Target Term",
    "symbol": "BMN"
  },
  {
    "name": "BitMine Immersion Technologies Inc.",
    "symbol": "BMNR"
  },
  {
    "name": "Bank of Montreal",
    "symbol": "BMO"
  },
  {
    "name": "Beamr Imaging",
    "symbol": "BMR"
  },
  {
    "name": "Biomerica",
    "symbol": "BMRA"
  },
  {
    "name": "Bank of Marin",
    "symbol": "BMRC"
  },
  {
    "name": "Biomarin Pharmaceutical",
    "symbol": "BMRN"
  },
  {
    "name": "INVESCO BLOOMBERG MVP MULTI-FACTOR ETF",
    "symbol": "BMVP"
  },
  {
    "name": "Bristol-Myers Squibb",
    "symbol": "BMY"
  },
  {
    "name": "Brookfield Corp",
    "symbol": "BN"
  },
  {
    "name": "Brand Engagement Network Inc.",
    "symbol": "BNAI"
  },
  {
    "name": "BRAND ENGAGEMENT NETWORK INC C/WTS 14/03/2029 (TO PUR COM)",
    "symbol": "BNAIW"
  },
  {
    "name": "Vanguard Total Bond Market ETF",
    "symbol": "BND"
  },
  {
    "name": "FlexShares Core Select Bond Fund",
    "symbol": "BNDC"
  },
  {
    "name": "Quadratic Deflation ETF",
    "symbol": "BNDD"
  },
  {
    "name": "Neos Enhanced Income Aggregate Bond ETF",
    "symbol": "BNDI"
  },
  {
    "name": "Infrastructure Capital Bond Income ETF",
    "symbol": "BNDS"
  },
  {
    "name": "Vanguard Total World Bond ETF",
    "symbol": "BNDW"
  },
  {
    "name": "Vanguard Total International Bond ETF",
    "symbol": "BNDX"
  },
  {
    "name": "Horizon Core Bond ETF",
    "symbol": "BNDY"
  },
  {
    "name": "Barnes & Noble Education",
    "symbol": "BNED"
  },
  {
    "name": "First Trust S-Network Streaming and Gaming ETF",
    "symbol": "BNGE"
  },
  {
    "name": "Bionano Genomics",
    "symbol": "BNGO"
  },
  {
    "name": "Brookfield Finance Inc.",
    "symbol": "BNH"
  },
  {
    "name": "Bannix Acquisition Corp.",
    "symbol": "BNIXU"
  },
  {
    "name": "Brookfield Finance I (UK) plc",
    "symbol": "BNJ"
  },
  {
    "name": "MicroSectors US Big Banks Index -3X Inverse Leveraged ETN",
    "symbol": "BNKD"
  },
  {
    "name": "MicroSectors U.S. Big Banks 3X Leveraged ETNs",
    "symbol": "BNKU"
  },
  {
    "name": "Broadstone Net Lease, Inc.",
    "symbol": "BNL"
  },
  {
    "name": "United States Brent Oil Fund LP",
    "symbol": "BNO"
  },
  {
    "name": "Innovator U.S. Equity Buffer ETF - November",
    "symbol": "BNOV"
  },
  {
    "name": "Burning Rock Biotech Limited",
    "symbol": "BNR"
  },
  {
    "name": "Brenmiller Energy Ltd",
    "symbol": "BNRG"
  },
  {
    "name": "Bank of Nova Scotia",
    "symbol": "BNS"
  },
  {
    "name": "BROOKFIELD WEALTH SOLUTIONS LTD",
    "symbol": "BNT"
  },
  {
    "name": "Benitec Biopharma",
    "symbol": "BNTC"
  },
  {
    "name": "BioNTech SE",
    "symbol": "BNTX"
  },
  {
    "name": "BlackRock New York Municipal Income Trust",
    "symbol": "BNY"
  },
  {
    "name": "BANZAI INTERNATIONAL INC",
    "symbol": "BNZI"
  },
  {
    "name": "BANZAI INTERNATIONAL INC C/WTS (TO PUR COM)",
    "symbol": "BNZIW"
  },
  {
    "name": "SonicShares Global Shipping ETF",
    "symbol": "BOAT"
  },
  {
    "name": "CORE16 Best of Breed Premier Index ETF",
    "symbol": "BOBP"
  },
  {
    "name": "Boston Omaha Corporation",
    "symbol": "BOC"
  },
  {
    "name": "Blue Ocean Acquisition Corp Warrant",
    "symbol": "BOCNW"
  },
  {
    "name": "Innovator U.S. Equity Buffer ETF - October",
    "symbol": "BOCT"
  },
  {
    "name": "The Beachbody Company",
    "symbol": "BODI"
  },
  {
    "name": "BlackRock Global Opportunities Equity Trust",
    "symbol": "BOE"
  },
  {
    "name": "Direxion Daily BA Bear 1X Shares",
    "symbol": "BOED"
  },
  {
    "name": "Leverage Shares 2X Long BA Daily ETF",
    "symbol": "BOEG"
  },
  {
    "name": "Direxion Daily BA Bull 2X Shares",
    "symbol": "BOEU"
  },
  {
    "name": "Branchout Foods Inc.",
    "symbol": "BOF"
  },
  {
    "name": "Bank of Hawaii",
    "symbol": "BOH"
  },
  {
    "name": "BANK OF HAWAII CORPORATION DEP SHS REPSTG 1/40TH INT SH NON CUM PER",
    "symbol": "BOH.PRB"
  },
  {
    "name": "ProShares Ultra Bloomberg Natural Gas",
    "symbol": "BOIL"
  },
  {
    "name": "BOK Financial Corp",
    "symbol": "BOKF"
  },
  {
    "name": "Boundless Bio, Inc.",
    "symbol": "BOLD"
  },
  {
    "name": "Bolt Biotherapeutics, Inc.",
    "symbol": "BOLT"
  },
  {
    "name": "Bon Natural Life Ltd",
    "symbol": "BON"
  },
  {
    "name": "Pimco Total Return ETF",
    "symbol": "BOND"
  },
  {
    "name": "DMC Global",
    "symbol": "BOOM"
  },
  {
    "name": "Boot Barn",
    "symbol": "BOOT"
  },
  {
    "name": "Borr Drilling Ltd",
    "symbol": "BORR"
  },
  {
    "name": "BOS Better Online Solutions",
    "symbol": "BOSC"
  },
  {
    "name": "Bank of the James",
    "symbol": "BOTJ"
  },
  {
    "name": "Themes Robotics & Automation Etf",
    "symbol": "BOTT"
  },
  {
    "name": "Global X Robotics & Artificial Intelligence ETF",
    "symbol": "BOTZ"
  },
  {
    "name": "Innovator IBD Breakout Opportunities ETF",
    "symbol": "BOUT"
  },
  {
    "name": "Bowhead Specialty Holdings",
    "symbol": "BOW"
  },
  {
    "name": "Bowen Acquisition Corp",
    "symbol": "BOWN"
  },
  {
    "name": "Bowen Acquisition Corp",
    "symbol": "BOWNR"
  },
  {
    "name": "Bowen Acquisition Corp.",
    "symbol": "BOWNU"
  },
  {
    "name": "BowX Acquisition",
    "symbol": "BOWXU"
  },
  {
    "name": "Box",
    "symbol": "BOX"
  },
  {
    "name": "Alpha Architect Aggregate Bond ETF",
    "symbol": "BOXA"
  },
  {
    "name": "Boxed Inc Warrant 2025/12/22 11.5C",
    "symbol": "BOXD.WS"
  },
  {
    "name": "Boxlight Corp",
    "symbol": "BOXL"
  },
  {
    "name": "ALPHA ARCHITECT 1-3 MONTH BOX ETF",
    "symbol": "BOXX"
  },
  {
    "name": "BP PLC",
    "symbol": "BP"
  },
  {
    "name": "BLACKROCK FUTURE FINANCIAL AND TECHNOLOGY ETF",
    "symbol": "BPAY"
  },
  {
    "name": "Boston Private",
    "symbol": "BPFH"
  },
  {
    "name": "BP P.L.C. ADRhedged",
    "symbol": "BPH"
  },
  {
    "name": "Grayscale Bitcoin Premium Income ETF",
    "symbol": "BPI"
  },
  {
    "name": "Popular",
    "symbol": "BPOP"
  },
  {
    "name": "Popular Capital Trust II",
    "symbol": "BPOPM"
  },
  {
    "name": "The Bank of Princeton",
    "symbol": "BPRN"
  },
  {
    "name": "Brookfield Property Partners LP",
    "symbol": "BPY"
  },
  {
    "name": "Brookfield Property Partners LP",
    "symbol": "BPYPM"
  },
  {
    "name": "Brookfield Property Partners LP",
    "symbol": "BPYPN"
  },
  {
    "name": "Brookfield Property Partners LP",
    "symbol": "BPYPO"
  },
  {
    "name": "Brookfield Property Partners LP",
    "symbol": "BPYPP"
  },
  {
    "name": "Brookfield Property REIT Inc.",
    "symbol": "BPYU"
  },
  {
    "name": "Brookfield Property Reit Inc",
    "symbol": "BPYUP"
  },
  {
    "name": "Boqii Holding Limited",
    "symbol": "BQ"
  },
  {
    "name": "Broadridge Financial Solutions",
    "symbol": "BR"
  },
  {
    "name": "Broad Capital Acquisition Corp",
    "symbol": "BRAC"
  },
  {
    "name": "Broad Capital Acquisition Corp.",
    "symbol": "BRACR"
  },
  {
    "name": "Broad Capital Acquisition Corp",
    "symbol": "BRACU"
  },
  {
    "name": "Bragg Gaming Group Inc",
    "symbol": "BRAG"
  },
  {
    "name": "Global X Brazil Active ETF",
    "symbol": "BRAZ"
  },
  {
    "name": "BellRing Brands, Inc.",
    "symbol": "BRBR"
  },
  {
    "name": "Blue Ridge Bankshares Inc",
    "symbol": "BRBS"
  },
  {
    "name": "Brady",
    "symbol": "BRC"
  },
  {
    "name": "BRC Inc",
    "symbol": "BRCC"
  },
  {
    "name": "Bridge Investment Group Holdings Inc.",
    "symbol": "BRDG"
  },
  {
    "name": "Brera Holdings PLC",
    "symbol": "BREA"
  },
  {
    "name": "VanEck Brazil Small-Cap ETF",
    "symbol": "BRF"
  },
  {
    "name": "Barfresh Food Group Inc.",
    "symbol": "BRFH"
  },
  {
    "name": "BRF SA",
    "symbol": "BRFS"
  },
  {
    "name": "iShares High Yield Active ETF",
    "symbol": "BRHY"
  },
  {
    "name": "BrilliA Inc.",
    "symbol": "BRIA"
  },
  {
    "name": "Bridgford",
    "symbol": "BRID"
  },
  {
    "name": "FIS BRIGHT PORTFOLIOS FOCUSED EQUITY ETF",
    "symbol": "BRIF"
  },
  {
    "name": "Berkshire Hathaway",
    "symbol": "BRK.A"
  },
  {
    "name": "Berkshire Hathaway",
    "symbol": "BRK.B"
  },
  {
    "name": "YieldMax BRKB Option Income Strategy ETF",
    "symbol": "BRKC"
  },
  {
    "name": "Direxion Daily BRKB Bear 1X Shares",
    "symbol": "BRKD"
  },
  {
    "name": "Brookline",
    "symbol": "BRKL"
  },
  {
    "name": "Bruker",
    "symbol": "BRKR"
  },
  {
    "name": "Direxion Daily BRKB Bull 2X Shares",
    "symbol": "BRKU"
  },
  {
    "name": "Roundhill BRKB WeeklyPay ETF",
    "symbol": "BRKW"
  },
  {
    "name": "iShares Floating Rate Loan Active ETF",
    "symbol": "BRLN"
  },
  {
    "name": "BOREALIS FOODS INC",
    "symbol": "BRLS"
  },
  {
    "name": "BOREALIS FOODS INC",
    "symbol": "BRLSW"
  },
  {
    "name": "Brilliant Earth Group, Inc.",
    "symbol": "BRLT"
  },
  {
    "name": "Barnwell",
    "symbol": "BRN"
  },
  {
    "name": "BARINTHUS BIOTHERAPEUTICS PLC ADR EACH REPR 1 ORD SH SPON",
    "symbol": "BRNS"
  },
  {
    "name": "Burney U.S. Factor Rotation ETF",
    "symbol": "BRNY"
  },
  {
    "name": "Brown & Brown",
    "symbol": "BRO"
  },
  {
    "name": "Brooge Energy Limited C/Wts 22/12/2024(To Pur Com)",
    "symbol": "BROGW"
  },
  {
    "name": "Dutch Bros Inc.",
    "symbol": "BROS"
  },
  {
    "name": "CoinShares Valkyrie Bitcoin Fund",
    "symbol": "BRRR"
  },
  {
    "name": "Bruush Oral Care Inc.",
    "symbol": "BRSHU"
  },
  {
    "name": "Brightstar Lottery PLC",
    "symbol": "BRSL"
  },
  {
    "name": "BrightSpire Capital, Inc.",
    "symbol": "BRSP"
  },
  {
    "name": "brt apartments corp",
    "symbol": "BRT"
  },
  {
    "name": "Breathe BioMedical Inc.",
    "symbol": "BRTH"
  },
  {
    "name": "iShares Total Return Active ETF",
    "symbol": "BRTR"
  },
  {
    "name": "BioRestorative Therapies, Inc.",
    "symbol": "BRTX"
  },
  {
    "name": "Saba Capital Income & Opportunities Fund",
    "symbol": "BRW"
  },
  {
    "name": "Brixmor Property",
    "symbol": "BRX"
  },
  {
    "name": "Berry Petroleum Corp",
    "symbol": "BRY"
  },
  {
    "name": "Braze, Inc.",
    "symbol": "BRZE"
  },
  {
    "name": "Direxion Daily MSCI Brazil Bull 2X Shares",
    "symbol": "BRZU"
  },
  {
    "name": "BEST SPAC I Acquisition Corp",
    "symbol": "BSAAU"
  },
  {
    "name": "Banco Santander Chile",
    "symbol": "BSAC"
  },
  {
    "name": "Invesco BulletShares (R) 2021 USD Emerging Markets Debt ETF",
    "symbol": "BSAE"
  },
  {
    "name": "Bogota Financial Corp",
    "symbol": "BSBK"
  },
  {
    "name": "Banco Santander (Brasil) SA",
    "symbol": "BSBR"
  },
  {
    "name": "Guggenheim BulletShares 2021 Corporate Bond ETF",
    "symbol": "BSCL"
  },
  {
    "name": "Guggenheim BulletShares 2023 Corporate Bond ETF",
    "symbol": "BSCN"
  },
  {
    "name": "Invesco BulletShares 2024 Corporate Bond ETF",
    "symbol": "BSCO"
  },
  {
    "name": "Invesco BulletShares 2025 Corporate Bond ETF",
    "symbol": "BSCP"
  },
  {
    "name": "Invesco BulletShares 2026 Corporate Bond ETF",
    "symbol": "BSCQ"
  },
  {
    "name": "Invesco BulletShares 2027 Corporate Bond ETF",
    "symbol": "BSCR"
  },
  {
    "name": "Invesco BulletShares 2028 Corporate Bond ETF",
    "symbol": "BSCS"
  },
  {
    "name": "Invesco BulletShares 2029 Corporate Bond ETF",
    "symbol": "BSCT"
  },
  {
    "name": "Invesco BulletShares 2030 Corporate Bond ETF",
    "symbol": "BSCU"
  },
  {
    "name": "Invesco BulletShares 2031 Corporate Bond ETF",
    "symbol": "BSCV"
  },
  {
    "name": "Invesco Bulletshares 2032 Corporate Bond ETF",
    "symbol": "BSCW"
  },
  {
    "name": "Invesco BulletShares 2033 Corporate Bond ETF",
    "symbol": "BSCX"
  },
  {
    "name": "Invesco BulletShares 2034 Corporate Bond ETF",
    "symbol": "BSCY"
  },
  {
    "name": "Invesco BulletShares 2035 Corporate Bond ETF",
    "symbol": "BSCZ"
  },
  {
    "name": "Innovator U.S. Equity Buffer ETF - September",
    "symbol": "BSEP"
  },
  {
    "name": "Bassett Furniture",
    "symbol": "BSET"
  },
  {
    "name": "BioSig Technologies, Inc.",
    "symbol": "BSGM"
  },
  {
    "name": "Black Spade Acquisition II Co",
    "symbol": "BSII"
  },
  {
    "name": "Black Spade Acquisition II Co",
    "symbol": "BSIIU"
  },
  {
    "name": "BLACK SPADE ACQUISITION II CO C/WTS 19/08/2029 (TO PUR COM)",
    "symbol": "BSIIW"
  },
  {
    "name": "Guggenheim BulletShares 2021 High Yield Corporate Bond ETF",
    "symbol": "BSJL"
  },
  {
    "name": "Invesco BulletShares 2024 High Yield Corporate Bond ETF",
    "symbol": "BSJO"
  },
  {
    "name": "Invesco BulletShares 2025 High Yield Corporate Bond ETF",
    "symbol": "BSJP"
  },
  {
    "name": "Invesco BulletShares 2026 High Yield Corporate Bond ETF",
    "symbol": "BSJQ"
  },
  {
    "name": "Invesco BulletShares 2027 High Yield Corporate Bond ETF",
    "symbol": "BSJR"
  },
  {
    "name": "Invesco BulletShares 2028 High Yield Corporate Bond ETF",
    "symbol": "BSJS"
  },
  {
    "name": "Invesco BulletShares 2029 High Yield Corporate Bond ETF",
    "symbol": "BSJT"
  },
  {
    "name": "Invesco Bulletshares 2030 High Yield Corporate Bond ETF",
    "symbol": "BSJU"
  },
  {
    "name": "Invesco BulletShares 2031 High Yield Corporate Bond ETF",
    "symbol": "BSJV"
  },
  {
    "name": "Invesco BulletShares 2032 High Yield Corporate Bond ETF",
    "symbol": "BSJW"
  },
  {
    "name": "Invesco BulletShares 2033 High Yield Corporate Bond ETF",
    "symbol": "BSJX"
  },
  {
    "name": "BLACKSTONE SENIOR FLOATING RATE 2027 TERM FUND",
    "symbol": "BSL"
  },
  {
    "name": "BOLT PROJECTS HOLDINGS INC",
    "symbol": "BSLK"
  },
  {
    "name": "BOLT PROJECTS HOLDINGS INC C/WTS EXP 31/07/2026 (TO PUR COM)",
    "symbol": "BSLKW"
  },
  {
    "name": "Black Stone Minerals LP",
    "symbol": "BSM"
  },
  {
    "name": "BRANDES U.S. SMALL-MID CAP VALUE ETF",
    "symbol": "BSMC"
  },
  {
    "name": "Invesco BulletShares 2024 Municipal Bond ETF",
    "symbol": "BSMO"
  },
  {
    "name": "Invesco BulletShares 2025 Municipal Bond ETF",
    "symbol": "BSMP"
  },
  {
    "name": "Invesco BulletShares 2026 Municipal Bond ETF",
    "symbol": "BSMQ"
  },
  {
    "name": "Invesco BulletShares 2027 Municipal Bond ETF",
    "symbol": "BSMR"
  },
  {
    "name": "Invesco BulletShares 2028 Municipal Bond ETF",
    "symbol": "BSMS"
  },
  {
    "name": "Invesco BulletShares 2029 Municipal Bond ETF",
    "symbol": "BSMT"
  },
  {
    "name": "Invesco BulletShares 2030 Municipal Bond ETF",
    "symbol": "BSMU"
  },
  {
    "name": "Invesco BulletShares 2031 Municipal Bond ETF",
    "symbol": "BSMV"
  },
  {
    "name": "INVESCO BULLETSHARES 2032 MUNICIPAL BOND ETF",
    "symbol": "BSMW"
  },
  {
    "name": "Invesco Bulletshares 2034 Municipal Bond ETF",
    "symbol": "BSMY"
  },
  {
    "name": "BEACON SELECTIVE RISK ETF",
    "symbol": "BSR"
  },
  {
    "name": "Sierra",
    "symbol": "BSRR"
  },
  {
    "name": "Invesco BulletShares 2033 Municipal Bond ETF",
    "symbol": "BSSX"
  },
  {
    "name": "BlackRock Science and Technology Trust",
    "symbol": "BST"
  },
  {
    "name": "INNOVATOR BUFFER STEP-UP STRATEGY ETF",
    "symbol": "BSTP"
  },
  {
    "name": "BLACKROCK SCIENCE & TECH TERM TR",
    "symbol": "BSTZ"
  },
  {
    "name": "Vanguard Short-Term Bond ETF",
    "symbol": "BSV"
  },
  {
    "name": "Bank7 Corp.",
    "symbol": "BSVN"
  },
  {
    "name": "EA BRIDGEWAY OMNI SMALL-CAP VALUE ETF",
    "symbol": "BSVO"
  },
  {
    "name": "Boston Scientific",
    "symbol": "BSX"
  },
  {
    "name": "Bentley Systems, Inc.",
    "symbol": "BSY"
  },
  {
    "name": "BlackRock Long-Term Municipal Advantage Trust",
    "symbol": "BTA"
  },
  {
    "name": "Bioxcel Therapeutics Inc.",
    "symbol": "BTAI"
  },
  {
    "name": "AGF U.S. MARKET NEUTRAL ANTI-BETA FUND",
    "symbol": "BTAL"
  },
  {
    "name": "BT BRANDS INC.",
    "symbol": "BTBD"
  },
  {
    "name": "BT Brands Equity Warrant Exp 12th Nov 2026 Warrant",
    "symbol": "BTBDW"
  },
  {
    "name": "Bit Digital, Inc.",
    "symbol": "BTBT"
  },
  {
    "name": "Grayscale Bitcoin Mini Trust ETF",
    "symbol": "BTC"
  },
  {
    "name": "Grayscale Bitcoin Covered Call ETF",
    "symbol": "BTCC"
  },
  {
    "name": "NEOS Bitcoin High Income ETF",
    "symbol": "BTCI"
  },
  {
    "name": "T-Rex 2X Long Bitcoin Daily Target ETF",
    "symbol": "BTCL"
  },
  {
    "name": "BIT Mining",
    "symbol": "BTCM"
  },
  {
    "name": "Invesco Galaxy Bitcoin ETF",
    "symbol": "BTCO"
  },
  {
    "name": "BTCS Inc.",
    "symbol": "BTCS"
  },
  {
    "name": "BTC Digital",
    "symbol": "BTCT"
  },
  {
    "name": "BTC DIGITAL LTD C/WTS 31/03/2025(TO PUR COM)",
    "symbol": "BTCTW"
  },
  {
    "name": "WisdomTree Bitcoin Fund",
    "symbol": "BTCW"
  },
  {
    "name": "T-Rex 2X Inverse Bitcoin Daily Target ETF",
    "symbol": "BTCZ"
  },
  {
    "name": "Bitdeer Technologies Group",
    "symbol": "BTDR"
  },
  {
    "name": "Baytex Energy Corp.",
    "symbol": "BTE"
  },
  {
    "name": "Principal Healthcare Innovators ETF",
    "symbol": "BTEC"
  },
  {
    "name": "Valkyrie Bitcoin Strategy ETF",
    "symbol": "BTF"
  },
  {
    "name": "CoinShares Valkyrie Bitcoin Futures Leveraged Strategy ETF",
    "symbol": "BTFX"
  },
  {
    "name": "B2Gold",
    "symbol": "BTG"
  },
  {
    "name": "STKD Bitcoin & Gold ETF",
    "symbol": "BTGD"
  },
  {
    "name": "British American Tobacco PLC",
    "symbol": "BTI"
  },
  {
    "name": "Bitcoin Depot Inc.",
    "symbol": "BTM"
  },
  {
    "name": "Biote Corp.",
    "symbol": "BTMD"
  },
  {
    "name": "Bitcoin Depot Inc. Warrant",
    "symbol": "BTMWW"
  },
  {
    "name": "John Hancock Financial Opportunities Fund",
    "symbol": "BTO"
  },
  {
    "name": "Armlogi Holding Corp.",
    "symbol": "BTOC"
  },
  {
    "name": "Bit Origin",
    "symbol": "BTOG"
  },
  {
    "name": "Bitwise Trendwise BTC/ETH and Treasuries Rotation Strategy ETF",
    "symbol": "BTOP"
  },
  {
    "name": "BEACON TACTICAL RISK ETF",
    "symbol": "BTR"
  },
  {
    "name": "Global X Bitcoin Trend Strategy ETF",
    "symbol": "BTRN"
  },
  {
    "name": "BrightSpring Health Services Inc.",
    "symbol": "BTSG"
  },
  {
    "name": "BrightSpring Health Services Inc",
    "symbol": "BTSGU"
  },
  {
    "name": "BlackRock Municipal 2030 Target Term",
    "symbol": "BTT"
  },
  {
    "name": "Peabody Energy Corp",
    "symbol": "BTU"
  },
  {
    "name": "BlackRock Technology and Private Equity Term Trust",
    "symbol": "BTX"
  },
  {
    "name": "BlackRock Credit Allocation Income Trust",
    "symbol": "BTZ"
  },
  {
    "name": "Simplify Treasury Option Income ETF",
    "symbol": "BUCK"
  },
  {
    "name": "Anheuser-Busch Inbev SA",
    "symbol": "BUD"
  },
  {
    "name": "Innovator Laddered Allocation Buffer ETF",
    "symbol": "BUFB"
  },
  {
    "name": "AB CONSERVATIVE BUFFER ETF",
    "symbol": "BUFC"
  },
  {
    "name": "FT Vest Laddered Deep Buffer ETF",
    "symbol": "BUFD"
  },
  {
    "name": "Innovator Laddered Allocation Power Buffer ETF",
    "symbol": "BUFF"
  },
  {
    "name": "FT Vest Buffered Allocation Growth ETF",
    "symbol": "BUFG"
  },
  {
    "name": "FT Vest Laddered Max Buffer ETF",
    "symbol": "BUFH"
  },
  {
    "name": "AB INTERNATIONAL BUFFER ETF",
    "symbol": "BUFI"
  },
  {
    "name": "AB MODERATE BUFFER ETF",
    "symbol": "BUFM"
  },
  {
    "name": "PGIM Laddered S&P 500 Buffer 12 ETF",
    "symbol": "BUFP"
  },
  {
    "name": "FT Vest Laddered Nasdaq Buffer ETF",
    "symbol": "BUFQ"
  },
  {
    "name": "FT Vest Laddered Buffer ETF",
    "symbol": "BUFR"
  },
  {
    "name": "FT Vest Laddered Small Cap Moderate Buffer ETF",
    "symbol": "BUFS"
  },
  {
    "name": "FT Vest Buffered Allocation Defensive ETF",
    "symbol": "BUFT"
  },
  {
    "name": "FT Vest Laddered Enhance & Moderate Buffer ETF",
    "symbol": "BUFX"
  },
  {
    "name": "FT Vest Laddered International Moderate Buffer ETF",
    "symbol": "BUFY"
  },
  {
    "name": "FT Vest Laddered Moderate Buffer ETF",
    "symbol": "BUFZ"
  },
  {
    "name": "Global X Cybersecurity ETF",
    "symbol": "BUG"
  },
  {
    "name": "BlackRock Utility & Infrastructure Trust",
    "symbol": "BUI"
  },
  {
    "name": "BUKIT JALIL GLOBAL ACQUISITION 1 LT COM USD0.0001(SUB/RIGHTS 12/30/2024)",
    "symbol": "BUJAR"
  },
  {
    "name": "Bukit Jalil Global Acquisition 1 Ltd.",
    "symbol": "BUJAU"
  },
  {
    "name": "BUKIT JALIL GLOBAL ACQUISITION 1 LT C/WTS 02/05/2029(TO PUR COM)",
    "symbol": "BUJAW"
  },
  {
    "name": "Pacer US Cash Cows Growth ETF",
    "symbol": "BUL"
  },
  {
    "name": "Pacer BlueStar Engineering the Future ETF",
    "symbol": "BULD"
  },
  {
    "name": "Webull Corp",
    "symbol": "BULL"
  },
  {
    "name": "WEBULL CORPORATION C/WTS 10/04/2030(TO PUR COM)",
    "symbol": "BULLW"
  },
  {
    "name": "MicroSectors FANG & Innovation 3X Leveraged ETN",
    "symbol": "BULZ"
  },
  {
    "name": "Burford Capital Ltd.",
    "symbol": "BUR"
  },
  {
    "name": "Burlington",
    "symbol": "BURL"
  },
  {
    "name": "Nuburu, Inc.",
    "symbol": "BURU"
  },
  {
    "name": "BRANDES U.S. VALUE ETF",
    "symbol": "BUSA"
  },
  {
    "name": "First Busey",
    "symbol": "BUSE"
  },
  {
    "name": "FIRST BUSEY CORP DEP SHS REPSTG 1/40TH INT NON CUM PE",
    "symbol": "BUSEP"
  },
  {
    "name": "BUUU Group Limited",
    "symbol": "BUUU"
  },
  {
    "name": "STRIVE ENHANCED INCOME SHORT MATURITY ETF",
    "symbol": "BUXX"
  },
  {
    "name": "KraneShares Man Buyout Beta Index ETF",
    "symbol": "BUYO"
  },
  {
    "name": "Main Buywrite ETF",
    "symbol": "BUYW"
  },
  {
    "name": "Franklin Disruptive Commerce ETF",
    "symbol": "BUYZ"
  },
  {
    "name": "VanEck Social Sentiment ETF",
    "symbol": "BUZZ"
  },
  {
    "name": "Brightview Holdings Inc.",
    "symbol": "BV"
  },
  {
    "name": "Bluemonte Large Cap Value ETF",
    "symbol": "BVAL"
  },
  {
    "name": "BV Financial Inc",
    "symbol": "BVFL"
  },
  {
    "name": "Bluegreen Vacations Holding Corporation",
    "symbol": "BVH"
  },
  {
    "name": "Buenaventura Mining",
    "symbol": "BVN"
  },
  {
    "name": "Bioventus Inc.",
    "symbol": "BVS"
  },
  {
    "name": "Babcock & Wilcox Enterprises",
    "symbol": "BW"
  },
  {
    "name": "BorgWarner",
    "symbol": "BWA"
  },
  {
    "name": "Blue World Acquisition Corp Warrant",
    "symbol": "BWAQR"
  },
  {
    "name": "Blue World Acquisition Corp Warrant",
    "symbol": "BWAQW"
  },
  {
    "name": "Brainsway Ltd.",
    "symbol": "BWAY"
  },
  {
    "name": "Bridgewater Bancshares",
    "symbol": "BWB"
  },
  {
    "name": "Bridgewater Bancshares",
    "symbol": "BWBBP"
  },
  {
    "name": "BITWISE WEB3 ETF",
    "symbol": "BWEB"
  },
  {
    "name": "Broadwind",
    "symbol": "BWEN"
  },
  {
    "name": "BREAKWAVE TANKER SHIPPING ETF",
    "symbol": "BWET"
  },
  {
    "name": "Bankwell",
    "symbol": "BWFG"
  },
  {
    "name": "Legg Mason BW Global Income Opportunities Fund",
    "symbol": "BWG"
  },
  {
    "name": "Baldwin Insurance Group",
    "symbol": "BWIN"
  },
  {
    "name": "BW LPG LTD",
    "symbol": "BWLP"
  },
  {
    "name": "Bowman Consulting Group Ltd.",
    "symbol": "BWMN"
  },
  {
    "name": "Betterware",
    "symbol": "BWMX"
  },
  {
    "name": "Babcock & Wilcox Enterprises Inc",
    "symbol": "BWNB"
  },
  {
    "name": "Babcock & Wilcox Enterprises Inc",
    "symbol": "BWSN"
  },
  {
    "name": "Brendan Wood TopGun ETF",
    "symbol": "BWTG"
  },
  {
    "name": "SPDR Bloomberg International Treasury Bond ETF",
    "symbol": "BWX"
  },
  {
    "name": "BWX Technologies Inc",
    "symbol": "BWXT"
  },
  {
    "name": "SPDR Bloomberg Short Term International Treasury Bond ETF",
    "symbol": "BWZ"
  },
  {
    "name": "Blackstone Group LP",
    "symbol": "BX"
  },
  {
    "name": "BlueLinx",
    "symbol": "BXC"
  },
  {
    "name": "Blackstone Mortgage",
    "symbol": "BXMT"
  },
  {
    "name": "Nuveen S&P 500 Buy-Write Income Fund",
    "symbol": "BXMX"
  },
  {
    "name": "BXP Inc",
    "symbol": "BXP"
  },
  {
    "name": "Blackstone Secured Lending Fund",
    "symbol": "BXSL"
  },
  {
    "name": "Byline Bancorp Inc.",
    "symbol": "BY"
  },
  {
    "name": "Boyd Gaming",
    "symbol": "BYD"
  },
  {
    "name": "Broadway",
    "symbol": "BYFC"
  },
  {
    "name": "iShares Yield Optimized Bond ETF",
    "symbol": "BYLD"
  },
  {
    "name": "BlackRock Municipal Income Quality Trust",
    "symbol": "BYM"
  },
  {
    "name": "Beyond Meat, Inc.",
    "symbol": "BYND"
  },
  {
    "name": "SoFi Be Your Own Boss ETF",
    "symbol": "BYOB"
  },
  {
    "name": "BEYOND",
    "symbol": "BYON"
  },
  {
    "name": "Principal Real Estate Active Opportunities ETF",
    "symbol": "BYRE"
  },
  {
    "name": "Byrna Technologies Inc.",
    "symbol": "BYRN"
  },
  {
    "name": "Beyondspring Inc",
    "symbol": "BYSI"
  },
  {
    "name": "BAIYU Holdings, Inc.",
    "symbol": "BYU"
  },
  {
    "name": "Kanzhun Limited",
    "symbol": "BZ"
  },
  {
    "name": "BLAIZE HOLDINGS INC",
    "symbol": "BZAI"
  },
  {
    "name": "BLAIZE HOLDINGS INC C/WTS 08/01/2030 (TO PUR COM)",
    "symbol": "BZAIW"
  },
  {
    "name": "Buzzfeed",
    "symbol": "BZFD"
  },
  {
    "name": "Buzzfeed Warrant",
    "symbol": "BZFDW"
  },
  {
    "name": "Beazer Homes USA",
    "symbol": "BZH"
  },
  {
    "name": "ProShares UltraShort MSCI Brazil Capped",
    "symbol": "BZQ"
  },
  {
    "name": "Baozun",
    "symbol": "BZUN"
  },
  {
    "name": "Citigroup",
    "symbol": "C"
  },
  {
    "name": "Citigroup Capital XIII BOND",
    "symbol": "C-N"
  },
  {
    "name": "Xtrackers California Municipal Bond ETF",
    "symbol": "CA"
  },
  {
    "name": "FIRST TRUST COMMERCIAL MORTGAGE OPPORTUNITIES ETF",
    "symbol": "CAAA"
  },
  {
    "name": "Corporacion America Airports S.A.",
    "symbol": "CAAP"
  },
  {
    "name": "china automotive systems",
    "symbol": "CAAS"
  },
  {
    "name": "Cabaletta Bio",
    "symbol": "CABA"
  },
  {
    "name": "Cable One",
    "symbol": "CABO"
  },
  {
    "name": "Caring Brands, Inc.",
    "symbol": "CABR"
  },
  {
    "name": "Camden National",
    "symbol": "CAC"
  },
  {
    "name": "Credit Acceptance",
    "symbol": "CACC"
  },
  {
    "name": "ClearBridge All Cap Growth ESG ETF",
    "symbol": "CACG"
  },
  {
    "name": "CACI International Inc",
    "symbol": "CACI"
  },
  {
    "name": "Cadence Bank",
    "symbol": "CADE"
  },
  {
    "name": "Candel Therapeutics, Inc.",
    "symbol": "CADL"
  },
  {
    "name": "Cae Inc",
    "symbol": "CAE"
  },
  {
    "name": "Cantor Equity Partners III, Inc. (Stock-Only SPAC)",
    "symbol": "CAEP"
  },
  {
    "name": "The Morgan Stanley China A Share Fund",
    "symbol": "CAF"
  },
  {
    "name": "PACER US SMALL CAP CASH COWS GROWTH LEADERS ETF",
    "symbol": "CAFG"
  },
  {
    "name": "Congress Intermediate Bond ETF",
    "symbol": "CAFX"
  },
  {
    "name": "ConAgra",
    "symbol": "CAG"
  },
  {
    "name": "Cardinal Health",
    "symbol": "CAH"
  },
  {
    "name": "CA Healthcare Acquisition Corp",
    "symbol": "CAHCU"
  },
  {
    "name": "Caris Life Sciences, Inc.",
    "symbol": "CAI"
  },
  {
    "name": "Calamos Autocallable Income ETF",
    "symbol": "CAIE"
  },
  {
    "name": "Cheesecake Factory",
    "symbol": "CAKE"
  },
  {
    "name": "CALERES INC",
    "symbol": "CAL"
  },
  {
    "name": "California BanCorp",
    "symbol": "CALB"
  },
  {
    "name": "CALCIMEDICA",
    "symbol": "CALC"
  },
  {
    "name": "Pacer US Small Cap Cash Cows ETF",
    "symbol": "CALF"
  },
  {
    "name": "iShares Short-Term California Muni Active ETF",
    "symbol": "CALI"
  },
  {
    "name": "Cal-Maine",
    "symbol": "CALM"
  },
  {
    "name": "Calliditas Therapeutics AB",
    "symbol": "CALT"
  },
  {
    "name": "Calix",
    "symbol": "CALX"
  },
  {
    "name": "CONGRESS LARGE CAP GROWTH ETF",
    "symbol": "CAML"
  },
  {
    "name": "Camp4 Therapeutics Corp.",
    "symbol": "CAMP"
  },
  {
    "name": "Camtek",
    "symbol": "CAMT"
  },
  {
    "name": "Cambiar Aggressive Value ETF",
    "symbol": "CAMX"
  },
  {
    "name": "Canaan Inc.",
    "symbol": "CAN"
  },
  {
    "name": "TEMA ONCOLOGY ETF",
    "symbol": "CANC"
  },
  {
    "name": "Teucrium Sugar Fund",
    "symbol": "CANE"
  },
  {
    "name": "Can Fite Biofarma",
    "symbol": "CANF"
  },
  {
    "name": "Cango Inc.",
    "symbol": "CANG"
  },
  {
    "name": "Calamos Nasdaq Equity & Income ETF",
    "symbol": "CANQ"
  },
  {
    "name": "ALPHA ARCHITECT TAIL RISK ETF",
    "symbol": "CAOS"
  },
  {
    "name": "HighCape Capital Acquisition",
    "symbol": "CAPAU"
  },
  {
    "name": "Shiller CAPE U.S. Equities ETF",
    "symbol": "CAPE"
  },
  {
    "name": "CrossAmerica Partners LP",
    "symbol": "CAPL"
  },
  {
    "name": "Cayson Acquisition Corp",
    "symbol": "CAPN"
  },
  {
    "name": "Cayson Acquisition Corp",
    "symbol": "CAPNR"
  },
  {
    "name": "Cayson Acquisition Corp.",
    "symbol": "CAPNU"
  },
  {
    "name": "Capricor Therapeutics",
    "symbol": "CAPR"
  },
  {
    "name": "Capstone Therapeutics Corp",
    "symbol": "CAPS"
  },
  {
    "name": "Captivision",
    "symbol": "CAPT"
  },
  {
    "name": "JAGUAR GLOBAL GROWTH CORPORATION I C/WTS 23/11/2026 (TO PUR COM)",
    "symbol": "CAPTW"
  },
  {
    "name": "Avis Budget",
    "symbol": "CAR"
  },
  {
    "name": "Cara Therapeutics",
    "symbol": "CARA"
  },
  {
    "name": "MAX Auto Industry -3X Inverse Leveraged ETN",
    "symbol": "CARD"
  },
  {
    "name": "Carter Bank & Trust",
    "symbol": "CARE"
  },
  {
    "name": "Cargurus Inc.",
    "symbol": "CARG"
  },
  {
    "name": "Car House Holding",
    "symbol": "CARH"
  },
  {
    "name": "CASTLEARK LARGE GROWTH ETF",
    "symbol": "CARK"
  },
  {
    "name": "Carlsmed, Inc.",
    "symbol": "CARL"
  },
  {
    "name": "Carisma Therapeutics",
    "symbol": "CARM"
  },
  {
    "name": "Carrier Global Corporation",
    "symbol": "CARR"
  },
  {
    "name": "Cars.com Inc.",
    "symbol": "CARS"
  },
  {
    "name": "Instacart, Inc. (Maplebear Inc.)",
    "symbol": "CART"
  },
  {
    "name": "MAX Auto Industry 3X Leveraged ETN",
    "symbol": "CARU"
  },
  {
    "name": "Carver",
    "symbol": "CARV"
  },
  {
    "name": "ANGEL OAK INCOME ETF",
    "symbol": "CARY"
  },
  {
    "name": "First Trust S-Network Future Vehicles & Technology ETF",
    "symbol": "CARZ"
  },
  {
    "name": "SIMPLIFY CHINA A SHARES PLUS INCOME ETF",
    "symbol": "CAS"
  },
  {
    "name": "Pathward Financial",
    "symbol": "CASH"
  },
  {
    "name": "CASI Pharmaceuticals",
    "symbol": "CASI"
  },
  {
    "name": "Heritage Distilling Holding Company, Inc",
    "symbol": "CASK"
  },
  {
    "name": "Cass Information",
    "symbol": "CASS"
  },
  {
    "name": "Casey's General",
    "symbol": "CASY"
  },
  {
    "name": "Caterpillar",
    "symbol": "CAT"
  },
  {
    "name": "American Century California Municipal Bond ETF",
    "symbol": "CATF"
  },
  {
    "name": "Global X S&P 500 Catholic Values ETF",
    "symbol": "CATH"
  },
  {
    "name": "Cato",
    "symbol": "CATO"
  },
  {
    "name": "Perspective Therapeutics",
    "symbol": "CATX"
  },
  {
    "name": "Cathay General",
    "symbol": "CATY"
  },
  {
    "name": "CAVA Group Inc.",
    "symbol": "CAVA"
  },
  {
    "name": "Chubb",
    "symbol": "CB"
  },
  {
    "name": "Colony Bankcorp",
    "symbol": "CBAN"
  },
  {
    "name": "CBAK Energy Technology, Inc.",
    "symbol": "CBAT"
  },
  {
    "name": "CB Financial Services Inc",
    "symbol": "CBFV"
  },
  {
    "name": "Crescent Biopharma Inc",
    "symbol": "CBIO"
  },
  {
    "name": "CBL & Associates Properties, Inc.",
    "symbol": "CBL"
  },
  {
    "name": "Ceribell",
    "symbol": "CBLL"
  },
  {
    "name": "Clough Hedged Equity ETF",
    "symbol": "CBLS"
  },
  {
    "name": "Chain Bridge Bancorp",
    "symbol": "CBNA"
  },
  {
    "name": "Capital Bancorp Inc",
    "symbol": "CBNK"
  },
  {
    "name": "Calamos Bitcoin Structured Alt Protection ETF - April",
    "symbol": "CBOA"
  },
  {
    "name": "Cboe Global Markets, Inc",
    "symbol": "CBOE"
  },
  {
    "name": "Calamos Bitcoin Structured Alt Protection ETF - January",
    "symbol": "CBOJ"
  },
  {
    "name": "VanEck China Bond ETF",
    "symbol": "CBON"
  },
  {
    "name": "Calamos Bitcoin Structured Alt Protection ETF - July",
    "symbol": "CBOY"
  },
  {
    "name": "China Biologic",
    "symbol": "CBPO"
  },
  {
    "name": "CBRE Group Inc",
    "symbol": "CBRE"
  },
  {
    "name": "Cracker Barrel Old Country Store",
    "symbol": "CBRL"
  },
  {
    "name": "Clough Select Equity ETF",
    "symbol": "CBSE"
  },
  {
    "name": "Commerce Bancshares",
    "symbol": "CBSH"
  },
  {
    "name": "Cabot",
    "symbol": "CBT"
  },
  {
    "name": "Calamos Bitcoin 80 Series Structured Alt Protection ETF - April",
    "symbol": "CBTA"
  },
  {
    "name": "CALAMOS BITCOIN 80 SERIES STRUCTURED ALT PROTECTION ETF - JANUARY",
    "symbol": "CBTJ"
  },
  {
    "name": "Calamos Bitcoin 80 Series Structured Alt Protection ETF - July",
    "symbol": "CBTY"
  },
  {
    "name": "Community Bank",
    "symbol": "CBU"
  },
  {
    "name": "Cibus Global Ltd.",
    "symbol": "CBUS"
  },
  {
    "name": "Calamos Bitcoin 90 Series Structured Alt Protection ETF - April",
    "symbol": "CBXA"
  },
  {
    "name": "CALAMOS BITCOIN 90 SERIES STRUCTURED ALT PROTECTION ETF - JANUARY",
    "symbol": "CBXJ"
  },
  {
    "name": "Calamos Bitcoin 90 Series Structured Alt Protection ETF - July",
    "symbol": "CBXY"
  },
  {
    "name": "CBIZ Inc",
    "symbol": "CBZ"
  },
  {
    "name": "Chemours",
    "symbol": "CC"
  },
  {
    "name": "CITIC Capital Acquisition Units",
    "symbol": "CCAC.U"
  },
  {
    "name": "Crescent Capital BDC Inc",
    "symbol": "CCAP"
  },
  {
    "name": "Coastal Financial Corp",
    "symbol": "CCB"
  },
  {
    "name": "Capital City Bank",
    "symbol": "CCBG"
  },
  {
    "name": "C4 Therapeutics, Inc.",
    "symbol": "CCCC"
  },
  {
    "name": "Columbus Circle Capital Corp I",
    "symbol": "CCCM"
  },
  {
    "name": "Columbus Circle Capital Corp. I",
    "symbol": "CCCMU"
  },
  {
    "name": "COLUMBUS CIRCLE CAP CORP I C/WTS 16/05/2030(TO PUR COM)",
    "symbol": "CCCMW"
  },
  {
    "name": "CCC Intelligent Solutions Holdings Inc.",
    "symbol": "CCCS"
  },
  {
    "name": "Churchill Capital Corp X",
    "symbol": "CCCX"
  },
  {
    "name": "Churchill Capital Corp. X/Cayman",
    "symbol": "CCCXU"
  },
  {
    "name": "CHURCHILL CAPITAL CORP X C/WTS 14/05/2030(TO PUR COM)",
    "symbol": "CCCXW"
  },
  {
    "name": "Calamos Dynamic Convertible and Income Fund",
    "symbol": "CCD"
  },
  {
    "name": "Capital Clean Energy Carriers Corp.",
    "symbol": "CCEC"
  },
  {
    "name": "CALAMOS CEF INCOME & ARBITRAGE ETF",
    "symbol": "CCEF"
  },
  {
    "name": "CRYO-CELL International, Inc.",
    "symbol": "CCEL"
  },
  {
    "name": "Coca-Cola Europacific",
    "symbol": "CCEP"
  },
  {
    "name": "Chase",
    "symbol": "CCF"
  },
  {
    "name": "Concourse Capital Focused Equity ETF",
    "symbol": "CCFE"
  },
  {
    "name": "Cheche Group Inc",
    "symbol": "CCG"
  },
  {
    "name": "CHECHE GROUP INC C/WTS 01/10/2030(TO PUR COM)",
    "symbol": "CCGWW"
  },
  {
    "name": "Crown Castle",
    "symbol": "CCI"
  },
  {
    "name": "Carlyle Credit Income Fund",
    "symbol": "CCIA"
  },
  {
    "name": "CARLYLE CREDIT INCOME FUND PREF SER A",
    "symbol": "CCIA.PRA"
  },
  {
    "name": "CARLYLE CREDIT INCOME FUND",
    "symbol": "CCIF"
  },
  {
    "name": "Cohen Circle Acquisition Corp. II",
    "symbol": "CCIIU"
  },
  {
    "name": "Cohen Circle Acquisition Corp I",
    "symbol": "CCIR"
  },
  {
    "name": "Cohen Circle Acquisition I (FTAC Artemis Acquisition)",
    "symbol": "CCIRU"
  },
  {
    "name": "COHEN CIRCLE ACQUISITION CORP I C/WTS 07/10/2029 (TO PUR COM)",
    "symbol": "CCIRW"
  },
  {
    "name": "Churchill Capital Corp IX",
    "symbol": "CCIX"
  },
  {
    "name": "Churchill Capital Corp. IX/Cayman",
    "symbol": "CCIXU"
  },
  {
    "name": "CHURCHILL CAP CORP IX C/WTS 31/03/2031 (TO PUR COM)",
    "symbol": "CCIXW"
  },
  {
    "name": "Cameco",
    "symbol": "CCJ"
  },
  {
    "name": "Crown",
    "symbol": "CCK"
  },
  {
    "name": "Carnival",
    "symbol": "CCL"
  },
  {
    "name": "CareCloud",
    "symbol": "CCLD"
  },
  {
    "name": "CARECLOUD INC 8.75% CUM RED PERP PFD SER B",
    "symbol": "CCLDO"
  },
  {
    "name": "CARECLOUD INC 11% CUM RED PERP PRF SER A",
    "symbol": "CCLDP"
  },
  {
    "name": "CSI Compressco LP",
    "symbol": "CCLP"
  },
  {
    "name": "Concord Medical",
    "symbol": "CCM"
  },
  {
    "name": "CCM GLOBAL EQUITY ETF",
    "symbol": "CCMG"
  },
  {
    "name": "CNB Financial Corp",
    "symbol": "CCNE"
  },
  {
    "name": "CNB Financial Corp 7.125% Series A",
    "symbol": "CCNEP"
  },
  {
    "name": "CORECOMMODITY NATURAL RESOURCES ETF",
    "symbol": "CCNR"
  },
  {
    "name": "Clear Channel Outdoor Holdings Inc",
    "symbol": "CCO"
  },
  {
    "name": "Cogent",
    "symbol": "CCOI"
  },
  {
    "name": "Core Alternative ETF",
    "symbol": "CCOR"
  },
  {
    "name": "CoreCard",
    "symbol": "CCRD"
  },
  {
    "name": "Cross Country Healthcare",
    "symbol": "CCRN"
  },
  {
    "name": "iShares Commodity Curve Carry Strategy ETF",
    "symbol": "CCRV"
  },
  {
    "name": "Century Communities",
    "symbol": "CCS"
  },
  {
    "name": "Short Duration Green Bond ETF",
    "symbol": "CCSB"
  },
  {
    "name": "Consensus Cloud Solutions Inc",
    "symbol": "CCSI"
  },
  {
    "name": "Carbon Collective Climate Solutions U.S. Equity ETF",
    "symbol": "CCSO"
  },
  {
    "name": "CCSC Technology International Holdings Ltd.",
    "symbol": "CCTG"
  },
  {
    "name": "Cactus Acquisition 1 Equity Warrant Exp 17th Aug 2028 Warrant",
    "symbol": "CCTSW"
  },
  {
    "name": "United Breweries",
    "symbol": "CCU"
  },
  {
    "name": "ChemoCentryx",
    "symbol": "CCXI"
  },
  {
    "name": "Comcast Holdings Corp",
    "symbol": "CCZ"
  },
  {
    "name": "Chindata Group Holdings Ltd",
    "symbol": "CD"
  },
  {
    "name": "Compass Digital Acquisition Corp Warrant",
    "symbol": "CDAQW"
  },
  {
    "name": "VictoryShares US EQ Income Enhanced Volatility Wtd ETF",
    "symbol": "CDC"
  },
  {
    "name": "Coeur Mining",
    "symbol": "CDE"
  },
  {
    "name": "CALVERT US LARGE-CAP DIVERSITY, EQUITY AND INCLUSION INDEX ETF",
    "symbol": "CDEI"
  },
  {
    "name": "CardieX Limited",
    "symbol": "CDEX"
  },
  {
    "name": "CARDIO DIAGNOSTICS HOLDINGS INC",
    "symbol": "CDIO"
  },
  {
    "name": "CARDIO DIAGNOSTICS HOLDINGS INC C/WTS (01/12/2026) TO PUR COM",
    "symbol": "CDIOW"
  },
  {
    "name": "VictoryShares US Large Cap High Div Volatility Wtd ETF",
    "symbol": "CDL"
  },
  {
    "name": "Cadeler AS",
    "symbol": "CDLR"
  },
  {
    "name": "Cardlytics Inc.",
    "symbol": "CDLX"
  },
  {
    "name": "Avid Bioservices, Inc. 10.50% Series E Convertible Preferred",
    "symbol": "CDMOP"
  },
  {
    "name": "CareDx",
    "symbol": "CDNA"
  },
  {
    "name": "Cadence Design",
    "symbol": "CDNS"
  },
  {
    "name": "Corporate Office Properties Trust",
    "symbol": "CDP"
  },
  {
    "name": "Cedar",
    "symbol": "CDR"
  },
  {
    "name": "Cadre Holdings, Inc.",
    "symbol": "CDRE"
  },
  {
    "name": "Codere Online Luxembourg",
    "symbol": "CDRO"
  },
  {
    "name": "Codere Online Luxembourg WTS",
    "symbol": "CDROW"
  },
  {
    "name": "Conduit Pharmaceuticals Inc.",
    "symbol": "CDT"
  },
  {
    "name": "CDT Environmental Technology Investment",
    "symbol": "CDTG"
  },
  {
    "name": "Conduit Pharmaceuticals Inc.",
    "symbol": "CDTTW"
  },
  {
    "name": "Cidara Therapeutics",
    "symbol": "CDTX"
  },
  {
    "name": "CDW Corp",
    "symbol": "CDW"
  },
  {
    "name": "SIMPLIFY HIGH YIELD PLUS CREDIT HEDGE ETF",
    "symbol": "CDX"
  },
  {
    "name": "Codexis",
    "symbol": "CDXS"
  },
  {
    "name": "Cadiz",
    "symbol": "CDZI"
  },
  {
    "name": "Cadiz Inc",
    "symbol": "CDZIP"
  },
  {
    "name": "Celanese",
    "symbol": "CE"
  },
  {
    "name": "CEA INDUSTRIES INC C/WTS 11/02/2027 (TO PUR COM)",
    "symbol": "CEADW"
  },
  {
    "name": "CECO Environmental",
    "symbol": "CECO"
  },
  {
    "name": "Central Europe Russia and Turkey Fund Inc.",
    "symbol": "CEE"
  },
  {
    "name": "Sprott Physical Gold & Silver Trust",
    "symbol": "CEF"
  },
  {
    "name": "Global X S&P Catholic Values Developed ex-U.S. ETF",
    "symbol": "CEFA"
  },
  {
    "name": "ETRACS Monthly Pay 1.5X Leveraged Closed-End Fund Index ETN",
    "symbol": "CEFD"
  },
  {
    "name": "Saba Closed-End Funds ETF",
    "symbol": "CEFS"
  },
  {
    "name": "Constellation Energy Corp",
    "symbol": "CEG"
  },
  {
    "name": "Tradr 2X Long CEG Daily ETF",
    "symbol": "CEGX"
  },
  {
    "name": "Celcuity Inc",
    "symbol": "CELC"
  },
  {
    "name": "Celgene Corporation Contingent Value Rights",
    "symbol": "CELG.RT"
  },
  {
    "name": "Celsius Holdings, Inc.",
    "symbol": "CELH"
  },
  {
    "name": "NASDAQ Clean Edge Green Energy (CELS)",
    "symbol": "CELS"
  },
  {
    "name": "Celularity Inc.",
    "symbol": "CELU"
  },
  {
    "name": "Celularity Inc. Warrant",
    "symbol": "CELUW"
  },
  {
    "name": "Creative Medical Technology Holdings, Inc.",
    "symbol": "CELZ"
  },
  {
    "name": "iShares J.P. Morgan EM Corporate Bond ETF",
    "symbol": "CEMB"
  },
  {
    "name": "Cenntro Electric Group Limited",
    "symbol": "CENN"
  },
  {
    "name": "Central Garden & Pet",
    "symbol": "CENT"
  },
  {
    "name": "Central Garden & Pet",
    "symbol": "CENTA"
  },
  {
    "name": "Century Aluminum",
    "symbol": "CENX"
  },
  {
    "name": "Cantor Equity Partners Inc",
    "symbol": "CEP"
  },
  {
    "name": "REX CRYPTO EQUITY PREMIUM INCOME ETF",
    "symbol": "CEPI"
  },
  {
    "name": "Cantor Equity Partners I Inc",
    "symbol": "CEPO"
  },
  {
    "name": "Cantor Equity Partners II (Stock-Only SPAC)",
    "symbol": "CEPT"
  },
  {
    "name": "Central Puerto S.A.",
    "symbol": "CEPU"
  },
  {
    "name": "CERo Therapeutics Holdings, Inc.",
    "symbol": "CERO"
  },
  {
    "name": "CERo Therapeutics Holdings, Inc.",
    "symbol": "CEROW"
  },
  {
    "name": "Cerus",
    "symbol": "CERS"
  },
  {
    "name": "Certara, Inc.",
    "symbol": "CERT"
  },
  {
    "name": "Spdr Bloomberg Enhanced Roll Yield Commodity Strategy NO K-1 Etf",
    "symbol": "CERY"
  },
  {
    "name": "Central Securities Corporation",
    "symbol": "CET"
  },
  {
    "name": "21Shares Core Ethereum ETF",
    "symbol": "CETH"
  },
  {
    "name": "Cetus Capital Acquisition Corp",
    "symbol": "CETUR"
  },
  {
    "name": "Cemtrex",
    "symbol": "CETX"
  },
  {
    "name": "Clean Energy Technologies, Inc.",
    "symbol": "CETY"
  },
  {
    "name": "Eaton Vance California Municipal Income Trust",
    "symbol": "CEV"
  },
  {
    "name": "CEVA Inc",
    "symbol": "CEVA"
  },
  {
    "name": "WisdomTree Emerging Currency Fund",
    "symbol": "CEW"
  },
  {
    "name": "CF Industries Holdings Inc",
    "symbol": "CF"
  },
  {
    "name": "VictoryShares US 500 Volatility Wtd ETF",
    "symbol": "CFA"
  },
  {
    "name": "CF Finance Acquisition Corp III",
    "symbol": "CFACU"
  },
  {
    "name": "Central Federal",
    "symbol": "CFBK"
  },
  {
    "name": "C&F Financial Corp",
    "symbol": "CFFI"
  },
  {
    "name": "Capitol Federal",
    "symbol": "CFFN"
  },
  {
    "name": "CF Acquisition VII Corp",
    "symbol": "CFFS"
  },
  {
    "name": "CF Acquisition Corp. VII Warrant",
    "symbol": "CFFSW"
  },
  {
    "name": "Citizens",
    "symbol": "CFG"
  },
  {
    "name": "CITIZENS FINANCIAL GROUP INC DEP SHS REPSTG 1/40TH PERP PFD SER H",
    "symbol": "CFG.PRH"
  },
  {
    "name": "Cambria Fixed Income Trend ETF",
    "symbol": "CFIT"
  },
  {
    "name": "Confluent, Inc.",
    "symbol": "CFLT"
  },
  {
    "name": "ConforMIS",
    "symbol": "CFMS"
  },
  {
    "name": "Cardinal",
    "symbol": "CFNL"
  },
  {
    "name": "VictoryShares US 500 Enhanced Volatility Wtd ETF",
    "symbol": "CFO"
  },
  {
    "name": "Cullen/Frost Bankers",
    "symbol": "CFR"
  },
  {
    "name": "CFSB Bancorp Inc",
    "symbol": "CFSB"
  },
  {
    "name": "Carlyle Group LP",
    "symbol": "CG"
  },
  {
    "name": "Carlyle Finance LLC",
    "symbol": "CGABL"
  },
  {
    "name": "Centerra Gold Inc.",
    "symbol": "CGAU"
  },
  {
    "name": "Carlyle Secured Lending",
    "symbol": "CGBD"
  },
  {
    "name": "CARLYLE SECD LENDI 8.20% SENIOR NOTES 2028 USD 25",
    "symbol": "CGBDL"
  },
  {
    "name": "Capital Group Core Balanced Etf",
    "symbol": "CGBL"
  },
  {
    "name": "CROWN LNG HOLDINGS LIMITED C/WTS EXP 09/07/2029 (TO PUR COM)",
    "symbol": "CGBSW"
  },
  {
    "name": "Canopy Growth Corporation",
    "symbol": "CGC"
  },
  {
    "name": "Capital Group Core Bond ETF",
    "symbol": "CGCB"
  },
  {
    "name": "Capital Group Core Plus Income ETF",
    "symbol": "CGCP"
  },
  {
    "name": "CARTESIAN GROWTH CORP III",
    "symbol": "CGCT"
  },
  {
    "name": "CARTESIAN GROWTH CORP III UNIT 1 CL A & 1/2 WT EXP",
    "symbol": "CGCTU"
  },
  {
    "name": "CARTESIAN GROWTH CORP III C/WTS 02/05/2030(TO PUR COM)",
    "symbol": "CGCTW"
  },
  {
    "name": "Capital Group Conservative Equity ETF",
    "symbol": "CGCV"
  },
  {
    "name": "Capital Group Dividend Growers ETF",
    "symbol": "CGDG"
  },
  {
    "name": "Capital Group Dividend Value ETF",
    "symbol": "CGDV"
  },
  {
    "name": "Cullinan Therapeutics",
    "symbol": "CGEM"
  },
  {
    "name": "Compugen",
    "symbol": "CGEN"
  },
  {
    "name": "Capital Group Global Equity ETF",
    "symbol": "CGGE"
  },
  {
    "name": "CG US Large Growth ETF",
    "symbol": "CGGG"
  },
  {
    "name": "Capital Group Global Growth Equity ETF",
    "symbol": "CGGO"
  },
  {
    "name": "Capital Group Growth ETF",
    "symbol": "CGGR"
  },
  {
    "name": "Capital Group Municipal High-Income ETF",
    "symbol": "CGHM"
  },
  {
    "name": "Capital Group High Yield Bond ETF",
    "symbol": "CGHY"
  },
  {
    "name": "Capital Group International Bond ETF (USD-Hedged)",
    "symbol": "CGIB"
  },
  {
    "name": "Capital Group International Core Equity ETF",
    "symbol": "CGIC"
  },
  {
    "name": "Capital Group International Equity Etf",
    "symbol": "CGIE"
  },
  {
    "name": "Capital Group US Small and Mid Cap ETF",
    "symbol": "CGMM"
  },
  {
    "name": "Capital Group U.S. Multi-Sector Income ETF",
    "symbol": "CGMS"
  },
  {
    "name": "Capital Group Municipal Income ETF",
    "symbol": "CGMU"
  },
  {
    "name": "Capital Group New Geography Equity ETF",
    "symbol": "CGNG"
  },
  {
    "name": "Cognyte Software Ltd.",
    "symbol": "CGNT"
  },
  {
    "name": "Cognex",
    "symbol": "CGNX"
  },
  {
    "name": "Calamos Global Total Return Fund",
    "symbol": "CGO"
  },
  {
    "name": "CG Oncology Inc.",
    "symbol": "CGON"
  },
  {
    "name": "CoreValues Alpha Greater China Growth ETF",
    "symbol": "CGRO"
  },
  {
    "name": "Collective Growth Corp.",
    "symbol": "CGROU"
  },
  {
    "name": "Capital Group Short Duration Income ETF",
    "symbol": "CGSD"
  },
  {
    "name": "Capital Group Short Duration Municipal Income ETF",
    "symbol": "CGSM"
  },
  {
    "name": "Creative Global Technology Holdings Limited",
    "symbol": "CGTH"
  },
  {
    "name": "Creative Global Technology Holdings Limited",
    "symbol": "CGTL"
  },
  {
    "name": "Cognition Therapeutics, Inc",
    "symbol": "CGTX"
  },
  {
    "name": "Capital Group Ultra Short Income ETF",
    "symbol": "CGUI"
  },
  {
    "name": "Capital Group Core Equity ETF",
    "symbol": "CGUS"
  },
  {
    "name": "CONDUCTOR GLOBAL EQUITY VALUE ETF",
    "symbol": "CGV"
  },
  {
    "name": "CG US Large Value ETF",
    "symbol": "CGVV"
  },
  {
    "name": "Invesco S&P Global Water Index ETF",
    "symbol": "CGW"
  },
  {
    "name": "Capital Group International Focus Equity ETF",
    "symbol": "CGXU"
  },
  {
    "name": "Chagee Holdings Limited",
    "symbol": "CHA"
  },
  {
    "name": "Crane Harbor Acquisition Corp",
    "symbol": "CHAC"
  },
  {
    "name": "Crane Harbor Acquisition Corp",
    "symbol": "CHACR"
  },
  {
    "name": "CHARDAN HEALTHCARE ACQUISITION CORP.",
    "symbol": "CHACU"
  },
  {
    "name": "Charlton Aria Acquisition Corp",
    "symbol": "CHAR"
  },
  {
    "name": "Charlton Aria Acquisition Corp",
    "symbol": "CHARR"
  },
  {
    "name": "Charlton Aria Acquisition Corp",
    "symbol": "CHARU"
  },
  {
    "name": "ROUNDHILL GENERATIVE AI & TECHNOLOGY ETF",
    "symbol": "CHAT"
  },
  {
    "name": "Direxion Daily CSI 300 China A Share Bull 2X Shares",
    "symbol": "CHAU"
  },
  {
    "name": "Comstock",
    "symbol": "CHCI"
  },
  {
    "name": "City",
    "symbol": "CHCO"
  },
  {
    "name": "Community Healthcare",
    "symbol": "CHCT"
  },
  {
    "name": "Church & Dwight",
    "symbol": "CHD"
  },
  {
    "name": "Churchill Downs",
    "symbol": "CHDN"
  },
  {
    "name": "Chemed",
    "symbol": "CHE"
  },
  {
    "name": "Chenghe Acquisition II Co",
    "symbol": "CHEB"
  },
  {
    "name": "Chenghe Acquisition II Co.",
    "symbol": "CHEB.U"
  },
  {
    "name": "CHENGHE ACQUISITION II CO C/WTS 30/05/2031 (TO PUR COM)",
    "symbol": "CHEB.WS"
  },
  {
    "name": "Chefs' Warehouse",
    "symbol": "CHEF"
  },
  {
    "name": "Check-Cap",
    "symbol": "CHEK"
  },
  {
    "name": "Chegg",
    "symbol": "CHGG"
  },
  {
    "name": "Stance Sustainable Beta ETF",
    "symbol": "CHGX"
  },
  {
    "name": "Choice",
    "symbol": "CHH"
  },
  {
    "name": "Calamos Convertible Opportunities and Income Fund",
    "symbol": "CHI"
  },
  {
    "name": "Global X MSCI China Consumer Discretionary ETF",
    "symbol": "CHIQ"
  },
  {
    "name": "Chesapeake Energy Corp WTS 2026/02/09 35.708C",
    "symbol": "CHKEL"
  },
  {
    "name": "Check Point",
    "symbol": "CHKP"
  },
  {
    "name": "Chemung",
    "symbol": "CHMG"
  },
  {
    "name": "Cherry Hill Mortgage Investment",
    "symbol": "CHMI"
  },
  {
    "name": "China Fund, Inc.",
    "symbol": "CHN"
  },
  {
    "name": "Change Healthcare Inc. Tangible Equity Units",
    "symbol": "CHNGU"
  },
  {
    "name": "China Natural Resources",
    "symbol": "CHNR"
  },
  {
    "name": "ChampionsGate Acquisition Corp",
    "symbol": "CHPG"
  },
  {
    "name": "ChampionsGate Acquisition Corp",
    "symbol": "CHPGR"
  },
  {
    "name": "ChampionsGate Acquisition",
    "symbol": "CHPGU"
  },
  {
    "name": "XTRACKERS SEMICONDUCTOR SELECT EQUITY ETF",
    "symbol": "CHPS"
  },
  {
    "name": "ChargePoint Holdings Inc.",
    "symbol": "CHPT"
  },
  {
    "name": "ChargePoint Holdings Inc. Warrant 2026/07/25 11.5C",
    "symbol": "CHPT.WS"
  },
  {
    "name": "YieldMax Semiconductor Portfolio Option Income ETF",
    "symbol": "CHPY"
  },
  {
    "name": "Cheer Holding, Inc.",
    "symbol": "CHR"
  },
  {
    "name": "Chord Energy Corp",
    "symbol": "CHRD"
  },
  {
    "name": "Coherus BioSciences",
    "symbol": "CHRS"
  },
  {
    "name": "C.H. Robinson",
    "symbol": "CHRW"
  },
  {
    "name": "Chico's FAS",
    "symbol": "CHS"
  },
  {
    "name": "CHS Inc",
    "symbol": "CHSCL"
  },
  {
    "name": "CHS Inc",
    "symbol": "CHSCM"
  },
  {
    "name": "CHS Inc",
    "symbol": "CHSCN"
  },
  {
    "name": "CHS Inc",
    "symbol": "CHSCO"
  },
  {
    "name": "CHS 8 Cumulative Redeemable Pref Shs",
    "symbol": "CHSCP"
  },
  {
    "name": "Chanson International Holding",
    "symbol": "CHSN"
  },
  {
    "name": "Chunghwa Telecom",
    "symbol": "CHT"
  },
  {
    "name": "Charter",
    "symbol": "CHTR"
  },
  {
    "name": "Calamos Global Dynamic Income Fund",
    "symbol": "CHW"
  },
  {
    "name": "Chewy, Inc.",
    "symbol": "CHWY"
  },
  {
    "name": "Calamos Convertible & High Income Fund",
    "symbol": "CHY"
  },
  {
    "name": "Chime Financial, Inc.",
    "symbol": "CHYM"
  },
  {
    "name": "THE CIGNA GROUP",
    "symbol": "CI"
  },
  {
    "name": "Citizens",
    "symbol": "CIA"
  },
  {
    "name": "BanColombia SA",
    "symbol": "CIB"
  },
  {
    "name": "First Trust NASDAQ Cybersecurity ETF",
    "symbol": "CIBR"
  },
  {
    "name": "CION INVESTMENT CORPORATION 7.50% NTS DUE 30/12/2029",
    "symbol": "CICB"
  },
  {
    "name": "Ciena",
    "symbol": "CIEN"
  },
  {
    "name": "MFS Intermediate High Income Fund",
    "symbol": "CIF"
  },
  {
    "name": "CIFC Corp",
    "symbol": "CIFC"
  },
  {
    "name": "Cipher Mining Inc.",
    "symbol": "CIFR"
  },
  {
    "name": "Cipher Mining Inc. Warrant",
    "symbol": "CIFRW"
  },
  {
    "name": "Energy Company of Minas Gerais",
    "symbol": "CIG"
  },
  {
    "name": "Energy Company of Minas Gerais",
    "symbol": "CIG.C"
  },
  {
    "name": "Colliers",
    "symbol": "CIGI"
  },
  {
    "name": "Concorde International Group",
    "symbol": "CIGL"
  },
  {
    "name": "BlackRock Enhanced Capital and Income Fund Inc",
    "symbol": "CII"
  },
  {
    "name": "CIIG Merger Corp.",
    "symbol": "CIICU"
  },
  {
    "name": "Tianci International",
    "symbol": "CIIT"
  },
  {
    "name": "Credit Suisse Asset Management Income Fund, Inc",
    "symbol": "CIK"
  },
  {
    "name": "VictoryShares International Volatility Wtd ETF",
    "symbol": "CIL"
  },
  {
    "name": "Chimera Investment",
    "symbol": "CIM"
  },
  {
    "name": "CHIMERA INVESTMENT CORPORATION 9.000% SR NTS DUE 15/05/2029",
    "symbol": "CIMN"
  },
  {
    "name": "CHIMERA INVESTMENT CORPORATION 9.250% SR NTS DUE 15/08/2029",
    "symbol": "CIMO"
  },
  {
    "name": "Cincinnati",
    "symbol": "CINF"
  },
  {
    "name": "CINGULATE INC.",
    "symbol": "CING"
  },
  {
    "name": "CINGULATE INC C/WTS 03/12/2026 (TO PUR COM)",
    "symbol": "CINGW"
  },
  {
    "name": "CI&T Inc.",
    "symbol": "CINT"
  },
  {
    "name": "City Office",
    "symbol": "CIO"
  },
  {
    "name": "CION INVT CORP",
    "symbol": "CION"
  },
  {
    "name": "Circor",
    "symbol": "CIR"
  },
  {
    "name": "CISO Global",
    "symbol": "CISO"
  },
  {
    "name": "C3is",
    "symbol": "CISS"
  },
  {
    "name": "Civista Bancshares",
    "symbol": "CIVB"
  },
  {
    "name": "Civitas Resources",
    "symbol": "CIVI"
  },
  {
    "name": "Compx",
    "symbol": "CIX"
  },
  {
    "name": "Chijet Motor",
    "symbol": "CJET"
  },
  {
    "name": "Callan JMB Inc.",
    "symbol": "CJMB"
  },
  {
    "name": "SEACOR Holdings Inc",
    "symbol": "CKH"
  },
  {
    "name": "Chi Ko Holdings Limited",
    "symbol": "CKHL"
  },
  {
    "name": "CKX Lands",
    "symbol": "CKX"
  },
  {
    "name": "Colgate-Palmolive",
    "symbol": "CL"
  },
  {
    "name": "Clarus Corporation",
    "symbol": "CLAR"
  },
  {
    "name": "CORE LABORATORIES INC",
    "symbol": "CLB"
  },
  {
    "name": "Columbia Financial, Inc.",
    "symbol": "CLBK"
  },
  {
    "name": "Colombier Acquisition Corp II",
    "symbol": "CLBR"
  },
  {
    "name": "COLOMBIER ACQUISITION CORP C/WTS(TO PUR COM)",
    "symbol": "CLBR.WS"
  },
  {
    "name": "Cellebrite",
    "symbol": "CLBT"
  },
  {
    "name": "CROSSMARK LARGE CAP GROWTH ETF",
    "symbol": "CLCG"
  },
  {
    "name": "Cool Co Ltd",
    "symbol": "CLCO"
  },
  {
    "name": "CROSSMARK LARGE CAP VALUE ETF",
    "symbol": "CLCV"
  },
  {
    "name": "CALIDI BIOTHERAPEUTICS INC",
    "symbol": "CLDI"
  },
  {
    "name": "CALIDI BIOTHERAPEUTICS INC C/WTS 14/03/2028 (TO PUR COM)",
    "symbol": "CLDI.WS"
  },
  {
    "name": "Cloudera Inc.",
    "symbol": "CLDR"
  },
  {
    "name": "Chatham Lodging",
    "symbol": "CLDT"
  },
  {
    "name": "Celldex Therapeutics",
    "symbol": "CLDX"
  },
  {
    "name": "cleveland-cliffs",
    "symbol": "CLF"
  },
  {
    "name": "Clearfield",
    "symbol": "CLFD"
  },
  {
    "name": "COLLPLANT BIOTECHNOLOGIES LTD",
    "symbol": "CLGN"
  },
  {
    "name": "Clean Harbors",
    "symbol": "CLH"
  },
  {
    "name": "CLICK HOLDINGS LIMITED",
    "symbol": "CLIK"
  },
  {
    "name": "Global X 1-3 Month T-Bill ETF",
    "symbol": "CLIP"
  },
  {
    "name": "ClearSign Combustion",
    "symbol": "CLIR"
  },
  {
    "name": "ProShares Long Online/Short Stores ETF",
    "symbol": "CLIX"
  },
  {
    "name": "Cellectis SA",
    "symbol": "CLLS"
  },
  {
    "name": "Cornerstone Strategic Value Fund",
    "symbol": "CLM"
  },
  {
    "name": "Climb Global Solutions",
    "symbol": "CLMB"
  },
  {
    "name": "Calumet Specialty Products Partners LP",
    "symbol": "CLMT"
  },
  {
    "name": "Clean Energy Fuels",
    "symbol": "CLNE"
  },
  {
    "name": "Clene Inc",
    "symbol": "CLNN"
  },
  {
    "name": "Clene Inc Warrant",
    "symbol": "CLNNW"
  },
  {
    "name": "iShares AAA CLO Active ETF",
    "symbol": "CLOA"
  },
  {
    "name": "Vaneck AA-BB Clo Etf",
    "symbol": "CLOB"
  },
  {
    "name": "THEMES CLOUD COMPUTING ETF",
    "symbol": "CLOD"
  },
  {
    "name": "VanEck CLO ETF",
    "symbol": "CLOI"
  },
  {
    "name": "Global X Cloud Computing ETF",
    "symbol": "CLOU"
  },
  {
    "name": "Clover Health Corp",
    "symbol": "CLOV"
  },
  {
    "name": "Clover Health Corp Warrant 2025/04/21 11.5C",
    "symbol": "CLOVW"
  },
  {
    "name": "Eldridge AAA CLO ETF",
    "symbol": "CLOX"
  },
  {
    "name": "Eldridge BBB-B CLO ETF",
    "symbol": "CLOZ"
  },
  {
    "name": "Clipper Realty Inc.",
    "symbol": "CLPR"
  },
  {
    "name": "CLPS Inc",
    "symbol": "CLPS"
  },
  {
    "name": "ClearPoint Neuro, Inc.",
    "symbol": "CLPT"
  },
  {
    "name": "Cellectar Biosciences",
    "symbol": "CLRB"
  },
  {
    "name": "ClimateRock Equity Warrant Exp 25 Apr 2027 Warrant",
    "symbol": "CLRCW"
  },
  {
    "name": "ClearOne",
    "symbol": "CLRO"
  },
  {
    "name": "Celestica",
    "symbol": "CLS"
  },
  {
    "name": "Clearside Biomedical",
    "symbol": "CLSD"
  },
  {
    "name": "Convergence Long/Short Equity ETF",
    "symbol": "CLSE"
  },
  {
    "name": "CleanSpark, Inc.",
    "symbol": "CLSK"
  },
  {
    "name": "CLEANSPARK INC C/WTS 29/12/2028 (TO PUR COM)",
    "symbol": "CLSKW"
  },
  {
    "name": "Cabana Target Leading Sector Moderate ETF",
    "symbol": "CLSM"
  },
  {
    "name": "Catalyst Bancorp Inc",
    "symbol": "CLST"
  },
  {
    "name": "Clarivate Plc",
    "symbol": "CLVT"
  },
  {
    "name": "Clearwater Paper",
    "symbol": "CLW"
  },
  {
    "name": "Euro Tech",
    "symbol": "CLWT"
  },
  {
    "name": "Clorox",
    "symbol": "CLX"
  },
  {
    "name": "CLIMB BIO INC",
    "symbol": "CLYM"
  },
  {
    "name": "Canadian Imperial Bank of Commerce",
    "symbol": "CM"
  },
  {
    "name": "Comerica",
    "symbol": "CMA"
  },
  {
    "name": "CareMax, Inc. Warrant",
    "symbol": "CMAXW"
  },
  {
    "name": "Cambium Networks",
    "symbol": "CMBM"
  },
  {
    "name": "iShares CMBS ETF",
    "symbol": "CMBS"
  },
  {
    "name": "Cmb.Tech",
    "symbol": "CMBT"
  },
  {
    "name": "Commercial Metals",
    "symbol": "CMC"
  },
  {
    "name": "Vaneck Cmci Commodity Strategy Etf",
    "symbol": "CMCI"
  },
  {
    "name": "Caledonia Mining Corporation Plc",
    "symbol": "CMCL"
  },
  {
    "name": "Cheetah Mobile",
    "symbol": "CMCM"
  },
  {
    "name": "Columbus McKinnon",
    "symbol": "CMCO"
  },
  {
    "name": "Comcast",
    "symbol": "CMCSA"
  },
  {
    "name": "Creative Media & Community Trust",
    "symbol": "CMCT"
  },
  {
    "name": "COSTAMARE BULKERS HOLDINGS LIMITED",
    "symbol": "CMDB"
  },
  {
    "name": "CloudMinds",
    "symbol": "CMDS"
  },
  {
    "name": "PIMCO Commodity Strategy Active ETF",
    "symbol": "CMDT"
  },
  {
    "name": "iShares Bloomberg Roll Select Commodity Strategy ETF",
    "symbol": "CMDY"
  },
  {
    "name": "CME Group Inc",
    "symbol": "CME"
  },
  {
    "name": "iShares California Muni Bond ETF",
    "symbol": "CMF"
  },
  {
    "name": "Chipotle Mexican Grill",
    "symbol": "CMG"
  },
  {
    "name": "Cummins",
    "symbol": "CMI"
  },
  {
    "name": "CM Life Sciences, Inc.",
    "symbol": "CMLFU"
  },
  {
    "name": "Chemomab Therapeutics Ltd.",
    "symbol": "CMMB"
  },
  {
    "name": "Clearmind Medicine, Inc.",
    "symbol": "CMND"
  },
  {
    "name": "Compass Minerals",
    "symbol": "CMP"
  },
  {
    "name": "CompoSecure",
    "symbol": "CMPO"
  },
  {
    "name": "COMPOSECURE INC",
    "symbol": "CMPOV"
  },
  {
    "name": "CompoSecure Warrants 2026/12/27 11.5C",
    "symbol": "CMPOW"
  },
  {
    "name": "Cimpress NV",
    "symbol": "CMPR"
  },
  {
    "name": "COMPASS Pathways plc",
    "symbol": "CMPS"
  },
  {
    "name": "Compass Therapeutics, Inc.",
    "symbol": "CMPX"
  },
  {
    "name": "Costamare",
    "symbol": "CMRE"
  },
  {
    "name": "CMS Energy Corp",
    "symbol": "CMS"
  },
  {
    "name": " CMS Energy Corporation",
    "symbol": "CMSA"
  },
  {
    "name": "CMS Energy Corporation",
    "symbol": "CMSC"
  },
  {
    "name": "CMS Energy Corp",
    "symbol": "CMSD"
  },
  {
    "name": "Core Molding",
    "symbol": "CMT"
  },
  {
    "name": "Claros Mortgage Trust, Inc.",
    "symbol": "CMTG"
  },
  {
    "name": "Comtech Telecommunications",
    "symbol": "CMTL"
  },
  {
    "name": "MFS High Yield Municipal Trust",
    "symbol": "CMU"
  },
  {
    "name": "CNA Financial Corp",
    "symbol": "CNA"
  },
  {
    "name": "Mohr Company Nav ETF",
    "symbol": "CNAV"
  },
  {
    "name": "Amplify Seymour Cannabis ETF",
    "symbol": "CNBS"
  },
  {
    "name": "Centene",
    "symbol": "CNC"
  },
  {
    "name": "COINCHECK GROUP N.V.",
    "symbol": "CNCK"
  },
  {
    "name": "COINCHECK GROUP NV C/WTS 11/12/2029 (TO PUR COM)",
    "symbol": "CNCKW"
  },
  {
    "name": "Range Cancer Therapeutics ETF",
    "symbol": "CNCR"
  },
  {
    "name": "CND-UN",
    "symbol": "CND-UN"
  },
  {
    "name": "Concord Acquisition Corp. II Warrant",
    "symbol": "CNDA.WS"
  },
  {
    "name": "Concord Acquisition Corp III",
    "symbol": "CNDB.U"
  },
  {
    "name": "Conduent Inc",
    "symbol": "CNDT"
  },
  {
    "name": "Alger Concentrated Equity ETF",
    "symbol": "CNEQ"
  },
  {
    "name": "ZW Data Action Tech",
    "symbol": "CNET"
  },
  {
    "name": "CN Energy Group Inc.",
    "symbol": "CNEY"
  },
  {
    "name": "CNFinance Holdings Ltd.",
    "symbol": "CNF"
  },
  {
    "name": "Conifer",
    "symbol": "CNFR"
  },
  {
    "name": "Conifer Holdings, Inc.",
    "symbol": "CNFRL"
  },
  {
    "name": "CONIFER HLDGS INC 9.75% NTS 30/09/28 USD25",
    "symbol": "CNFRZ"
  },
  {
    "name": "CNH Industrial N.V.",
    "symbol": "CNH"
  },
  {
    "name": "Canadian National Railway",
    "symbol": "CNI"
  },
  {
    "name": "Cinemark",
    "symbol": "CNK"
  },
  {
    "name": "Collective Mng",
    "symbol": "CNL"
  },
  {
    "name": "Core & Main, Inc.",
    "symbol": "CNM"
  },
  {
    "name": "Conmed",
    "symbol": "CNMD"
  },
  {
    "name": "Cannae Holdings, Inc.",
    "symbol": "CNNE"
  },
  {
    "name": "CNO Financial Group Inc",
    "symbol": "CNO"
  },
  {
    "name": "ConnectOne",
    "symbol": "CNOB"
  },
  {
    "name": "ConnectOne Bancorp, Inc.",
    "symbol": "CNOBP"
  },
  {
    "name": "CenterPoint",
    "symbol": "CNP"
  },
  {
    "name": "Canadian Natural Resources",
    "symbol": "CNQ"
  },
  {
    "name": "Core Natural Resources, Inc.",
    "symbol": "CNR"
  },
  {
    "name": "SPDR S&P Kensho Clean Power ETF",
    "symbol": "CNRG"
  },
  {
    "name": "Cohen & Steers",
    "symbol": "CNS"
  },
  {
    "name": "CNS Pharmaceuticals, Inc.",
    "symbol": "CNSP"
  },
  {
    "name": "Centessa Pharmaceuticals plc",
    "symbol": "CNTA"
  },
  {
    "name": "Connect Biopharma Holdings Ltd.",
    "symbol": "CNTB"
  },
  {
    "name": "Context Therapeutics Inc.",
    "symbol": "CNTX"
  },
  {
    "name": "Century Casinos",
    "symbol": "CNTY"
  },
  {
    "name": "Cineverse",
    "symbol": "CNVS"
  },
  {
    "name": "CNX Resources Corp",
    "symbol": "CNX"
  },
  {
    "name": "Concentrix Corp",
    "symbol": "CNXC"
  },
  {
    "name": "PC Connection",
    "symbol": "CNXN"
  },
  {
    "name": "VanEck ChiNext ETF",
    "symbol": "CNXT"
  },
  {
    "name": "iShares MSCI China A ETF",
    "symbol": "CNYA"
  },
  {
    "name": "Range Global Coal Index ETF",
    "symbol": "COAL"
  },
  {
    "name": "COR3 & Co. (Holdings) Ltd.",
    "symbol": "COC"
  },
  {
    "name": "Envoy Medical Inc.",
    "symbol": "COCH"
  },
  {
    "name": "Envoy Medical Inc.",
    "symbol": "COCHW"
  },
  {
    "name": "The Vita Coco Company, Inc.",
    "symbol": "COCO"
  },
  {
    "name": "Cocrystal Pharma, Inc.",
    "symbol": "COCP"
  },
  {
    "name": "Coda Octopus Group Inc",
    "symbol": "CODA"
  },
  {
    "name": "Compass Diversified",
    "symbol": "CODI"
  },
  {
    "name": "Co-diagnostics Inc.",
    "symbol": "CODX"
  },
  {
    "name": "51TALK",
    "symbol": "COE"
  },
  {
    "name": "COEPTIS THERAPEUTICS HOLDINGS INC",
    "symbol": "COEP"
  },
  {
    "name": "Coeptis Therapeutics Holdings Equity Warrants Exp 31st Oct 2025 Warrant",
    "symbol": "COEPW"
  },
  {
    "name": "Capital One",
    "symbol": "COF"
  },
  {
    "name": "Capital One Financial Corp",
    "symbol": "COF-N"
  },
  {
    "name": "ChoiceOne Financial Services Inc",
    "symbol": "COFS"
  },
  {
    "name": "Cogent Biosciences, Inc.",
    "symbol": "COGT"
  },
  {
    "name": "Cohen & Company Inc.",
    "symbol": "COHN"
  },
  {
    "name": "COHERENT",
    "symbol": "COHR"
  },
  {
    "name": "Cohu",
    "symbol": "COHU"
  },
  {
    "name": "LEVERAGE SHARES 2X LONG COIN DAILY ETF",
    "symbol": "COIG"
  },
  {
    "name": "REX COIN Growth & Income ETF",
    "symbol": "COII"
  },
  {
    "name": "Coinbase Global, Inc.",
    "symbol": "COIN"
  },
  {
    "name": "Roundhill COIN WeeklyPay ETF",
    "symbol": "COIW"
  },
  {
    "name": "Coca-Cola Bottling Co Consolidated",
    "symbol": "COKE"
  },
  {
    "name": "COLUMBUS ACQUISITION CORP",
    "symbol": "COLA"
  },
  {
    "name": "COLUMBUS ACQUISITION CORP COM USD0.0001 30/09/2025 (SUB/RIGHTS)",
    "symbol": "COLAR"
  },
  {
    "name": "Columbus Acquisition Corp.",
    "symbol": "COLAU"
  },
  {
    "name": "Columbia Banking",
    "symbol": "COLB"
  },
  {
    "name": "Americold Realty Trust",
    "symbol": "COLD"
  },
  {
    "name": "Collegium Pharmaceutical",
    "symbol": "COLL"
  },
  {
    "name": "Columbia Sportswear",
    "symbol": "COLM"
  },
  {
    "name": "Global X MSCI Colombia ETF",
    "symbol": "COLO"
  },
  {
    "name": "Direxion Auspice Broad Commodity Strategy ETF",
    "symbol": "COM"
  },
  {
    "name": "GraniteShares Bloomberg Commodity Broad Strategy No K-1 ETF",
    "symbol": "COMB"
  },
  {
    "name": "CommScope",
    "symbol": "COMM"
  },
  {
    "name": "Compass, Inc.",
    "symbol": "COMP"
  },
  {
    "name": "iShares GSCI Commodity Dynamic Roll Strategy ETF",
    "symbol": "COMT"
  },
  {
    "name": "Concentra Group Holdings Parent Inc",
    "symbol": "CON"
  },
  {
    "name": "GraniteShares 2x Short COIN Daily ETF",
    "symbol": "CONI"
  },
  {
    "name": "GraniteShares 2x Long COIN Daily ETF",
    "symbol": "CONL"
  },
  {
    "name": "CONX Corp.",
    "symbol": "CONXU"
  },
  {
    "name": "CONX Corp",
    "symbol": "CONXW"
  },
  {
    "name": "YIELDMAX COIN OPTION INCOME STRATEGY ETF",
    "symbol": "CONY"
  },
  {
    "name": "Cooper",
    "symbol": "COO"
  },
  {
    "name": "Traeger Inc. (TGPX Holdings I LLC)",
    "symbol": "COOK"
  },
  {
    "name": "Corner Growth Acquisition Corp.",
    "symbol": "COOL"
  },
  {
    "name": "Corner Growth Acquisition Corp. Warrant",
    "symbol": "COOLW"
  },
  {
    "name": "Mr. Cooper Group Inc.",
    "symbol": "COOP"
  },
  {
    "name": "Australian Oilseeds Holdings Ltd",
    "symbol": "COOT"
  },
  {
    "name": "AUSTRALIAN OILSEEDS HOLDINGS LTD C/WTS 16/11/2028 (TO PUR COM)",
    "symbol": "COOTW"
  },
  {
    "name": "ConocoPhillips",
    "symbol": "COP"
  },
  {
    "name": "Themes Copper Miners ETF",
    "symbol": "COPA"
  },
  {
    "name": "Copley Acquisition Corp.",
    "symbol": "COPAU"
  },
  {
    "name": "SPROTT JUNIOR COPPER MINERS ETF",
    "symbol": "COPJ"
  },
  {
    "name": "COPLEY ACQUISITION CORP",
    "symbol": "COPL"
  },
  {
    "name": "Copley Acquisition Corp",
    "symbol": "COPL.U"
  },
  {
    "name": "COPLEY ACQUISITION CORP C/WTS (TO PUR COM)",
    "symbol": "COPL.WS"
  },
  {
    "name": "Sprott Copper Miners ETF",
    "symbol": "COPP"
  },
  {
    "name": "Global X Copper Miners ETF",
    "symbol": "COPX"
  },
  {
    "name": "Tweedy Browne Insider Value ETF",
    "symbol": "COPY"
  },
  {
    "name": "Cencora Inc.",
    "symbol": "COR"
  },
  {
    "name": "Teucrium Corn Fund",
    "symbol": "CORN"
  },
  {
    "name": "ISHARES INTERNATIONAL COUNTRY ROTATION ACTIVE ETF",
    "symbol": "CORO"
  },
  {
    "name": "PIMCO Investment Grade Corporate Bond Index Exchange-Traded Fund",
    "symbol": "CORP"
  },
  {
    "name": "Corcept Therapeutics",
    "symbol": "CORT"
  },
  {
    "name": "2x Corn ETF",
    "symbol": "CORX"
  },
  {
    "name": "Core Scientific, Inc.",
    "symbol": "CORZ"
  },
  {
    "name": "CORE SCIENTIFIC INC C/WTS 23/01/2027 (TO PUR COM)",
    "symbol": "CORZW"
  },
  {
    "name": "CORE SCIENTIFIC INC C/WTS 23/01/2029(TO PUR COM)",
    "symbol": "CORZZ"
  },
  {
    "name": "COSMOS HEALTH INC",
    "symbol": "COSM"
  },
  {
    "name": "CoastalSouth Bancshares, Inc.",
    "symbol": "COSO"
  },
  {
    "name": "Costco",
    "symbol": "COST"
  },
  {
    "name": "Coty",
    "symbol": "COTY"
  },
  {
    "name": "Coursera, Inc.",
    "symbol": "COUR"
  },
  {
    "name": "Pacer US Large Cap Cash Cows Growth Leaders ETF",
    "symbol": "COWG"
  },
  {
    "name": "Cowen Inc",
    "symbol": "COWNZ"
  },
  {
    "name": "Amplify Cash Flow Dividend Leaders ETF",
    "symbol": "COWS"
  },
  {
    "name": "Pacer US Cash Cows 100 ETF",
    "symbol": "COWZ"
  },
  {
    "name": "COYA THERAPEUTICS INC",
    "symbol": "COYA"
  },
  {
    "name": "CANADIAN PAC KANS CITY LTD",
    "symbol": "CP"
  },
  {
    "name": "Copa Holdings SA",
    "symbol": "CPA"
  },
  {
    "name": "Cementos Pacasmayo SAA",
    "symbol": "CPAC"
  },
  {
    "name": "COUNTERPOINT QUANTITATIVE EQUITY ETF",
    "symbol": "CPAI"
  },
  {
    "name": "Corpay",
    "symbol": "CPAY"
  },
  {
    "name": "Campbell Soup",
    "symbol": "CPB"
  },
  {
    "name": "CENTRAL PLAINS BANCSHARES INC",
    "symbol": "CPBI"
  },
  {
    "name": "Callon",
    "symbol": "CPE"
  },
  {
    "name": "United States Copper Index Fund",
    "symbol": "CPER"
  },
  {
    "name": "Central Pacific",
    "symbol": "CPF"
  },
  {
    "name": "Crescent Point",
    "symbol": "CPG"
  },
  {
    "name": "Canterbury Park",
    "symbol": "CPHC"
  },
  {
    "name": "China Pharma",
    "symbol": "CPHI"
  },
  {
    "name": "Ionic Inflation Protection ETF",
    "symbol": "CPII"
  },
  {
    "name": "Cumberland Pharmaceuticals",
    "symbol": "CPIX"
  },
  {
    "name": "Chesapeake Utilities",
    "symbol": "CPK"
  },
  {
    "name": "NYLI MACKAY CORE PLUS BOND ETF",
    "symbol": "CPLB"
  },
  {
    "name": "AB CORE PLUS BOND ETF",
    "symbol": "CPLS"
  },
  {
    "name": "Coupang, Inc.",
    "symbol": "CPNG"
  },
  {
    "name": "Calamos Nasdaq - 100 Structured Alt Protection ETF - June",
    "symbol": "CPNJ"
  },
  {
    "name": "CALAMOS NASDAQ-100 STRUCTURED ALT PROTECTION ETF - MARCH",
    "symbol": "CPNM"
  },
  {
    "name": "Calamos Nasdaq-100 Structured Alt Protection ETF - December",
    "symbol": "CPNQ"
  },
  {
    "name": "CALAMOS NASDAQ-100 STRUCTURED ALT PROTECTION ETF - SEPTEMBER",
    "symbol": "CPNS"
  },
  {
    "name": "Pop Culture Group Co., Ltd",
    "symbol": "CPOP"
  },
  {
    "name": "Calamos Russell 2000 Structured Alt Protection ETF - April",
    "symbol": "CPRA"
  },
  {
    "name": "Capri Holdings Ltd",
    "symbol": "CPRI"
  },
  {
    "name": "Calamos Russell 2000 Structured Alt Protection ETF - July",
    "symbol": "CPRJ"
  },
  {
    "name": "CALAMOS RUSSELL 2000 STRUCTURED ALT PROTECTION ETF - OCTOBER",
    "symbol": "CPRO"
  },
  {
    "name": "Copart",
    "symbol": "CPRT"
  },
  {
    "name": "Catalyst Pharmaceuticals",
    "symbol": "CPRX"
  },
  {
    "name": "Calamos Russell 2000 Structured Alt Protection ETF - January",
    "symbol": "CPRY"
  },
  {
    "name": "Cooper-Standard",
    "symbol": "CPS"
  },
  {
    "name": "CALAMOS S&P 500 STRUCTURED ALT PROTECTION ETF - AUGUST",
    "symbol": "CPSA"
  },
  {
    "name": "Calamos S&P 500 Structured Alt Protection ETF - December",
    "symbol": "CPSD"
  },
  {
    "name": "Calamos S&P 500 Structured Alt Protection ETF - February",
    "symbol": "CPSF"
  },
  {
    "name": "CPS Technologies Corp",
    "symbol": "CPSH"
  },
  {
    "name": "Calamos S&P 500 Structured Alt Protection ETF - July",
    "symbol": "CPSJ"
  },
  {
    "name": "Calamos Laddered S&P 500 Structured Alt Protection ETF",
    "symbol": "CPSL"
  },
  {
    "name": "Calamos S&P 500 Structured Alt Protection ETF - MAY",
    "symbol": "CPSM"
  },
  {
    "name": "Calamos S&P 500 Structured Alt Protection ETF - November",
    "symbol": "CPSN"
  },
  {
    "name": "Calamos S&P 500 Structured Alt Protection ETF - October",
    "symbol": "CPSO"
  },
  {
    "name": "Calamos S&P 500 Structured Alt Protection ETF - April",
    "symbol": "CPSP"
  },
  {
    "name": "Calamos S&P 500Structured Alt Protection ETF - March",
    "symbol": "CPSR"
  },
  {
    "name": "Consumer Portfolio",
    "symbol": "CPSS"
  },
  {
    "name": "Calamos S&P 500 Structured Alt Protection ETF - September",
    "symbol": "CPST"
  },
  {
    "name": "Calamos S&P 500 Structured Alt Protection ETF - June",
    "symbol": "CPSU"
  },
  {
    "name": "Calamos S&P 500 Structured Alt Protection ETF - January",
    "symbol": "CPSY"
  },
  {
    "name": "Camden Property",
    "symbol": "CPT"
  },
  {
    "name": "ConversionPoint Holdings",
    "symbol": "CPTI"
  },
  {
    "name": "Crown PropTech Acquisitions",
    "symbol": "CPTK"
  },
  {
    "name": "Crown PropTech Acquisitions",
    "symbol": "CPTK.U"
  },
  {
    "name": "USCF DAILY TARGET 2X COPPER INDEX ETF",
    "symbol": "CPXR"
  },
  {
    "name": "Calamos Long/Short Equity & Dynamic Income Trust Fund",
    "symbol": "CPZ"
  },
  {
    "name": "Cheniere Energy Partners LP",
    "symbol": "CQP"
  },
  {
    "name": "Invesco China Technology ETF",
    "symbol": "CQQQ"
  },
  {
    "name": "crane",
    "symbol": "CR"
  },
  {
    "name": "CRA International Inc",
    "symbol": "CRAI"
  },
  {
    "name": "VanEck Oil Refiners ETF",
    "symbol": "CRAK"
  },
  {
    "name": "Cal Redwood Acquisition Corp",
    "symbol": "CRAQ"
  },
  {
    "name": "Cal Redwood Acquisition Corp",
    "symbol": "CRAQR"
  },
  {
    "name": "Cal Redwood Acquisition Corp.",
    "symbol": "CRAQU"
  },
  {
    "name": "Cal Redwood Acquisition Corp.",
    "symbol": "CRAU"
  },
  {
    "name": "COREBRIDGE FINANCIAL INC 6.375% JR SUBORDINATED NOTES DUE 2064",
    "symbol": "CRBD"
  },
  {
    "name": "Corebridge Financial, Inc.",
    "symbol": "CRBG"
  },
  {
    "name": "iShares MSCI ACWI Low Carbon Target ETF",
    "symbol": "CRBN"
  },
  {
    "name": "Corbus Pharmaceuticals",
    "symbol": "CRBP"
  },
  {
    "name": "Caribou Biosciences",
    "symbol": "CRBU"
  },
  {
    "name": "California Resources",
    "symbol": "CRC"
  },
  {
    "name": "Circle Internet Corp.",
    "symbol": "CRCL"
  },
  {
    "name": "Cricut, Inc.",
    "symbol": "CRCT"
  },
  {
    "name": "Crawford",
    "symbol": "CRD.A"
  },
  {
    "name": "Crawford",
    "symbol": "CRD.B"
  },
  {
    "name": "Cardiff Oncology, Inc.",
    "symbol": "CRDF"
  },
  {
    "name": "Cardiol Therapeutics Inc",
    "symbol": "CRDL"
  },
  {
    "name": "Credo Technology Group Holding Ltd",
    "symbol": "CRDO"
  },
  {
    "name": "Simplify Opportunistic Income ETF",
    "symbol": "CRDT"
  },
  {
    "name": "Cre8 Enterprise, Ltd.",
    "symbol": "CRE"
  },
  {
    "name": "COLUMBIA RESEARCH ENHANCED REAL ESTATE ETF",
    "symbol": "CRED"
  },
  {
    "name": "Smart Powerr",
    "symbol": "CREG"
  },
  {
    "name": "Cresud SACIF y A Warrant",
    "symbol": "CRESW"
  },
  {
    "name": "Cresud SACIF y",
    "symbol": "CRESY"
  },
  {
    "name": "Carbon Revolution",
    "symbol": "CREV"
  },
  {
    "name": "CARBON REVOLUTION PUBLIC LIMITED",
    "symbol": "CREVW"
  },
  {
    "name": "Creative Realities, Inc.",
    "symbol": "CREX"
  },
  {
    "name": "Cornerstone Total Return Fund Inc",
    "symbol": "CRF"
  },
  {
    "name": "FREIGHTOS",
    "symbol": "CRGO"
  },
  {
    "name": "Freightos Equity Warrants Exp 23rd Jan 2028",
    "symbol": "CRGOW"
  },
  {
    "name": "Cortigent, Inc.",
    "symbol": "CRGT"
  },
  {
    "name": "CARGO Therapeutics",
    "symbol": "CRGX"
  },
  {
    "name": "crescent energy company",
    "symbol": "CRGY"
  },
  {
    "name": "CRH PLC",
    "symbol": "CRH"
  },
  {
    "name": "CRH Medical",
    "symbol": "CRHM"
  },
  {
    "name": "Carter's",
    "symbol": "CRI"
  },
  {
    "name": "Curis",
    "symbol": "CRIS"
  },
  {
    "name": "Comstock Resources",
    "symbol": "CRK"
  },
  {
    "name": "Charles River Laboratories",
    "symbol": "CRL"
  },
  {
    "name": "Salesforce.com",
    "symbol": "CRM"
  },
  {
    "name": "CorMedix Inc.",
    "symbol": "CRMD"
  },
  {
    "name": "Leverage Shares 2X Long CRM Daily ETF",
    "symbol": "CRMG"
  },
  {
    "name": "CRITICAL METALS CORPORATION",
    "symbol": "CRML"
  },
  {
    "name": "CRITICAL METALS CORPORATION C/WTS 31/03/2025 (TO PUR COM)",
    "symbol": "CRMLW"
  },
  {
    "name": "America's Car-Mart",
    "symbol": "CRMT"
  },
  {
    "name": "Cerence Inc.",
    "symbol": "CRNC"
  },
  {
    "name": "Ceragon Networks",
    "symbol": "CRNT"
  },
  {
    "name": "Crinetics Pharmaceuticals Inc.",
    "symbol": "CRNX"
  },
  {
    "name": "Cronos Group Inc.",
    "symbol": "CRON"
  },
  {
    "name": "Crocs",
    "symbol": "CROX"
  },
  {
    "name": "First Trust SkyBridge Crypto Industry and Digital Economy ETF",
    "symbol": "CRPT"
  },
  {
    "name": "Carpenter Technology",
    "symbol": "CRS"
  },
  {
    "name": "YieldMax Short TSLA Option Income Strategy ETF",
    "symbol": "CRSH"
  },
  {
    "name": "CRISPR Therapeutics AG",
    "symbol": "CRSP"
  },
  {
    "name": "Corsair Gaming, Inc.",
    "symbol": "CRSR"
  },
  {
    "name": "Cross Timbers Royalty",
    "symbol": "CRT"
  },
  {
    "name": "XTRACKERS US NATIONAL CRITICAL TECHNOLOGIES ETF",
    "symbol": "CRTC"
  },
  {
    "name": "Criteo SA",
    "symbol": "CRTO"
  },
  {
    "name": "Cirrus Logic",
    "symbol": "CRUS"
  },
  {
    "name": "CorVel",
    "symbol": "CRVL"
  },
  {
    "name": "CervoMed",
    "symbol": "CRVO"
  },
  {
    "name": "Corvus Pharmaceuticals",
    "symbol": "CRVS"
  },
  {
    "name": "CrowdStrike Holdings, Inc.",
    "symbol": "CRWD"
  },
  {
    "name": "GraniteShares 2x Long CRWD Daily ETF",
    "symbol": "CRWL"
  },
  {
    "name": "Crown Crafts",
    "symbol": "CRWS"
  },
  {
    "name": "T-REX 2x Long CRWV Daily Target ETF",
    "symbol": "CRWU"
  },
  {
    "name": "CoreWeave, Inc.",
    "symbol": "CRWV"
  },
  {
    "name": "VictoryShares US Small Cap Volatility Wtd",
    "symbol": "CSA"
  },
  {
    "name": "CLOUDASTRUCTURE INC",
    "symbol": "CSAI"
  },
  {
    "name": "Cosan SA",
    "symbol": "CSAN"
  },
  {
    "name": "VictoryShares US Small Cap High Div Volatility Wtd ETF",
    "symbol": "CSB"
  },
  {
    "name": "Champions Oncology",
    "symbol": "CSBR"
  },
  {
    "name": "COSCIENS Biopharma Inc",
    "symbol": "CSCI"
  },
  {
    "name": "Direxion Daily CSCO Bull 2X Shares",
    "symbol": "CSCL"
  },
  {
    "name": "Cisco",
    "symbol": "CSCO"
  },
  {
    "name": "Direxion Daily CSCO Bear 1X Shares",
    "symbol": "CSCS"
  },
  {
    "name": "Invesco S&P Spin-Off ETF",
    "symbol": "CSD"
  },
  {
    "name": "VictoryShares US Discovery Enhanced Volatility Wtd ETF",
    "symbol": "CSF"
  },
  {
    "name": "CoStar",
    "symbol": "CSGP"
  },
  {
    "name": "CSG Systems International Inc",
    "symbol": "CSGS"
  },
  {
    "name": "Morgan Creek - Exos Active SPAC Arbitrage ETF",
    "symbol": "CSH"
  },
  {
    "name": "NEOS Enhanced Income 1-3 Month T-Bill ETF",
    "symbol": "CSHI"
  },
  {
    "name": "iShares Enhanced Short-Term Bond Active ETF",
    "symbol": "CSHP"
  },
  {
    "name": "Canadian Solar",
    "symbol": "CSIQ"
  },
  {
    "name": "Carlisle",
    "symbol": "CSL"
  },
  {
    "name": "COMPLETE SOLARIA INC C/WTS 31/07/2028 (TO PUR COM)",
    "symbol": "CSLRW"
  },
  {
    "name": "Castlight Health",
    "symbol": "CSLT"
  },
  {
    "name": "ProShares Large Cap Core Plus",
    "symbol": "CSM"
  },
  {
    "name": "CONGRESS SMID GROWTH ETF",
    "symbol": "CSMD"
  },
  {
    "name": "Cohen & Steers Natural Resources Active ETF",
    "symbol": "CSNR"
  },
  {
    "name": "Cohen & Steers Preferred and Income Opportunities Active ETF",
    "symbol": "CSPF"
  },
  {
    "name": "CSP Inc",
    "symbol": "CSPI"
  },
  {
    "name": "Calamos Strategic Total Return Fund",
    "symbol": "CSQ"
  },
  {
    "name": "Centerspace",
    "symbol": "CSR"
  },
  {
    "name": "Cohen & Steers Real Estate Active ETF",
    "symbol": "CSRE"
  },
  {
    "name": "Redbox Entertainment Inc. 22/10/2026 WTS",
    "symbol": "CSSEL"
  },
  {
    "name": "Caesarstone",
    "symbol": "CSTE"
  },
  {
    "name": "Invesco Comstock Contrarian Equity ETF",
    "symbol": "CSTK"
  },
  {
    "name": "Castle Biosciences, Inc.",
    "symbol": "CSTL"
  },
  {
    "name": "Constellium NV",
    "symbol": "CSTM"
  },
  {
    "name": "Carriage",
    "symbol": "CSV"
  },
  {
    "name": "CSW Industrials",
    "symbol": "CSW"
  },
  {
    "name": "Capital Southwest",
    "symbol": "CSWC"
  },
  {
    "name": "CAPITAL SOUTHWEST CORPORATION 7.75% NOTES 01/08/28 USD25",
    "symbol": "CSWCZ"
  },
  {
    "name": "CSX Corp",
    "symbol": "CSX"
  },
  {
    "name": "SIMPLIFY MANAGED FUTURES STRATEGY ETF",
    "symbol": "CTA"
  },
  {
    "name": "EIDP INC USD4.50 CUM PFD NPV",
    "symbol": "CTA-B"
  },
  {
    "name": "Cintas",
    "symbol": "CTAS"
  },
  {
    "name": "Qwest Corporation",
    "symbol": "CTBB"
  },
  {
    "name": "Community",
    "symbol": "CTBI"
  },
  {
    "name": "Qwest Corp",
    "symbol": "CTDD"
  },
  {
    "name": "Global X CleanTech ETF",
    "symbol": "CTEC"
  },
  {
    "name": "Castellan Targeted Equity ETF",
    "symbol": "CTEF"
  },
  {
    "name": "Claritev Corporation",
    "symbol": "CTEV"
  },
  {
    "name": "ProShares S&P Kensho Cleantech ETF",
    "symbol": "CTEX"
  },
  {
    "name": "Contango Ore, Inc.",
    "symbol": "CTGO"
  },
  {
    "name": "Castellan Targeted Income ETF",
    "symbol": "CTIF"
  },
  {
    "name": "Cytek BioSciences",
    "symbol": "CTKB"
  },
  {
    "name": "Cantaloupe Inc.",
    "symbol": "CTLP"
  },
  {
    "name": "Castellum, Inc.",
    "symbol": "CTM"
  },
  {
    "name": "CytomX Therapeutics",
    "symbol": "CTMX"
  },
  {
    "name": "Contineum Therapeutics, INC.",
    "symbol": "CTNM"
  },
  {
    "name": "Cheetah Net Supply Chain Service Inc.",
    "symbol": "CTNT"
  },
  {
    "name": "CTO Realty Growth, Inc.",
    "symbol": "CTO"
  },
  {
    "name": "CITIUS ONCOLOGY INC",
    "symbol": "CTOR"
  },
  {
    "name": "Custom Truck One Source Inc",
    "symbol": "CTOS"
  },
  {
    "name": "Custom Truck One Source Inc Warrant",
    "symbol": "CTOS.WS"
  },
  {
    "name": "Coterra Energy Inc.",
    "symbol": "CTRA"
  },
  {
    "name": "CareTrust",
    "symbol": "CTRE"
  },
  {
    "name": "Centuri",
    "symbol": "CTRI"
  },
  {
    "name": "Castor Maritime, Inc.",
    "symbol": "CTRM"
  },
  {
    "name": "Citi Trends",
    "symbol": "CTRN"
  },
  {
    "name": "CTS Corp",
    "symbol": "CTS"
  },
  {
    "name": "Cognizant Technology Solutions Corp",
    "symbol": "CTSH"
  },
  {
    "name": "Cytosorbents",
    "symbol": "CTSO"
  },
  {
    "name": "Innovid",
    "symbol": "CTV"
  },
  {
    "name": "Innovid WTS 2026/01/12 11.5C",
    "symbol": "CTV.WS"
  },
  {
    "name": "Corteva, Inc.",
    "symbol": "CTVA"
  },
  {
    "name": "CTW Cayman",
    "symbol": "CTW"
  },
  {
    "name": "Cotwo Advisors Physical European Carbon Allowance Trust",
    "symbol": "CTWO"
  },
  {
    "name": "Citius Pharmaceuticals, Inc.",
    "symbol": "CTXR"
  },
  {
    "name": "Lionheart Holdings",
    "symbol": "CUB"
  },
  {
    "name": "Customers Bancorp Inc",
    "symbol": "CUBB"
  },
  {
    "name": "Lionheart Holdings",
    "symbol": "CUBBU"
  },
  {
    "name": "CubeSmart",
    "symbol": "CUBE"
  },
  {
    "name": "Customers",
    "symbol": "CUBI"
  },
  {
    "name": "Lionheart Holdings",
    "symbol": "CUBWU"
  },
  {
    "name": "LIONHEART HOLDINGS C/WTS 01/06/2031(TO PUR COM)",
    "symbol": "CUBWW"
  },
  {
    "name": "Cue Biopharma, Inc.",
    "symbol": "CUE"
  },
  {
    "name": "Carnival PLC",
    "symbol": "CUK"
  },
  {
    "name": "Culp",
    "symbol": "CULP"
  },
  {
    "name": "Cuprina Holdings (Cayman) Limited",
    "symbol": "CUPR"
  },
  {
    "name": "Curbline Properties Corp.",
    "symbol": "CURB"
  },
  {
    "name": "Direxion Daily Healthcare Bull 3X Shares",
    "symbol": "CURE"
  },
  {
    "name": "CuriosityStream Inc.",
    "symbol": "CURI"
  },
  {
    "name": "CuriosityStream Equity Warrant Exp 14th Oct 2025",
    "symbol": "CURIW"
  },
  {
    "name": "CURRENC Group Inc",
    "symbol": "CURR"
  },
  {
    "name": "Torrid Holdings",
    "symbol": "CURV"
  },
  {
    "name": "Curanex Pharmaceuticals",
    "symbol": "CURX"
  },
  {
    "name": "Invesco MSCI Global Timber ETF",
    "symbol": "CUT"
  },
  {
    "name": "Cousins Properties",
    "symbol": "CUZ"
  },
  {
    "name": "CapsoVision, Inc.",
    "symbol": "CV"
  },
  {
    "name": "CureVac B.V.",
    "symbol": "CVAC"
  },
  {
    "name": "Cultivar ETF",
    "symbol": "CVAR"
  },
  {
    "name": "CVB Financial Corp",
    "symbol": "CVBF"
  },
  {
    "name": "Cavco",
    "symbol": "CVCO"
  },
  {
    "name": "Cenovus",
    "symbol": "CVE"
  },
  {
    "name": "Cenovus Energy Inc Warrant",
    "symbol": "CVE.WS"
  },
  {
    "name": "Civeo",
    "symbol": "CVEO"
  },
  {
    "name": "Commercial Vehicle",
    "symbol": "CVGI"
  },
  {
    "name": "Calavo Growers",
    "symbol": "CVGW"
  },
  {
    "name": "CVR Energy Inc",
    "symbol": "CVI"
  },
  {
    "name": "CALVERT INTERNATIONAL RESPONSIBLE INDEX ETF",
    "symbol": "CVIE"
  },
  {
    "name": "Churchill Capital Corp VII Warrant",
    "symbol": "CVIIW"
  },
  {
    "name": "Cadrenal Therapeutics, Inc.",
    "symbol": "CVKD"
  },
  {
    "name": "CALVERT US LARGE-CAP CORE RESPONSIBLE INDEX ETF",
    "symbol": "CVLC"
  },
  {
    "name": "Covenant Logistics Grouo Inc",
    "symbol": "CVLG"
  },
  {
    "name": "CommVault",
    "symbol": "CVLT"
  },
  {
    "name": "CEL-SCI Corp",
    "symbol": "CVM"
  },
  {
    "name": "CALVERT US MID-CAP CORE RESPONSIBLE INDEX ETF",
    "symbol": "CVMC"
  },
  {
    "name": "Carvana Co.",
    "symbol": "CVNA"
  },
  {
    "name": "Defiance Daily Target 2X Long CVNA ETF",
    "symbol": "CVNX"
  },
  {
    "name": "YIELDMAX CVNA OPTION INCOME STRATEGY ETF",
    "symbol": "CVNY"
  },
  {
    "name": "Chicago Rivet & Machine",
    "symbol": "CVR"
  },
  {
    "name": "Madison Covered Call ETF",
    "symbol": "CVRD"
  },
  {
    "name": "CALAMOS CONVERTIBLE EQUITY ALTERNATIVE ETF",
    "symbol": "CVRT"
  },
  {
    "name": "CVRx, Inc.",
    "symbol": "CVRX"
  },
  {
    "name": "CVS Health",
    "symbol": "CVS"
  },
  {
    "name": "CALVERT ULTRA-SHORT INVESTMENT GRADE ETF",
    "symbol": "CVSB"
  },
  {
    "name": "CALVERT US SELECT EQUITY ETF",
    "symbol": "CVSE"
  },
  {
    "name": "CPI Aerostructures",
    "symbol": "CVU"
  },
  {
    "name": "CVD Equipment",
    "symbol": "CVV"
  },
  {
    "name": "Chevron",
    "symbol": "CVX"
  },
  {
    "name": "Invesco Zacks Multi-Asset Income ETF",
    "symbol": "CVY"
  },
  {
    "name": "Curtiss-Wright",
    "symbol": "CW"
  },
  {
    "name": "Clearwater Analytics Holdings, Inc.",
    "symbol": "CWAN"
  },
  {
    "name": "SPDR Bloomberg Convertible Securities ETF",
    "symbol": "CWB"
  },
  {
    "name": "Community West Bank",
    "symbol": "CWBC"
  },
  {
    "name": "Consolidated Water",
    "symbol": "CWCO"
  },
  {
    "name": "CaliberCos Inc.",
    "symbol": "CWD"
  },
  {
    "name": "Direxion Daily CSI China Internet Index Bull 2x Shares",
    "symbol": "CWEB"
  },
  {
    "name": "Clayton Williams",
    "symbol": "CWEI"
  },
  {
    "name": "Clearway Energy Inc",
    "symbol": "CWEN"
  },
  {
    "name": "Clearway Energy Inc Class A",
    "symbol": "CWEN.A"
  },
  {
    "name": "Camping World Holdings Inc.",
    "symbol": "CWH"
  },
  {
    "name": "SPDR MSCI ACWI ex-US ETF",
    "symbol": "CWI"
  },
  {
    "name": "Cushman & Wakefield Plc",
    "symbol": "CWK"
  },
  {
    "name": "AdvisorShares Focused Equity ETF",
    "symbol": "CWS"
  },
  {
    "name": "Casella Waste",
    "symbol": "CWST"
  },
  {
    "name": "California Water Service",
    "symbol": "CWT"
  },
  {
    "name": "Tradr 2X Long CRWV Daily ETF",
    "symbol": "CWVX"
  },
  {
    "name": "Cemex SAB de CV",
    "symbol": "CX"
  },
  {
    "name": "CXApp",
    "symbol": "CXAI"
  },
  {
    "name": "KINS TECHNOLOGY GROUP INC C/WTS(TO PUR COM)",
    "symbol": "CXAIW"
  },
  {
    "name": "China XD Plastics",
    "symbol": "CXDC"
  },
  {
    "name": "CREXENDO INC",
    "symbol": "CXDO"
  },
  {
    "name": "MFS High Income Municipal Trust",
    "symbol": "CXE"
  },
  {
    "name": "MFS Investment Grade Municipal Trust",
    "symbol": "CXH"
  },
  {
    "name": "Sprinklr, Inc.",
    "symbol": "CXM"
  },
  {
    "name": "Teucrium 2x Daily Corn Etf",
    "symbol": "CXRN"
  },
  {
    "name": "WisdomTree China ex-State-Owned Enterprises Fund",
    "symbol": "CXSE"
  },
  {
    "name": "Crane NXT",
    "symbol": "CXT"
  },
  {
    "name": "CoreCivic, Inc",
    "symbol": "CXW"
  },
  {
    "name": "Cybin Inc",
    "symbol": "CYBN"
  },
  {
    "name": "CyberArk",
    "symbol": "CYBR"
  },
  {
    "name": "Cyclacel Pharmaceuticals",
    "symbol": "CYCC"
  },
  {
    "name": "Cyclacel Pharmaceuticals",
    "symbol": "CYCCP"
  },
  {
    "name": "Cyclerion Therapeutics, Inc.",
    "symbol": "CYCN"
  },
  {
    "name": "Cycurion",
    "symbol": "CYCU"
  },
  {
    "name": "Western Acquisition Ventures Corp Warrant",
    "symbol": "CYCUW"
  },
  {
    "name": "China Yuchai",
    "symbol": "CYD"
  },
  {
    "name": "Community Health",
    "symbol": "CYH"
  },
  {
    "name": "Cyngn Inc",
    "symbol": "CYN"
  },
  {
    "name": "CryoPort",
    "symbol": "CYRX"
  },
  {
    "name": "Cyclo Therapeutics Inc",
    "symbol": "CYTHW"
  },
  {
    "name": "Cytokinetics",
    "symbol": "CYTK"
  },
  {
    "name": "Cyxtera Technologies, Inc. Warrant 2027/09/10 11.5C",
    "symbol": "CYXTW"
  },
  {
    "name": "Invesco Zacks Mid-Cap ETF",
    "symbol": "CZA"
  },
  {
    "name": "THEMES NATURAL MONOPOLY ETF",
    "symbol": "CZAR"
  },
  {
    "name": "Citizens Financial Services Inc",
    "symbol": "CZFS"
  },
  {
    "name": "Citizens & Northern",
    "symbol": "CZNC"
  },
  {
    "name": "Ajax I Warrant 2026/08/26 11.5C",
    "symbol": "CZOO.WS"
  },
  {
    "name": "Caesars Entertainment",
    "symbol": "CZR"
  },
  {
    "name": "Carbon Zero Technologies International Inc.",
    "symbol": "CZTI"
  },
  {
    "name": "Citizens Community",
    "symbol": "CZWI"
  },
  {
    "name": "Dominion Resources",
    "symbol": "D"
  },
  {
    "name": "Digital Asset Acquisition Corp",
    "symbol": "DAAQ"
  },
  {
    "name": "Digital Asset Acquisition Corp.",
    "symbol": "DAAQU"
  },
  {
    "name": "DIGITAL ASSET ACQUISITION CORP. C/WTS 01/04/2030(TO PUR COM)",
    "symbol": "DAAQW"
  },
  {
    "name": "DOUBLELINE ASSET-BACKED SECURITIES ETF",
    "symbol": "DABS"
  },
  {
    "name": "Danaos",
    "symbol": "DAC"
  },
  {
    "name": "Dada Nexus Limited",
    "symbol": "DADA"
  },
  {
    "name": "CID Holdco Inc",
    "symbol": "DAIC"
  },
  {
    "name": "ShoulderUp Technology Acquisition Corp.",
    "symbol": "DAICW"
  },
  {
    "name": "Data I/O",
    "symbol": "DAIO"
  },
  {
    "name": "Daktronics",
    "symbol": "DAKT"
  },
  {
    "name": "Delta Air Lines",
    "symbol": "DAL"
  },
  {
    "name": "First Trust Dorsey Wright DALI Equity ETF",
    "symbol": "DALI"
  },
  {
    "name": "DallasNews Corporation",
    "symbol": "DALN"
  },
  {
    "name": "Dana",
    "symbol": "DAN"
  },
  {
    "name": "Youdao",
    "symbol": "DAO"
  },
  {
    "name": "VanEck Digital Transformation ETF",
    "symbol": "DAPP"
  },
  {
    "name": "FT Vest U.S. Equity Deep Buffer ETF - April",
    "symbol": "DAPR"
  },
  {
    "name": "Darling Ingredients",
    "symbol": "DAR"
  },
  {
    "name": "Dare Bioscience",
    "symbol": "DARE"
  },
  {
    "name": "GRIZZLE GROWTH ETF",
    "symbol": "DARP"
  },
  {
    "name": "DoorDash, Inc.",
    "symbol": "DASH"
  },
  {
    "name": "ProShares Big Data Refiners ETF",
    "symbol": "DAT"
  },
  {
    "name": "DatChat Inc",
    "symbol": "DATS"
  },
  {
    "name": "DatChat, Inc.",
    "symbol": "DATSW"
  },
  {
    "name": "FT Vest U.S. Equity Deep Buffer ETF - August",
    "symbol": "DAUG"
  },
  {
    "name": "Endava Ltd",
    "symbol": "DAVA"
  },
  {
    "name": "Dave Inc",
    "symbol": "DAVE"
  },
  {
    "name": "Dave Inc Warrant",
    "symbol": "DAVEW"
  },
  {
    "name": "Day One Biopharmaceuticals Inc.",
    "symbol": "DAWN"
  },
  {
    "name": "Global X Dax Germany ETF",
    "symbol": "DAX"
  },
  {
    "name": "Dayforce",
    "symbol": "DAY"
  },
  {
    "name": "Deutsche Bank AG",
    "symbol": "DB"
  },
  {
    "name": "Invesco DB Agriculture Fund",
    "symbol": "DBA"
  },
  {
    "name": "Xtrackers MSCI All World ex US Hedged Equity ETF",
    "symbol": "DBAW"
  },
  {
    "name": "Invesco DB Base Metals Fund",
    "symbol": "DBB"
  },
  {
    "name": "Invesco DB Commodity Index Tracking Fund",
    "symbol": "DBC"
  },
  {
    "name": "Diebold Nixdorf",
    "symbol": "DBD"
  },
  {
    "name": "Invesco DB Energy Fund",
    "symbol": "DBE"
  },
  {
    "name": "Xtrackers MSCI EAFE Hedged Equity ETF",
    "symbol": "DBEF"
  },
  {
    "name": "Xtrackers MSCI Emerging Markets Hedged Equity ETF",
    "symbol": "DBEM"
  },
  {
    "name": "Xtrackers MSCI Europe Hedged Equity ETF",
    "symbol": "DBEU"
  },
  {
    "name": "Xtrackers MSCI Eurozone Hedged Equity ETF",
    "symbol": "DBEZ"
  },
  {
    "name": "DIGITAL BRANDS GROUP INC C/WTS CL A 18/05/2026 (TO PUR COM) (P/S)",
    "symbol": "DBGIW"
  },
  {
    "name": "Designer Brands Inc",
    "symbol": "DBI"
  },
  {
    "name": "Xtrackers MSCI Japan Hedged Equity ETF",
    "symbol": "DBJP"
  },
  {
    "name": "Doubleline Opportunistic Credit Fund",
    "symbol": "DBL"
  },
  {
    "name": "iMGP DBi Managed Futures Strategy ETF",
    "symbol": "DBMF"
  },
  {
    "name": "DoubleLine Opportunistic Bond ETF",
    "symbol": "DBND"
  },
  {
    "name": "Invesco DB Oil Fund",
    "symbol": "DBO"
  },
  {
    "name": "Invesco DB Precious Metals Fund",
    "symbol": "DBP"
  },
  {
    "name": "DigitalBridge Group, Inc.",
    "symbol": "DBRG"
  },
  {
    "name": "DBV Technologies SA",
    "symbol": "DBVT"
  },
  {
    "name": "Dropbox Inc.",
    "symbol": "DBX"
  },
  {
    "name": "Dakota Gold Corp",
    "symbol": "DC"
  },
  {
    "name": "Dakota Gold Corp Warrant",
    "symbol": "DC.WS"
  },
  {
    "name": "Docebo Inc.",
    "symbol": "DCBO"
  },
  {
    "name": "Docgo Inc",
    "symbol": "DCGO"
  },
  {
    "name": "Donaldson",
    "symbol": "DCI"
  },
  {
    "name": "DoubleLine Commodity Strategy ETF",
    "symbol": "DCMT"
  },
  {
    "name": "Ducommun",
    "symbol": "DCO"
  },
  {
    "name": "Dime Community Bancshares",
    "symbol": "DCOM"
  },
  {
    "name": "DIME COMMUNITY BANCSHARES INC. 9.000% NTS 15/07/2034 USD 25",
    "symbol": "DCOMG"
  },
  {
    "name": "Dime Community Bancshares, Inc. Preferred Stock",
    "symbol": "DCOMP"
  },
  {
    "name": "Dimensional US Core Equity 1 ETF",
    "symbol": "DCOR"
  },
  {
    "name": "DCP Midstream Partners LP",
    "symbol": "DCP"
  },
  {
    "name": "Decarbonization Plus Acquisition Corporation III",
    "symbol": "DCRCU"
  },
  {
    "name": "DOUBLELINE COMMERCIAL REAL ESTATE ETF",
    "symbol": "DCRE"
  },
  {
    "name": "DELCATH SYSTEMS INC",
    "symbol": "DCTH"
  },
  {
    "name": "DuPont de Nemours Inc",
    "symbol": "DD"
  },
  {
    "name": "DDC Enterprise",
    "symbol": "DDC"
  },
  {
    "name": "3D Systems",
    "symbol": "DDD"
  },
  {
    "name": "FT Vest U.S. Equity Deep Buffer ETF - December",
    "symbol": "DDEC"
  },
  {
    "name": "Innovator Equity Dual Directional 15 Buffer ETF - July",
    "symbol": "DDFL"
  },
  {
    "name": "DoubleDown Interactive",
    "symbol": "DDI"
  },
  {
    "name": "First Trust Dorsey Wright Momentum & Dividend ETF",
    "symbol": "DDIV"
  },
  {
    "name": "Dingdong (Cayman) Limited",
    "symbol": "DDL"
  },
  {
    "name": "WisdomTree Dynamic International SmallCap Equity Fund",
    "symbol": "DDLS"
  },
  {
    "name": "ProShares Ultra Dow30",
    "symbol": "DDM"
  },
  {
    "name": "Datadog",
    "symbol": "DDOG"
  },
  {
    "name": "Dillard's",
    "symbol": "DDS"
  },
  {
    "name": "Dillard's Capital Trust I",
    "symbol": "DDT"
  },
  {
    "name": "Innovator Equity Dual Directional 10 Buffer ETF - July",
    "symbol": "DDTL"
  },
  {
    "name": "WisdomTree Dynamic International Equity Fund",
    "symbol": "DDWM"
  },
  {
    "name": "Deere",
    "symbol": "DE"
  },
  {
    "name": "Easterly Government Properties",
    "symbol": "DEA"
  },
  {
    "name": "DIVERSIFIED ENERGY COMPANY PLC",
    "symbol": "DEC"
  },
  {
    "name": "Denali Capital Acquisition Equity Warrant Exp 28 March 2027 Warrant",
    "symbol": "DECAW"
  },
  {
    "name": "Deckers Outdoor",
    "symbol": "DECK"
  },
  {
    "name": "FT Vest U.S. Equity Max Buffer ETF - December",
    "symbol": "DECM"
  },
  {
    "name": "SPDR Galaxy Digital Asset Ecosystem ETF",
    "symbol": "DECO"
  },
  {
    "name": "PGIM S&P 500 Buffer 12 ETF - December",
    "symbol": "DECP"
  },
  {
    "name": "ALLIANZIM U.S. LARGE CAP BUFFER10 DEC ETF",
    "symbol": "DECT"
  },
  {
    "name": "AllianzIM U.S. Equity Buffer15 Uncapped Dec ETF",
    "symbol": "DECU"
  },
  {
    "name": "ALLIANZIM U.S. LARGE CAP BUFFER20 DEC ETF",
    "symbol": "DECW"
  },
  {
    "name": "TrueShares Structured Outcome (December) ETF",
    "symbol": "DECZ"
  },
  {
    "name": "First Trust TCW Securitized Plus ETF",
    "symbol": "DEED"
  },
  {
    "name": "Xtrackers FTSE Developed ex US Multifactor ETF",
    "symbol": "DEEF"
  },
  {
    "name": "Acquirers Small and Micro Deep Value ETF",
    "symbol": "DEEP"
  },
  {
    "name": "Hashdex Bitcoin ETF",
    "symbol": "DEFI"
  },
  {
    "name": "Aptus Deferred Income ETF",
    "symbol": "DEFR"
  },
  {
    "name": "DEFI TECHNOLOGIES INC NEW",
    "symbol": "DEFT"
  },
  {
    "name": "Dimensional Emerging Markets High Profitability ETF",
    "symbol": "DEHP"
  },
  {
    "name": "Douglas Emmett",
    "symbol": "DEI"
  },
  {
    "name": "Dell Technologies Inc.",
    "symbol": "DELL"
  },
  {
    "name": "WisdomTree Emerging Markets High Dividend Fund",
    "symbol": "DEM"
  },
  {
    "name": "Democratic Large Cap Core ETF",
    "symbol": "DEMZ"
  },
  {
    "name": "Denny's",
    "symbol": "DENN"
  },
  {
    "name": "Diageo PLC",
    "symbol": "DEO"
  },
  {
    "name": "Journey Medical Corp",
    "symbol": "DERM"
  },
  {
    "name": "WisdomTree U.S. SmallCap Dividend Fund",
    "symbol": "DES"
  },
  {
    "name": "VanEck Office and Commercial REIT ETF",
    "symbol": "DESK"
  },
  {
    "name": "Despegar.com Corp.",
    "symbol": "DESP"
  },
  {
    "name": "Xtrackers Russell US Multifactor ETF",
    "symbol": "DEUS"
  },
  {
    "name": "DevvStream Corp",
    "symbol": "DEVS"
  },
  {
    "name": "WisdomTree Global High Dividend Fund",
    "symbol": "DEW"
  },
  {
    "name": "Dimensional Emerging Markets ex China Core Equity ETF",
    "symbol": "DEXC"
  },
  {
    "name": "Dimensional U.S. Core Equity 2 ETF",
    "symbol": "DFAC"
  },
  {
    "name": "Dimensional Emerging Core Equity Market ETF",
    "symbol": "DFAE"
  },
  {
    "name": "Dimensional International Core Equity Market ETF",
    "symbol": "DFAI"
  },
  {
    "name": "Dimensional US Real Estate ETF",
    "symbol": "DFAR"
  },
  {
    "name": "Dimensional U.S. Small Cap ETF",
    "symbol": "DFAS"
  },
  {
    "name": "Dimensional U.S. Targeted Value ETF",
    "symbol": "DFAT"
  },
  {
    "name": "Dimensional US Core Equity Market ETF",
    "symbol": "DFAU"
  },
  {
    "name": "World Equity ETF",
    "symbol": "DFAW"
  },
  {
    "name": "Dimensional World ex U.S. Core Equity 2 ETF",
    "symbol": "DFAX"
  },
  {
    "name": "Dimensional California Municipal Bond ETF",
    "symbol": "DFCA"
  },
  {
    "name": "Dimensional Core Fixed Income ETF",
    "symbol": "DFCF"
  },
  {
    "name": "DeFi Dev",
    "symbol": "DFDV"
  },
  {
    "name": "WisdomTree Europe SmallCap Dividend Fund",
    "symbol": "DFE"
  },
  {
    "name": "FT Vest U.S. Equity Deep Buffer ETF - February",
    "symbol": "DFEB"
  },
  {
    "name": "Dimensional Emerging Markets Core Equity 2 ETF",
    "symbol": "DFEM"
  },
  {
    "name": "Direxion Daily Aerospace & Defense Bull 3X Shares",
    "symbol": "DFEN"
  },
  {
    "name": "Dimensional Emerging Markets Value ETF",
    "symbol": "DFEV"
  },
  {
    "name": "Dimensional Global Core Plus Fixed Income ETF",
    "symbol": "DFGP"
  },
  {
    "name": "DIMENSIONAL GLOBAL REAL ESTATE ETF",
    "symbol": "DFGR"
  },
  {
    "name": "Dimensional Global ex US Core Fixed Income ETF",
    "symbol": "DFGX"
  },
  {
    "name": "Dream Finders Homes, Inc.",
    "symbol": "DFH"
  },
  {
    "name": "Dimensional International Core Equity 2 ETF",
    "symbol": "DFIC"
  },
  {
    "name": "FT Vest Bitcoin Strategy & Target Income ETF",
    "symbol": "DFII"
  },
  {
    "name": "Donnelley Financial Solutions, Inc.",
    "symbol": "DFIN"
  },
  {
    "name": "Dimensional Inflation-Protected Securities ETF",
    "symbol": "DFIP"
  },
  {
    "name": "Dimensional International Small Cap ETF",
    "symbol": "DFIS"
  },
  {
    "name": "Dimensional International Value ETF",
    "symbol": "DFIV"
  },
  {
    "name": "WisdomTree Japan SmallCap Dividend Fund",
    "symbol": "DFJ"
  },
  {
    "name": "Dragonfly Energy Holdings Corp.",
    "symbol": "DFLI"
  },
  {
    "name": "Dragonfly Energy Holdings Corp.",
    "symbol": "DFLIW"
  },
  {
    "name": "DIMENSIONAL US LARGE CAP VALUE ETF",
    "symbol": "DFLV"
  },
  {
    "name": "Siren DIVCON Dividend Defender ETF",
    "symbol": "DFND"
  },
  {
    "name": "Davis Select Financial ETF",
    "symbol": "DFNL"
  },
  {
    "name": "Dimensional National Municipal Bond ETF",
    "symbol": "DFNM"
  },
  {
    "name": "Flaherty & Crumrine Dynamic Preferred and Income Fund",
    "symbol": "DFP"
  },
  {
    "name": "DIMENSIONAL GLOBAL SUSTAINABILITY FIXED INCOME ETF",
    "symbol": "DFSB"
  },
  {
    "name": "DEFSEC Technologies Inc.",
    "symbol": "DFSC"
  },
  {
    "name": "DEFSEC Technologies Inc.",
    "symbol": "DFSCW"
  },
  {
    "name": "Dimensional Short-Duration Fixed Income ETF",
    "symbol": "DFSD"
  },
  {
    "name": "DIMENSIONAL EMERGING MARKETS SUSTAINABILITY CORE 1 ETF",
    "symbol": "DFSE"
  },
  {
    "name": "DIMENSIONAL INTERNATIONAL SUSTAINABILITY CORE 1 ETF",
    "symbol": "DFSI"
  },
  {
    "name": "DIMENSIONAL US SUSTAINABILITY CORE 1 ETF",
    "symbol": "DFSU"
  },
  {
    "name": "Dimensional US Small Cap Value ETF",
    "symbol": "DFSV"
  },
  {
    "name": "Dimensional U.S. Equity ETF",
    "symbol": "DFUS"
  },
  {
    "name": "DIMENSIONAL US MARKETWIDE VALUE ETF",
    "symbol": "DFUV"
  },
  {
    "name": "Doubleline Fortune 500 Equal Weight ETF",
    "symbol": "DFVE"
  },
  {
    "name": "US Large Cap Vector ETF",
    "symbol": "DFVX"
  },
  {
    "name": "Dollar General",
    "symbol": "DG"
  },
  {
    "name": "Dimensional Global Credit ETF",
    "symbol": "DGCB"
  },
  {
    "name": "Donegal",
    "symbol": "DGICA"
  },
  {
    "name": "Donegal",
    "symbol": "DGICB"
  },
  {
    "name": "Digi",
    "symbol": "DGII"
  },
  {
    "name": "VanEck Digital India ETF",
    "symbol": "DGIN"
  },
  {
    "name": "Digital Ally",
    "symbol": "DGLY"
  },
  {
    "name": "Diginex Limited",
    "symbol": "DGNX"
  },
  {
    "name": "DB Gold Double Long ETN",
    "symbol": "DGP"
  },
  {
    "name": "WisdomTree Emerging Markets Quality Dividend Growth Fund",
    "symbol": "DGRE"
  },
  {
    "name": "iShares Core Dividend Growth ETF",
    "symbol": "DGRO"
  },
  {
    "name": "WisdomTree U.S. SmallCap Quality Dividend Growth Fund",
    "symbol": "DGRS"
  },
  {
    "name": "WisdomTree U.S. Quality Dividend Growth Fund",
    "symbol": "DGRW"
  },
  {
    "name": "WisdomTree Emerging Markets SmallCap Dividend Fund",
    "symbol": "DGS"
  },
  {
    "name": "SPDR Global Dow ETF",
    "symbol": "DGT"
  },
  {
    "name": "Quest Diagnostics",
    "symbol": "DGX"
  },
  {
    "name": "Digi Power X Inc.",
    "symbol": "DGXX"
  },
  {
    "name": "DB Gold Short ETN",
    "symbol": "DGZ"
  },
  {
    "name": "Definitive Healthcare Corp.",
    "symbol": "DH"
  },
  {
    "name": "DIH HOLDINGS US INC",
    "symbol": "DHAI"
  },
  {
    "name": "DIH HOLDINGS US INC C/WTS 20/04/2028",
    "symbol": "DHAIW"
  },
  {
    "name": "Diversified Healthcare Trust",
    "symbol": "DHC"
  },
  {
    "name": "Diversified Healthcare Trust",
    "symbol": "DHCNI"
  },
  {
    "name": "Diversified Healthcare Trust",
    "symbol": "DHCNL"
  },
  {
    "name": "FT Vest U.S. Equity Quarterly 2.5 to 15 Buffer ETF",
    "symbol": "DHDG"
  },
  {
    "name": "Dreyfus High Yield Strategies Fund",
    "symbol": "DHF"
  },
  {
    "name": "D.R. Horton",
    "symbol": "DHI"
  },
  {
    "name": "Diamond Hill Investment",
    "symbol": "DHIL"
  },
  {
    "name": "Danaher",
    "symbol": "DHR"
  },
  {
    "name": "WisdomTree U.S. High Dividend Fund",
    "symbol": "DHS"
  },
  {
    "name": "DAY HAGAN SMART BUFFER ETF",
    "symbol": "DHSB"
  },
  {
    "name": "DHT Holdings Inc",
    "symbol": "DHT"
  },
  {
    "name": "DHI Group Inc",
    "symbol": "DHX"
  },
  {
    "name": "Credit Suisse High Yield Bond Fund",
    "symbol": "DHY"
  },
  {
    "name": "SPDR Dow Jones Industrial Average ETF Trust",
    "symbol": "DIA"
  },
  {
    "name": "Columbia Diversified Fixed Income Allocation ETF",
    "symbol": "DIAL"
  },
  {
    "name": "Nuveen Dow 30 Dynamic Overwrite Fund",
    "symbol": "DIAX"
  },
  {
    "name": "1stdibs.com Inc.",
    "symbol": "DIBS"
  },
  {
    "name": "Franklin Emerging Market Core Dividend Tilt Index ETF",
    "symbol": "DIEM"
  },
  {
    "name": "PROSHARES ULTRA ENERGY",
    "symbol": "DIG"
  },
  {
    "name": "Dimensional International High Profitability ETF",
    "symbol": "DIHP"
  },
  {
    "name": "WisdomTree International MidCap Dividend Fund",
    "symbol": "DIM"
  },
  {
    "name": "Dine Brands Global",
    "symbol": "DIN"
  },
  {
    "name": "HF Sinclair Corporation",
    "symbol": "DINO"
  },
  {
    "name": "Davis Select International ETF",
    "symbol": "DINT"
  },
  {
    "name": "Diodes",
    "symbol": "DIOD"
  },
  {
    "name": "YieldMax Short NVDA Option Income Strategy ETF",
    "symbol": "DIPS"
  },
  {
    "name": "Walt Disney",
    "symbol": "DIS"
  },
  {
    "name": "Dish Network",
    "symbol": "DISH"
  },
  {
    "name": "YIELDMAX DIS OPTION INCOME STRATEGY ETF",
    "symbol": "DISO"
  },
  {
    "name": "DISTOKEN ACQUISITION CORP ORD USD0.0001 (S/R)",
    "symbol": "DISTR"
  },
  {
    "name": "DISTOKEN ACQUISITION CORP C/WTS 30/11/2027 (TO PUR ORD)",
    "symbol": "DISTW"
  },
  {
    "name": "Dimensional International Small Cap Value ETF",
    "symbol": "DISV"
  },
  {
    "name": "Amcon Distributing",
    "symbol": "DIT"
  },
  {
    "name": "Global X SuperDividend U.S. ETF",
    "symbol": "DIV"
  },
  {
    "name": "iShares Core Dividend ETF",
    "symbol": "DIVB"
  },
  {
    "name": "Altrius Global Dividend ETF",
    "symbol": "DIVD"
  },
  {
    "name": "INVESCO S&P 500 HIGH DIVIDEND GROWERS ETF",
    "symbol": "DIVG"
  },
  {
    "name": "Franklin International Core Dividend Tilt Index ETF",
    "symbol": "DIVI"
  },
  {
    "name": "MADISON DIVIDEND VALUE ETF",
    "symbol": "DIVL"
  },
  {
    "name": "Horizon Dividend Income ETF",
    "symbol": "DIVN"
  },
  {
    "name": "Amplify CWP Enhanced Dividend Income ETF",
    "symbol": "DIVO"
  },
  {
    "name": "Cullen Enhanced Equity Income ETF",
    "symbol": "DIVP"
  },
  {
    "name": "NASDAQ Dividend Achievers",
    "symbol": "DIVQ"
  },
  {
    "name": "SmartETFs Dividend Builder ETF",
    "symbol": "DIVS"
  },
  {
    "name": "Sound Equity Dividend Income ETF",
    "symbol": "DIVY"
  },
  {
    "name": "TrueShares Low Volatility Equity Income ETF",
    "symbol": "DIVZ"
  },
  {
    "name": "FT Vest U.S. Equity Deep Buffer ETF - January",
    "symbol": "DJAN"
  },
  {
    "name": "Daily Journal",
    "symbol": "DJCO"
  },
  {
    "name": "Invesco Dow Jones Industrial Average Dividend ETF",
    "symbol": "DJD"
  },
  {
    "name": "GLOBAL X DOW 30® COVERED CALL ETF",
    "symbol": "DJIA"
  },
  {
    "name": "iPath Bloomberg Commodity Index Total Return ETN",
    "symbol": "DJP"
  },
  {
    "name": "Trump Media & Technology",
    "symbol": "DJT"
  },
  {
    "name": "T-Rex 2X Long DJT Daily Target ETF",
    "symbol": "DJTU"
  },
  {
    "name": "TRUMP MEDIA & TECHNOLOGY GROUP CORP C/WTS 25/03/2029(TO PUR COM)",
    "symbol": "DJTWW"
  },
  {
    "name": "FT Vest U.S. Equity Deep Buffer ETF - July",
    "symbol": "DJUL"
  },
  {
    "name": "FT Vest U.S. Equity Deep Buffer ETF - June",
    "symbol": "DJUN"
  },
  {
    "name": "DJIA 1/100th",
    "symbol": "DJX"
  },
  {
    "name": "Delek US",
    "symbol": "DK"
  },
  {
    "name": "DarkIris Inc.",
    "symbol": "DKI"
  },
  {
    "name": "Delek Logistics Partners LP",
    "symbol": "DKL"
  },
  {
    "name": "DraftKings Inc.",
    "symbol": "DKNG"
  },
  {
    "name": "Dick's Sporting Goods",
    "symbol": "DKS"
  },
  {
    "name": "Dolby Laboratories",
    "symbol": "DLB"
  },
  {
    "name": "DLH Holdings Corp",
    "symbol": "DLHC"
  },
  {
    "name": "Dalu International Group Limited",
    "symbol": "DLHZ"
  },
  {
    "name": "GraniteShares 2x Long DELL Daily ETF",
    "symbol": "DLLL"
  },
  {
    "name": "WisdomTree U.S. LargeCap Dividend Fund",
    "symbol": "DLN"
  },
  {
    "name": "Dynagas LNG Partners LP",
    "symbol": "DLNG"
  },
  {
    "name": "DLocal Limited",
    "symbol": "DLO"
  },
  {
    "name": "Dolphin Entertainment, Inc.",
    "symbol": "DLPN"
  },
  {
    "name": "Digital Realty Trust Inc",
    "symbol": "DLR"
  },
  {
    "name": "WisdomTree International SmallCap Dividend Fund",
    "symbol": "DLS"
  },
  {
    "name": "Duluth",
    "symbol": "DLTH"
  },
  {
    "name": "Dollar Tree",
    "symbol": "DLTR"
  },
  {
    "name": "Deluxe",
    "symbol": "DLX"
  },
  {
    "name": "Delixy Holdings Ltd.",
    "symbol": "DLXY"
  },
  {
    "name": "DoubleLine Yield Opportunities Fund",
    "symbol": "DLY"
  },
  {
    "name": "Desktop Metal Inc",
    "symbol": "DM"
  },
  {
    "name": "Destra Multi Alternative Fund",
    "symbol": "DMA"
  },
  {
    "name": "Drugs Made In America Acquisition Corp",
    "symbol": "DMAA"
  },
  {
    "name": "Drugs Made In America Acquisition Corp",
    "symbol": "DMAAR"
  },
  {
    "name": "Drugs Made in America Acquisition Corp.",
    "symbol": "DMAAU"
  },
  {
    "name": "DiaMedica Therapeutics Inc.",
    "symbol": "DMAC"
  },
  {
    "name": "FT Vest U.S. Equity Deep Buffer ETF - March",
    "symbol": "DMAR"
  },
  {
    "name": "Global X Disruptive Materials ETF",
    "symbol": "DMAT"
  },
  {
    "name": "iShares Large Cap Max Buffer Dec ETF",
    "symbol": "DMAX"
  },
  {
    "name": "FT Vest U.S. Equity Deep Buffer ETF - May",
    "symbol": "DMAY"
  },
  {
    "name": "Dreyfus Municipal Bond Infrastructure Fund Inc",
    "symbol": "DMB"
  },
  {
    "name": "DOUBLELINE MORTGAGE ETF",
    "symbol": "DMBS"
  },
  {
    "name": "Democracy International Fund ETF",
    "symbol": "DMCY"
  },
  {
    "name": "Dorchester Minerals LP",
    "symbol": "DMLP"
  },
  {
    "name": "Western Asset Mortgage Defined Opportunity Fund Inc.",
    "symbol": "DMO"
  },
  {
    "name": "Digimarc",
    "symbol": "DMRC"
  },
  {
    "name": "DoubleLine Multi-Sector Income ETF",
    "symbol": "DMX"
  },
  {
    "name": "iShares ESG Advanced MSCI EAFE ETF",
    "symbol": "DMXF"
  },
  {
    "name": "dMY Technology Group Inc VI",
    "symbol": "DMYS"
  },
  {
    "name": "dMY Squared Technology Group",
    "symbol": "DMYY"
  },
  {
    "name": "dMY Squared Technology Group",
    "symbol": "DMYY.U"
  },
  {
    "name": "dMY Squared Technology Group Warrant",
    "symbol": "DMYY.WS"
  },
  {
    "name": "Ginkgo Bioworks Holdings Inc.",
    "symbol": "DNA"
  },
  {
    "name": "Ginkgo Bioworks Holdings Inc. WTS 2026/08/01 11.5C",
    "symbol": "DNA.WS"
  },
  {
    "name": "Dun & Bradstreet Holdings",
    "symbol": "DNB"
  },
  {
    "name": "WisdomTree Global ex U.S. Quality Dividend Growth Fund",
    "symbol": "DNL"
  },
  {
    "name": "Denali Therapeutics Inc.",
    "symbol": "DNLI"
  },
  {
    "name": "Denison Mines",
    "symbol": "DNN"
  },
  {
    "name": "United States Short Oil Fund",
    "symbol": "DNO"
  },
  {
    "name": "FT Vest U.S. Equity Deep Buffer ETF - November",
    "symbol": "DNOV"
  },
  {
    "name": "NOW Inc",
    "symbol": "DNOW"
  },
  {
    "name": "DNP Select Income Fund",
    "symbol": "DNP"
  },
  {
    "name": "Dianthus Therapeutics Inc.",
    "symbol": "DNTH"
  },
  {
    "name": "Krispy Kreme, Inc.",
    "symbol": "DNUT"
  },
  {
    "name": "Healthpeak Properties, Inc",
    "symbol": "DOC"
  },
  {
    "name": "DigitalOcean Holdings, Inc.",
    "symbol": "DOCN"
  },
  {
    "name": "Docola, Inc.",
    "symbol": "DOCO"
  },
  {
    "name": "Doximity, Inc.",
    "symbol": "DOCS"
  },
  {
    "name": "FT Vest U.S. Equity Deep Buffer ETF - October",
    "symbol": "DOCT"
  },
  {
    "name": "Docusign",
    "symbol": "DOCU"
  },
  {
    "name": "ProShares Short Dow30",
    "symbol": "DOG"
  },
  {
    "name": "FT Vest DJIA Dogs 10 Target Income ETF",
    "symbol": "DOGG"
  },
  {
    "name": "Dogness",
    "symbol": "DOGZ"
  },
  {
    "name": "WisdomTree International LargeCap Dividend Fund",
    "symbol": "DOL"
  },
  {
    "name": "Dole plc",
    "symbol": "DOLE"
  },
  {
    "name": "Dominari Holdings",
    "symbol": "DOMH"
  },
  {
    "name": "Domo Inc.",
    "symbol": "DOMO"
  },
  {
    "name": "WisdomTree U.S. MidCap Dividend Fund",
    "symbol": "DON"
  },
  {
    "name": "BRP Inc.",
    "symbol": "DOOO"
  },
  {
    "name": "Masonite",
    "symbol": "DOOR"
  },
  {
    "name": "Dorman",
    "symbol": "DORM"
  },
  {
    "name": "Douglas Elliman Inc.",
    "symbol": "DOUG"
  },
  {
    "name": "Dover",
    "symbol": "DOV"
  },
  {
    "name": "Dow Chemical",
    "symbol": "DOW"
  },
  {
    "name": "Amdocs",
    "symbol": "DOX"
  },
  {
    "name": "DouYu",
    "symbol": "DOYU"
  },
  {
    "name": "DP Cap Acquisition I Corp",
    "symbol": "DPCS"
  },
  {
    "name": "DP Cap Acquisition Corp I",
    "symbol": "DPCSU"
  },
  {
    "name": "DP Cap Acquisition Corp I Equity Warrants Exp 8th Nov 2026 Warrant",
    "symbol": "DPCSW"
  },
  {
    "name": "Duff & Phelps Global Utility Income",
    "symbol": "DPG"
  },
  {
    "name": "Diamondpeak Holdings Corp.",
    "symbol": "DPHCU"
  },
  {
    "name": "Draganfly Inc",
    "symbol": "DPRO"
  },
  {
    "name": "DecisionPoint Systems, Inc.",
    "symbol": "DPSI"
  },
  {
    "name": "Direxion Daily Regional Banks Bull 3x Shares",
    "symbol": "DPST"
  },
  {
    "name": "Domino's Pizza",
    "symbol": "DPZ"
  },
  {
    "name": "Daqo New",
    "symbol": "DQ"
  },
  {
    "name": "Roundhill China Dragons ETF",
    "symbol": "DRAG"
  },
  {
    "name": "Draco Evolution AI ETF",
    "symbol": "DRAI"
  },
  {
    "name": "YieldMax DKNG Option Income Strategy ETF",
    "symbol": "DRAY"
  },
  {
    "name": "Direct Digital Holdings, Inc.",
    "symbol": "DRCT"
  },
  {
    "name": "DRDGold",
    "symbol": "DRD"
  },
  {
    "name": "ROMAN DBDR ACQUISITION CORP II",
    "symbol": "DRDB"
  },
  {
    "name": "Roman DBDR Acquisition Corp II",
    "symbol": "DRDBU"
  },
  {
    "name": "ROMAN DBDR ACQUISITION CORP II C/WTS 12/12/2031 (TO PUR COM)",
    "symbol": "DRDBW"
  },
  {
    "name": "Themes China Generative Artificial Intelligence ETF",
    "symbol": "DRGN"
  },
  {
    "name": "Diamondrock Hospitality",
    "symbol": "DRH"
  },
  {
    "name": "Darden Restaurants",
    "symbol": "DRI"
  },
  {
    "name": "DarioHealth",
    "symbol": "DRIO"
  },
  {
    "name": "Direxion Daily S&P Oil & Gas Exp. & Prod. Bear 2X Shares",
    "symbol": "DRIP"
  },
  {
    "name": "Global X Autonomous & Electric Vehicles ETF",
    "symbol": "DRIV"
  },
  {
    "name": "Strive U.S. Energy ETF",
    "symbol": "DRLL"
  },
  {
    "name": "Dermata Therapeutics Inc",
    "symbol": "DRMA"
  },
  {
    "name": "Dermata Therapeutics, Inc.",
    "symbol": "DRMAW"
  },
  {
    "name": "Direxion Daily Real Estate Bull 3X Shares",
    "symbol": "DRN"
  },
  {
    "name": "Durect",
    "symbol": "DRRX"
  },
  {
    "name": "Leonardo DRS, Inc.",
    "symbol": "DRS"
  },
  {
    "name": "Aptus Defined Risk ETF",
    "symbol": "DRSK"
  },
  {
    "name": "Alpha Tau Medical",
    "symbol": "DRTS"
  },
  {
    "name": "Alpha Tau Medical Warrant",
    "symbol": "DRTSW"
  },
  {
    "name": "Bright Minds Biosciences Inc",
    "symbol": "DRUG"
  },
  {
    "name": "GRANITESHARES NASDAQ SELECT DISRUPTORS ETF",
    "symbol": "DRUP"
  },
  {
    "name": "Direxion Daily Real Estate Bear 3X Shares",
    "symbol": "DRV"
  },
  {
    "name": "Driven Brands Holdings Inc.",
    "symbol": "DRVN"
  },
  {
    "name": "Discipline Fund ETF",
    "symbol": "DSCF"
  },
  {
    "name": "FT Vest U.S. Equity Deep Buffer ETF - September",
    "symbol": "DSEP"
  },
  {
    "name": "Design Therapeutics, Inc.",
    "symbol": "DSGN"
  },
  {
    "name": "Distribution Solutions Group, Inc.",
    "symbol": "DSGR"
  },
  {
    "name": "Descartes",
    "symbol": "DSGX"
  },
  {
    "name": "iShares ESG MSCI KLD 400 ETF",
    "symbol": "DSI"
  },
  {
    "name": "Daseke, Inc.",
    "symbol": "DSKE"
  },
  {
    "name": "DoubleLine Income Solutions Fund",
    "symbol": "DSL"
  },
  {
    "name": "Dreyfus Strategic Municipal Bond",
    "symbol": "DSM"
  },
  {
    "name": "Distillate Small/Mid Cash Flow ETF",
    "symbol": "DSMC"
  },
  {
    "name": "Viant Technology Inc.",
    "symbol": "DSP"
  },
  {
    "name": "Tema S&P 500 Historical Weight ETF Strategy",
    "symbol": "DSPY"
  },
  {
    "name": "DSS Inc",
    "symbol": "DSS"
  },
  {
    "name": "Distillate U.S. Fundamental Stability & Value ETF",
    "symbol": "DSTL"
  },
  {
    "name": "Distillate International Fundamental Stability & Value ETF",
    "symbol": "DSTX"
  },
  {
    "name": "BlackRock Debt Strategies Fund Inc",
    "symbol": "DSU"
  },
  {
    "name": "Deswell",
    "symbol": "DSWL"
  },
  {
    "name": "Diana Shipping",
    "symbol": "DSX"
  },
  {
    "name": "DIANA SHIPPING INC C/WTS 14/12/2026 (TO PUR COM)",
    "symbol": "DSX.WS"
  },
  {
    "name": "Big Tree Cloud Holdings Ltd",
    "symbol": "DSY"
  },
  {
    "name": "BIG TREE CLOUD HOLDINGS LIMITED C/WTS 07/06/2029 (TO PUR COM)",
    "symbol": "DSYWW"
  },
  {
    "name": "Dynatrace Holdings LLC",
    "symbol": "DT"
  },
  {
    "name": "Sparkline International Intangible Value ETF",
    "symbol": "DTAN"
  },
  {
    "name": "DTE Energy Co",
    "symbol": "DTB"
  },
  {
    "name": "Davis Commodities Limited",
    "symbol": "DTCK"
  },
  {
    "name": "Global X Data Center & Digital Infrastructure ETF",
    "symbol": "DTCR"
  },
  {
    "name": "WisdomTree U.S. Total Dividend Fund",
    "symbol": "DTD"
  },
  {
    "name": "DTE Energy Co",
    "symbol": "DTE"
  },
  {
    "name": "ALPS Disruptive Technologies ETF",
    "symbol": "DTEC"
  },
  {
    "name": "Duff & Phelps Tax-free Income",
    "symbol": "DTF"
  },
  {
    "name": "DTE Energy Co",
    "symbol": "DTG"
  },
  {
    "name": "WisdomTree International High Dividend Fund",
    "symbol": "DTH"
  },
  {
    "name": "Drilling Tools International Corp.",
    "symbol": "DTI"
  },
  {
    "name": "Precision Biosciences Inc",
    "symbol": "DTIL"
  },
  {
    "name": "DT MIDSTREAM INC",
    "symbol": "DTM"
  },
  {
    "name": "Digital Transformation Opportunities Corp",
    "symbol": "DTOCU"
  },
  {
    "name": "First Trust Alerian Disruptive Technology Real Estate ETF",
    "symbol": "DTRE"
  },
  {
    "name": "DT Cloud Star Acquisition Corp",
    "symbol": "DTSQ"
  },
  {
    "name": "DT Cloud Star Acquisition Corp",
    "symbol": "DTSQR"
  },
  {
    "name": "DT Cloud Star Acquisition Corporation",
    "symbol": "DTSQU"
  },
  {
    "name": "Datasea Inc.",
    "symbol": "DTSS"
  },
  {
    "name": "Data Storage Corp.",
    "symbol": "DTST"
  },
  {
    "name": "Data Storage Equity Warrant Exp 13 May 2026",
    "symbol": "DTSTW"
  },
  {
    "name": "DTE Energy Company",
    "symbol": "DTW"
  },
  {
    "name": "Aptus Large Cap Enhanced Yield ETF",
    "symbol": "DUBS"
  },
  {
    "name": "DUET Acquisition Corp",
    "symbol": "DUET"
  },
  {
    "name": "DUET Acquisition Corp",
    "symbol": "DUETU"
  },
  {
    "name": "DUET Acquisition Corp Warrant",
    "symbol": "DUETW"
  },
  {
    "name": "PROSHARES ULTRASHORT ENERGY",
    "symbol": "DUG"
  },
  {
    "name": "Dimensional US High Profitability ETF",
    "symbol": "DUHP"
  },
  {
    "name": "Duke",
    "symbol": "DUK"
  },
  {
    "name": "Duke Energy Corporation",
    "symbol": "DUKB"
  },
  {
    "name": "Ocean Park High Income ETF",
    "symbol": "DUKH"
  },
  {
    "name": "Ocean Park Domestic ETF",
    "symbol": "DUKQ"
  },
  {
    "name": "Ocean Park International ETF",
    "symbol": "DUKX"
  },
  {
    "name": "Ocean Park Diversified Income ETF",
    "symbol": "DUKZ"
  },
  {
    "name": "MICROSECTORS GOLD -3X INVERSE LEVERAGED ETN",
    "symbol": "DULL"
  },
  {
    "name": "Fangdd Network Group",
    "symbol": "DUO"
  },
  {
    "name": "Duolingo, Inc.",
    "symbol": "DUOL"
  },
  {
    "name": "Duos Technologies",
    "symbol": "DUOT"
  },
  {
    "name": "VanEck Durable High Dividend ETF",
    "symbol": "DURA"
  },
  {
    "name": "Davis Select U.S. Equity ETF",
    "symbol": "DUSA"
  },
  {
    "name": "Ultra-Short Fixed Income ETF",
    "symbol": "DUSB"
  },
  {
    "name": "Direxion Daily Industrials Bull 3X Shares",
    "symbol": "DUSL"
  },
  {
    "name": "Direxion Daily Gold Miners Index Bear 2X Shares",
    "symbol": "DUST"
  },
  {
    "name": "DoubleVerify Holdings, Inc.",
    "symbol": "DV"
  },
  {
    "name": "DaVita HealthCare Partners",
    "symbol": "DVA"
  },
  {
    "name": "Brandywine GLOBAL Dynamic US Large Cap Value ETF",
    "symbol": "DVAL"
  },
  {
    "name": "Dynavax",
    "symbol": "DVAX"
  },
  {
    "name": "Dover Motorsports",
    "symbol": "DVD"
  },
  {
    "name": "KINGSBARN DIVIDEND OPPORTUNITY ETF",
    "symbol": "DVDN"
  },
  {
    "name": "WEBs Defined Volatility XLI ETF",
    "symbol": "DVIN"
  },
  {
    "name": "Datavault AI Inc.",
    "symbol": "DVLT"
  },
  {
    "name": "First Trust Dorsey Wright Momentum & Value ETF",
    "symbol": "DVLU"
  },
  {
    "name": "Devon",
    "symbol": "DVN"
  },
  {
    "name": "Touchstone Dividend Select ETF",
    "symbol": "DVND"
  },
  {
    "name": "First Trust Dorsey Wright Momentum & Low Volatility ETF",
    "symbol": "DVOL"
  },
  {
    "name": "WEBS DEFINED VOLATILITY QQQ ETF",
    "symbol": "DVQQ"
  },
  {
    "name": "WEBs Defined Volatility XLRE ETF",
    "symbol": "DVRE"
  },
  {
    "name": "Dolly Varden Silver Corporation",
    "symbol": "DVS"
  },
  {
    "name": "WEBS DEFINED VOLATILITY SPY ETF",
    "symbol": "DVSP"
  },
  {
    "name": "WEBs Defined Volatility XLU ETF",
    "symbol": "DVUT"
  },
  {
    "name": "WEBs Defined Volatility XLB ETF",
    "symbol": "DVXB"
  },
  {
    "name": "WEBs Defined Volatility XLC ETF",
    "symbol": "DVXC"
  },
  {
    "name": "WEBs Defined Volatility XLE ETF",
    "symbol": "DVXE"
  },
  {
    "name": "WEBs Defined Volatility XLF ETF",
    "symbol": "DVXF"
  },
  {
    "name": "WEBs Defined Volatility XLK ETF",
    "symbol": "DVXK"
  },
  {
    "name": "WEBs Defined Volatility XLP ETF",
    "symbol": "DVXP"
  },
  {
    "name": "WEBs Defined Volatility XLV ETF",
    "symbol": "DVXV"
  },
  {
    "name": "WEBs Defined Volatility XLY ETF",
    "symbol": "DVXY"
  },
  {
    "name": "iShares Select Dividend ETF",
    "symbol": "DVY"
  },
  {
    "name": "iShares Asia/Pacific Dividend ETF",
    "symbol": "DVYA"
  },
  {
    "name": "iShares Emerging Markets Dividend ETF",
    "symbol": "DVYE"
  },
  {
    "name": "Digital World Acquisition Corp.",
    "symbol": "DWACU"
  },
  {
    "name": "Invesco Dorsey Wright SmallCap Momentum ETF",
    "symbol": "DWAS"
  },
  {
    "name": "AdvisorShares Dorsey Wright FSM All Cap World ETF",
    "symbol": "DWAW"
  },
  {
    "name": "Arrow DWA Tactical International ETF",
    "symbol": "DWCR"
  },
  {
    "name": "SPDR Dorsey Wright Fixed Income Allocation ETF",
    "symbol": "DWFI"
  },
  {
    "name": "Delwinds Acquisition Corp.",
    "symbol": "DWIN.U"
  },
  {
    "name": "Davis Select Worldwide ETF",
    "symbol": "DWLD"
  },
  {
    "name": "WisdomTree International Equity Fund",
    "symbol": "DWM"
  },
  {
    "name": "WisdomTree International Multifactor Fund",
    "symbol": "DWMF"
  },
  {
    "name": "AdvisorShares Dorsey Wright Short ETF",
    "symbol": "DWSH"
  },
  {
    "name": "Dawson Geophysical",
    "symbol": "DWSN"
  },
  {
    "name": "DOGWOOD THERAPEUTICS INC",
    "symbol": "DWTX"
  },
  {
    "name": "AdvisorShares Dorsey Wright FSM US Core ETF",
    "symbol": "DWUS"
  },
  {
    "name": "SPDR S&P International Dividend ETF",
    "symbol": "DWX"
  },
  {
    "name": "Dynex Capital",
    "symbol": "DX"
  },
  {
    "name": "DXC Technology Company",
    "symbol": "DXC"
  },
  {
    "name": "DexCom",
    "symbol": "DXCM"
  },
  {
    "name": "ProShares UltraShort Dow30",
    "symbol": "DXD"
  },
  {
    "name": "Eason Technology",
    "symbol": "DXF"
  },
  {
    "name": "DeepGreenX (Direct Listing – NASDAQ)",
    "symbol": "DXG"
  },
  {
    "name": "Dimensional International Vector Equity ETF",
    "symbol": "DXIV"
  },
  {
    "name": "WisdomTree Japan Hedged Equity Fund",
    "symbol": "DXJ"
  },
  {
    "name": "Destination XL Group, Inc.",
    "symbol": "DXLG"
  },
  {
    "name": "DXP Enterprises",
    "symbol": "DXPE"
  },
  {
    "name": "Daxor",
    "symbol": "DXR"
  },
  {
    "name": "Decent Holding Inc.",
    "symbol": "DXST"
  },
  {
    "name": "Dimensional US Vector Equity ETF",
    "symbol": "DXUV"
  },
  {
    "name": "Destiny Tech100 Inc",
    "symbol": "DXYZ"
  },
  {
    "name": "Dycom",
    "symbol": "DY"
  },
  {
    "name": "Dyadic International, Inc.",
    "symbol": "DYAI"
  },
  {
    "name": "Dt Cloud Acquisition Corp",
    "symbol": "DYCQ"
  },
  {
    "name": "Dt Cloud Acquisition Corp",
    "symbol": "DYCQR"
  },
  {
    "name": "DT CLOUD ACQUISITION CORP.",
    "symbol": "DYCQU"
  },
  {
    "name": "IDX Dynamic Fixed Income ETF",
    "symbol": "DYFI"
  },
  {
    "name": "LeaderShares Dynamic Yield ETF",
    "symbol": "DYLD"
  },
  {
    "name": "Global X Dow 30 Covered Call & Growth ETF",
    "symbol": "DYLG"
  },
  {
    "name": "Dyne Therapeutics, Inc.",
    "symbol": "DYN"
  },
  {
    "name": "iShares U.S. Equity Factor Rotation Active ETF",
    "symbol": "DYNF"
  },
  {
    "name": "IDX DYNAMIC INNOVATION ETF",
    "symbol": "DYNI"
  },
  {
    "name": "Dynamix Corp",
    "symbol": "DYNX"
  },
  {
    "name": "Dynamix Corporation",
    "symbol": "DYNXU"
  },
  {
    "name": "DYNAMIX CORP C/WTS EXP (TO PUR COM)",
    "symbol": "DYNXW"
  },
  {
    "name": "SGI DYNAMIC TACTICAL ETF",
    "symbol": "DYTA"
  },
  {
    "name": "DB Gold Double Short ETN",
    "symbol": "DZZ"
  },
  {
    "name": "Eni SpA",
    "symbol": "E"
  },
  {
    "name": "Electronic Arts",
    "symbol": "EA"
  },
  {
    "name": "Edify Acquisition Corp.",
    "symbol": "EAC"
  },
  {
    "name": "Edify Acquisition Corp. Warrant",
    "symbol": "EACPW"
  },
  {
    "name": "Wells Fargo Advantage Income Opportunities Fund",
    "symbol": "EAD"
  },
  {
    "name": "Graftech International Ltd.",
    "symbol": "EAF"
  },
  {
    "name": "Pacer Developed Markets Cash Cows Growth Leaders ETF",
    "symbol": "EAFG"
  },
  {
    "name": "iShares ESG Aware U.S. Aggregate Bond ETF",
    "symbol": "EAGG"
  },
  {
    "name": "Eagle Capital Select Equity ETF",
    "symbol": "EAGL"
  },
  {
    "name": "Entergy Arkansas, Inc",
    "symbol": "EAI"
  },
  {
    "name": "INNOVATOR U.S. EQUITY 5 TO 15 BUFFER ETF - QUARTERLY",
    "symbol": "EALT"
  },
  {
    "name": "iShares ESG Aware 80/20 Aggressive Allocation ETF",
    "symbol": "EAOA"
  },
  {
    "name": "iShares ESG Aware 30/70 Conservative Allocation ETF",
    "symbol": "EAOK"
  },
  {
    "name": "iShares ESG Aware 40/60 Moderate Allocation ETF",
    "symbol": "EAOM"
  },
  {
    "name": "iShares ESG Aware 60/40 Balanced Allocation ETF",
    "symbol": "EAOR"
  },
  {
    "name": "Innovator MSCI Emerging Markets Power Buffer ETF - April",
    "symbol": "EAPR"
  },
  {
    "name": "Ellington Residential Mortgage",
    "symbol": "EARN"
  },
  {
    "name": "Xtrackers MSCI EAFE Selection Equity ETF",
    "symbol": "EASG"
  },
  {
    "name": "Brinker",
    "symbol": "EAT"
  },
  {
    "name": "AdvisorShares Restaurant ETF",
    "symbol": "EATZ"
  },
  {
    "name": "Eventbrite Inc.",
    "symbol": "EB"
  },
  {
    "name": "eBay",
    "symbol": "EBAY"
  },
  {
    "name": "Eastern Bankshares Inc",
    "symbol": "EBC"
  },
  {
    "name": "Ennis",
    "symbol": "EBF"
  },
  {
    "name": "THE RBB FUND TRUST LONGVIEW ADVANTAGE ETF",
    "symbol": "EBI"
  },
  {
    "name": "Harbor AlphaEdge Small Cap Earners ETF",
    "symbol": "EBIT"
  },
  {
    "name": "Global X E-commerce ETF",
    "symbol": "EBIZ"
  },
  {
    "name": "Eagle Bancorp Montana",
    "symbol": "EBMT"
  },
  {
    "name": "SPDR Bloomberg Emerging Markets Local Bond ETF",
    "symbol": "EBND"
  },
  {
    "name": "Ebang International Holdings Inc.",
    "symbol": "EBON"
  },
  {
    "name": "Centrais Electricas Brasileiras SA",
    "symbol": "EBR"
  },
  {
    "name": "Centrais Eletricas Brasileiras SA",
    "symbol": "EBR.B"
  },
  {
    "name": "Emergent BioSolutions",
    "symbol": "EBS"
  },
  {
    "name": "Innovator Emerging Markets 10 Buffer ETF - Quarterly",
    "symbol": "EBUF"
  },
  {
    "name": "Ecopetrol SA",
    "symbol": "EC"
  },
  {
    "name": "BLACKROCK ESG CAPITAL ALLOC TERM TR",
    "symbol": "ECAT"
  },
  {
    "name": "ECB Bancorp Inc",
    "symbol": "ECBK"
  },
  {
    "name": "Eagle Point Credit Co LLC",
    "symbol": "ECC"
  },
  {
    "name": "Eagle Point Credit Company Inc.",
    "symbol": "ECC-D"
  },
  {
    "name": "Eagle Point Credit Company Inc.",
    "symbol": "ECCC"
  },
  {
    "name": "EAGLE POINT CREDIT COMPANY INC 8.00 CONV PREF SERIES A",
    "symbol": "ECCF"
  },
  {
    "name": "Eagle Point Credit Company Inc.",
    "symbol": "ECCU"
  },
  {
    "name": "Eagle Point Credit Company Inc",
    "symbol": "ECCV"
  },
  {
    "name": "Eagle Point Credit Company Inc.",
    "symbol": "ECCW"
  },
  {
    "name": "Eagle Point Credit Company Inc.",
    "symbol": "ECCX"
  },
  {
    "name": "ECD Automotive Design Inc.",
    "symbol": "ECDA"
  },
  {
    "name": "ECD Automotive Design Inc.",
    "symbol": "ECDAW"
  },
  {
    "name": "Ellsworth Growth and Income Fund Ltd",
    "symbol": "ECF"
  },
  {
    "name": "Ellsworth Growth and Income Fund Ltd",
    "symbol": "ECF-A"
  },
  {
    "name": "Everus Construction Group, Inc.",
    "symbol": "ECG"
  },
  {
    "name": "iShares MSCI Chile ETF",
    "symbol": "ECH"
  },
  {
    "name": "Ecolab",
    "symbol": "ECL"
  },
  {
    "name": "First Trust EIP Carbon Impact ETF",
    "symbol": "ECLN"
  },
  {
    "name": "EUCLIDEAN FUNDAMENTAL VALUE ETF",
    "symbol": "ECML"
  },
  {
    "name": "iShares MSCI China Small-Cap ETF",
    "symbol": "ECNS"
  },
  {
    "name": "Okeanis Eco Tankers",
    "symbol": "ECO"
  },
  {
    "name": "Columbia Research Enhanced Emerging Economies ETF",
    "symbol": "ECON"
  },
  {
    "name": "Electrocore LLC",
    "symbol": "ECOR"
  },
  {
    "name": "Pacer Emerging Markets Cash Cows 100 ETF",
    "symbol": "ECOW"
  },
  {
    "name": "Encore Capital",
    "symbol": "ECPG"
  },
  {
    "name": "Ecovyst Inc",
    "symbol": "ECVT"
  },
  {
    "name": "ECARX Holdings Inc",
    "symbol": "ECX"
  },
  {
    "name": "ECARX Holdings Inc Warrant",
    "symbol": "ECXWW"
  },
  {
    "name": "Consolidated Edison",
    "symbol": "ED"
  },
  {
    "name": "Edap TMS SA",
    "symbol": "EDAP"
  },
  {
    "name": "Edible Garden AG, Inc.",
    "symbol": "EDBL"
  },
  {
    "name": "Edible Garden AG Equity Warrant Exp 18th Apr 2027",
    "symbol": "EDBLW"
  },
  {
    "name": "Direxion Daily MSCI Emerging Markets Bull 3X Shares",
    "symbol": "EDC"
  },
  {
    "name": "Morgan Stanley Emerging Markets Domestic Fund",
    "symbol": "EDD"
  },
  {
    "name": "Empire District",
    "symbol": "EDE"
  },
  {
    "name": "iShares MSCI Denmark ETF",
    "symbol": "EDEN"
  },
  {
    "name": "Stone Harbor Emerging Markets Income Fund",
    "symbol": "EDF"
  },
  {
    "name": "MRBL Enhanced Equity ETF",
    "symbol": "EDGE"
  },
  {
    "name": "3EDGE Dynamic Fixed Income ETF",
    "symbol": "EDGF"
  },
  {
    "name": "3EDGE Dynamic Hard Assets ETF",
    "symbol": "EDGH"
  },
  {
    "name": "3EDGE Dynamic International Equity ETF",
    "symbol": "EDGI"
  },
  {
    "name": "3EDGE Dynamic US Equity ETF",
    "symbol": "EDGU"
  },
  {
    "name": "Everbright Digital Holding Limited",
    "symbol": "EDHL"
  },
  {
    "name": "Editas Medicine",
    "symbol": "EDIT"
  },
  {
    "name": "SPDR S&P Emerging Markets Dividend ETF",
    "symbol": "EDIV"
  },
  {
    "name": "Edenor S.A.",
    "symbol": "EDN"
  },
  {
    "name": "ALPS Emerging Sector Dividend Dogs ETF",
    "symbol": "EDOG"
  },
  {
    "name": "First Trust Dow 30 Equal Weight ETF",
    "symbol": "EDOW"
  },
  {
    "name": "EuroDry Ltd.",
    "symbol": "EDRY"
  },
  {
    "name": "Edesa Biotech",
    "symbol": "EDSA"
  },
  {
    "name": "Skillful Craftsman Education Technology Ltd.",
    "symbol": "EDTK"
  },
  {
    "name": "New Oriental Education & Technology",
    "symbol": "EDU"
  },
  {
    "name": "EDC Publishing",
    "symbol": "EDUC"
  },
  {
    "name": "Vanguard Extended Duration Treasury ETF",
    "symbol": "EDV"
  },
  {
    "name": "Direxion Daily MSCI Emerging Markets Bear 3X Shares",
    "symbol": "EDZ"
  },
  {
    "name": "Excelerate Energy, Inc.",
    "symbol": "EE"
  },
  {
    "name": "The European Equity Fund Inc",
    "symbol": "EEA"
  },
  {
    "name": "Euronet",
    "symbol": "EEFT"
  },
  {
    "name": "Elite Education Group International Ltd",
    "symbol": "EEIQ"
  },
  {
    "name": "Invesco S&P Emerging Markets Low Volatility ETF",
    "symbol": "EELV"
  },
  {
    "name": "iShares MSCI Emerging Markets ETF",
    "symbol": "EEM"
  },
  {
    "name": "iShares MSCI Emerging Markets Asia ETF",
    "symbol": "EEMA"
  },
  {
    "name": "Invesco S&P Emerging Markets Momentum ETF",
    "symbol": "EEMO"
  },
  {
    "name": "iShares MSCI Emerging Markets Small-Cap ETF",
    "symbol": "EEMS"
  },
  {
    "name": "iShares MSCI Emerging Markets Min Vol Factor ETF",
    "symbol": "EEMV"
  },
  {
    "name": "SPDR MSCI Emerging Markets Fossil Fuel Reserves Free ETF",
    "symbol": "EEMX"
  },
  {
    "name": "WisdomTree U.S. SmallCap Fund",
    "symbol": "EES"
  },
  {
    "name": "ProShares Ultra MSCI Emerging Markets",
    "symbol": "EET"
  },
  {
    "name": "ProShares Ether ETF",
    "symbol": "EETH"
  },
  {
    "name": "ProShares UltraShort MSCI Emerging Markets",
    "symbol": "EEV"
  },
  {
    "name": "Emerald Expositions Events Inc.",
    "symbol": "EEX"
  },
  {
    "name": "iShares MSCI EAFE ETF",
    "symbol": "EFA"
  },
  {
    "name": "Invesco MSCI EAFE Income Advantage ETF",
    "symbol": "EFAA"
  },
  {
    "name": "ProShares MSCI EAFE Dividend Growers ETF",
    "symbol": "EFAD"
  },
  {
    "name": "Global X MSCI SuperDividend EAFE ETF",
    "symbol": "EFAS"
  },
  {
    "name": "iShares MSCI EAFE Min Vol Factor ETF",
    "symbol": "EFAV"
  },
  {
    "name": "SPDR MSCI EAFE Fossil Fuel Reserves Free ETF",
    "symbol": "EFAX"
  },
  {
    "name": "Ellington Financial LLC",
    "symbol": "EFC"
  },
  {
    "name": "Ellington Financial Inc.",
    "symbol": "EFC-B"
  },
  {
    "name": "ELLINGTON FINANCIAL INC CUMULATIVE PFD REMBLE FXD RT RESET SR C",
    "symbol": "EFC-C"
  },
  {
    "name": "ELLINGTON FINANCIAL INC 7% SER D CUM PERP RED PFD SHS",
    "symbol": "EFC.PRD"
  },
  {
    "name": "Harbor Osmosis Emerging Markets Resource Efficient ETF",
    "symbol": "EFFE"
  },
  {
    "name": "Harbor Osmosis International Resource Efficient ETF",
    "symbol": "EFFI"
  },
  {
    "name": "iShares MSCI EAFE Growth ETF",
    "symbol": "EFG"
  },
  {
    "name": "SPDR S&P 500 ESG ETF",
    "symbol": "EFIV"
  },
  {
    "name": "iShares MSCI Finland ETF",
    "symbol": "EFNL"
  },
  {
    "name": "ProShares Ultra MSCI EAFE",
    "symbol": "EFO"
  },
  {
    "name": "Energy Focus",
    "symbol": "EFOI"
  },
  {
    "name": "Eaton Vance Senior Floating-Rate Trust",
    "symbol": "EFR"
  },
  {
    "name": "ISHARES ENVIRONMENTAL INFRASTRUCTURE AND INDUSTRIALS ETF",
    "symbol": "EFRA"
  },
  {
    "name": "Enterprise",
    "symbol": "EFSC"
  },
  {
    "name": "Enterprise Financial Services Co",
    "symbol": "EFSCP"
  },
  {
    "name": "1847 Holdings LLC",
    "symbol": "EFSH"
  },
  {
    "name": "Eagle Financial Services, Inc.",
    "symbol": "EFSI"
  },
  {
    "name": "Eaton Vance Floating-Rate Income Trust",
    "symbol": "EFT"
  },
  {
    "name": "ProShares UltraShort MSCI EAFE",
    "symbol": "EFU"
  },
  {
    "name": "iShares MSCI EAFE Value ETF",
    "symbol": "EFV"
  },
  {
    "name": "Equifax",
    "symbol": "EFX"
  },
  {
    "name": "Enerflex Ltd",
    "symbol": "EFXT"
  },
  {
    "name": "ProShares Short MSCI EAFE",
    "symbol": "EFZ"
  },
  {
    "name": "Everest Group",
    "symbol": "EG"
  },
  {
    "name": "eGain",
    "symbol": "EGAN"
  },
  {
    "name": "Eagle",
    "symbol": "EGBN"
  },
  {
    "name": "Enigmatig Limited",
    "symbol": "EGG"
  },
  {
    "name": "NestYield Visionary ETF",
    "symbol": "EGGQ"
  },
  {
    "name": "NESTYIELD TOTAL RETURN GUARD ETF",
    "symbol": "EGGS"
  },
  {
    "name": "NESTYIELD DYNAMIC INCOME SHIELD ETF",
    "symbol": "EGGY"
  },
  {
    "name": "EGH Acquisition Corp",
    "symbol": "EGHA"
  },
  {
    "name": "EGH Acquisition Corp",
    "symbol": "EGHAR"
  },
  {
    "name": "EGH ACQUISITION CORP UNITS CONSISTING 1 CL A ORD SH & 1 RT",
    "symbol": "EGHAU"
  },
  {
    "name": "8x8",
    "symbol": "EGHT"
  },
  {
    "name": "GLOBAL X S&P 500 U.S. REVENUE LEADERS ETF",
    "symbol": "EGLE"
  },
  {
    "name": "Eldorado",
    "symbol": "EGO"
  },
  {
    "name": "EastGroup Properties",
    "symbol": "EGP"
  },
  {
    "name": "VanEck Egypt Index ETF",
    "symbol": "EGPT"
  },
  {
    "name": "ISHARES ESG AWARE MSCI USA GROWTH ETF",
    "symbol": "EGUS"
  },
  {
    "name": "VAALCO Energy Inc",
    "symbol": "EGY"
  },
  {
    "name": "EHang Holdings Ltd",
    "symbol": "EH"
  },
  {
    "name": "Enhabit, Inc.",
    "symbol": "EHAB"
  },
  {
    "name": "Encompass Health Corporation",
    "symbol": "EHC"
  },
  {
    "name": "Eshallgo Inc",
    "symbol": "EHGO"
  },
  {
    "name": "Western Asset Global High Income Fund",
    "symbol": "EHI"
  },
  {
    "name": "EUROHOLDINGS LTD.",
    "symbol": "EHLD"
  },
  {
    "name": "Even Herd Long Short ETF",
    "symbol": "EHLS"
  },
  {
    "name": "eHealth",
    "symbol": "EHTH"
  },
  {
    "name": "Eagle Point Income Company Inc",
    "symbol": "EIC"
  },
  {
    "name": "Eagle Point Income Co Inc.",
    "symbol": "EICA"
  },
  {
    "name": "Eagle Point Income Company Inc.",
    "symbol": "EICB"
  },
  {
    "name": "Eagle Point Income Company Inc",
    "symbol": "EICC"
  },
  {
    "name": "iShares MSCI Indonesia ETF",
    "symbol": "EIDO"
  },
  {
    "name": "Employers",
    "symbol": "EIG"
  },
  {
    "name": "EAGLE POINT INSTITUTIONAL INCOME FD 8.125% SERIES A TERM PREFERRED SHARES",
    "symbol": "EIIA"
  },
  {
    "name": "Eaton Vance Municipal Bond Fund",
    "symbol": "EIM"
  },
  {
    "name": "VanEck Energy Income ETF",
    "symbol": "EINC"
  },
  {
    "name": "FT Energy Income Partners Enhanced Income Etf",
    "symbol": "EIPI"
  },
  {
    "name": "FT ENERGY INCOME PARTNERS STRATEGY ETF",
    "symbol": "EIPX"
  },
  {
    "name": "iShares MSCI Ireland ETF",
    "symbol": "EIRL"
  },
  {
    "name": "iShares MSCI Israel ETF",
    "symbol": "EIS"
  },
  {
    "name": "Edison",
    "symbol": "EIX"
  },
  {
    "name": "Innovator MSCI Emerging Markets Power Buffer ETF - January",
    "symbol": "EJAN"
  },
  {
    "name": "E-home Service",
    "symbol": "EJH"
  },
  {
    "name": "Innovator MSCI Emerging Markets Power Buffer ETF - July",
    "symbol": "EJUL"
  },
  {
    "name": "First Trust Nasdaq Lux Digital Health Solutions ETF",
    "symbol": "EKG"
  },
  {
    "name": "Ekso Bionics",
    "symbol": "EKSO"
  },
  {
    "name": "Estee Lauder",
    "symbol": "EL"
  },
  {
    "name": "Envela Corporation",
    "symbol": "ELA"
  },
  {
    "name": "PMGC Holdings",
    "symbol": "ELAB"
  },
  {
    "name": "Elanco Animal Health Inc",
    "symbol": "ELAN"
  },
  {
    "name": "Electra Battery Materials Corp",
    "symbol": "ELBM"
  },
  {
    "name": "Entergy Louisiana LLC",
    "symbol": "ELC"
  },
  {
    "name": "EVENTIDE HIGH DIVIDEND ETF",
    "symbol": "ELCV"
  },
  {
    "name": "WisdomTree Emerging Markets Local Debt Fund",
    "symbol": "ELD"
  },
  {
    "name": "Eledon Pharmaceuticals, Inc.",
    "symbol": "ELDN"
  },
  {
    "name": "e.l.f. Beauty Inc.",
    "symbol": "ELF"
  },
  {
    "name": "ALPS Electrification Infrastructure ETF",
    "symbol": "ELFY"
  },
  {
    "name": "DIREXION DAILY LLY BULL 2X SHARES",
    "symbol": "ELIL"
  },
  {
    "name": "DIREXION DAILY LLY BEAR 1X SHARES",
    "symbol": "ELIS"
  },
  {
    "name": "Ellomay Capital",
    "symbol": "ELLO"
  },
  {
    "name": "ELM MARKET NAVIGATOR ETF",
    "symbol": "ELM"
  },
  {
    "name": "Electromed",
    "symbol": "ELMD"
  },
  {
    "name": "Elme Communities",
    "symbol": "ELME"
  },
  {
    "name": "EarthLink",
    "symbol": "ELNK"
  },
  {
    "name": "Eastern International",
    "symbol": "ELOG"
  },
  {
    "name": "Battleshares TSLA vs F ETF",
    "symbol": "ELON"
  },
  {
    "name": "Energy Company of Parana",
    "symbol": "ELP"
  },
  {
    "name": "CIA PARANAENSE DE ENERGIA COPEL SPON ADS EACH REP 4 COM SHS",
    "symbol": "ELPC"
  },
  {
    "name": "eLong Power Holding Ltd",
    "symbol": "ELPW"
  },
  {
    "name": "Ishares ESG Advanced Investment Grade Corporate Bond ETF",
    "symbol": "ELQD"
  },
  {
    "name": "Equity Lifestyle Properties",
    "symbol": "ELS"
  },
  {
    "name": "Electro-Sensors",
    "symbol": "ELSE"
  },
  {
    "name": "Eltek",
    "symbol": "ELTK"
  },
  {
    "name": "Elicio Therapeutics",
    "symbol": "ELTX"
  },
  {
    "name": "Elutia",
    "symbol": "ELUT"
  },
  {
    "name": "Elevance Health",
    "symbol": "ELV"
  },
  {
    "name": "Electrovaya Inc.",
    "symbol": "ELVA"
  },
  {
    "name": "Enliven Treateutics",
    "symbol": "ELVN"
  },
  {
    "name": "Earlyworks",
    "symbol": "ELWS"
  },
  {
    "name": "Smart Share Global Ltd",
    "symbol": "EM"
  },
  {
    "name": "Emera Inc.",
    "symbol": "EMA"
  },
  {
    "name": "eMagin",
    "symbol": "EMAN"
  },
  {
    "name": "iShares J.P. Morgan USD Emerging Markets Bond ETF",
    "symbol": "EMB"
  },
  {
    "name": "Embecta Corp.",
    "symbol": "EMBC"
  },
  {
    "name": "Global X Emerging Markets Bond ETF",
    "symbol": "EMBD"
  },
  {
    "name": "Embark Technology, Inc Warrant 2016/11/10 11.5C",
    "symbol": "EMBKW"
  },
  {
    "name": "GLOBAL X EMERGING MARKETS GREAT CONSUMER ETF",
    "symbol": "EMC"
  },
  {
    "name": "WisdomTree Emerging Markets Corporate Bond Fund",
    "symbol": "EMCB"
  },
  {
    "name": "Embrace Change Acquisition Corp",
    "symbol": "EMCG"
  },
  {
    "name": "Embrace Change Acquisition Corp",
    "symbol": "EMCGR"
  },
  {
    "name": "Embrace Change Acquisition Corp.",
    "symbol": "EMCGU"
  },
  {
    "name": "Embrace Change Acquisition Equity Warrants Exp 17th Mar 2027 Warrant",
    "symbol": "EMCGW"
  },
  {
    "name": "Xtrackers Emerging Markets Carbon Reduction and Climate Improvers ETF",
    "symbol": "EMCR"
  },
  {
    "name": "XTRACKERS MSCI EMERGING MARKETS CLIMATE SELECTION ETF",
    "symbol": "EMCS"
  },
  {
    "name": "Western Asset Emerging Markets Income",
    "symbol": "EMD"
  },
  {
    "name": "FIRST TRUST BLOOMBERG EMERGING MARKET DEMOCRACIES ETF",
    "symbol": "EMDM"
  },
  {
    "name": "ProShares MSCI Emerging Markets Dividend Growers ETF",
    "symbol": "EMDV"
  },
  {
    "name": "EMCOR Group Inc",
    "symbol": "EME"
  },
  {
    "name": "Macquarie Focused Emerging Markets Equity ETF",
    "symbol": "EMEQ"
  },
  {
    "name": "Harbor Emerging Markets Select ETF",
    "symbol": "EMES"
  },
  {
    "name": "Templeton Emerging Markets Fund Inc.",
    "symbol": "EMF"
  },
  {
    "name": "Global X MSCI Next Emerging & Frontier ETF",
    "symbol": "EMFM"
  },
  {
    "name": "ISHARES EMERGING MARKETS EQUITY FACTOR ETF",
    "symbol": "EMGF"
  },
  {
    "name": "SPDR Bloomberg Emerging Markets USD Bond ETF",
    "symbol": "EMHC"
  },
  {
    "name": "iShares J.P. Morgan EM High Yield Bond ETF",
    "symbol": "EMHY"
  },
  {
    "name": "iShares Emerging Markets Infrastructure ETF",
    "symbol": "EMIF"
  },
  {
    "name": "EMCORE Corp",
    "symbol": "EMKR"
  },
  {
    "name": "Eastern",
    "symbol": "EML"
  },
  {
    "name": "VanEck J.P. Morgan EM Local Currency Bond ETF",
    "symbol": "EMLC"
  },
  {
    "name": "FTAC Emerald Acquisition Equity Warrant Exp 19th Oct 2028",
    "symbol": "EMLDW"
  },
  {
    "name": "First Trust North American Energy Infrastructure Fund",
    "symbol": "EMLP"
  },
  {
    "name": "GLOBAL X EMERGING MARKETS ETF",
    "symbol": "EMM"
  },
  {
    "name": "WisdomTree Emerging Markets Multifactor Fund",
    "symbol": "EMMF"
  },
  {
    "name": "Eastman Chemical",
    "symbol": "EMN"
  },
  {
    "name": "PIMCO Enhanced Short Maturity Active ESG ETF",
    "symbol": "EMNT"
  },
  {
    "name": "ClearBridge Energy MLP Opportunity Fund",
    "symbol": "EMO"
  },
  {
    "name": "AB Emerging Markets Opportunities ETF",
    "symbol": "EMOP"
  },
  {
    "name": "First Trust S&P 500 Economic Moat ETF",
    "symbol": "EMOT"
  },
  {
    "name": "Entergy Mississippi, Inc.",
    "symbol": "EMP"
  },
  {
    "name": "Efficient Market Portfolio Plus ETF",
    "symbol": "EMPB"
  },
  {
    "name": "Empro Group Inc.",
    "symbol": "EMPG"
  },
  {
    "name": "Emerging Markets Internet ETF",
    "symbol": "EMQQ"
  },
  {
    "name": "Emerson",
    "symbol": "EMR"
  },
  {
    "name": "Matthews Emerging Markets Sustainable Future Active ETF",
    "symbol": "EMSF"
  },
  {
    "name": "SPDR DoubleLine Emerging Markets Fixed Income ETF",
    "symbol": "EMTL"
  },
  {
    "name": "ProShares Decline of the Retail Store ETF",
    "symbol": "EMTY"
  },
  {
    "name": "EMX Royalty",
    "symbol": "EMX"
  },
  {
    "name": "iShares MSCI Emerging Markets ex China ETF",
    "symbol": "EMXC"
  },
  {
    "name": "iShares ESG Advanced MSCI EM ETF",
    "symbol": "EMXF"
  },
  {
    "name": "Enbridge",
    "symbol": "ENB"
  },
  {
    "name": "Energem Corp",
    "symbol": "ENCPW"
  },
  {
    "name": "Cambria Endowment Style ETF",
    "symbol": "ENDW"
  },
  {
    "name": "Alerian Energy Infrastructure ETF",
    "symbol": "ENFR"
  },
  {
    "name": "Enlightify Inc.",
    "symbol": "ENFY"
  },
  {
    "name": "ENGENE HOLDINGS INC",
    "symbol": "ENGN"
  },
  {
    "name": "Engene Holdings Equity Warrant Exp 31 October 2028",
    "symbol": "ENGNW"
  },
  {
    "name": "Energys Group Limited",
    "symbol": "ENGS"
  },
  {
    "name": "Enersis Chile SA",
    "symbol": "ENIC"
  },
  {
    "name": "Entergy New Orleans Inc",
    "symbol": "ENJ"
  },
  {
    "name": "EnLink Midstream LLC",
    "symbol": "ENLC"
  },
  {
    "name": "Enlight Renewable Energy Ltd.",
    "symbol": "ENLT"
  },
  {
    "name": "Enlivex Therapeutics Ltd.",
    "symbol": "ENLV"
  },
  {
    "name": "Entergy New Orleans, Inc.",
    "symbol": "ENO"
  },
  {
    "name": "iShares MSCI Norway ETF",
    "symbol": "ENOR"
  },
  {
    "name": "Enovis Corporation",
    "symbol": "ENOV"
  },
  {
    "name": "Enphase Energy",
    "symbol": "ENPH"
  },
  {
    "name": "Energizer",
    "symbol": "ENR"
  },
  {
    "name": "EnerSys",
    "symbol": "ENS"
  },
  {
    "name": "Ensysce Biosciences Inc.",
    "symbol": "ENSC"
  },
  {
    "name": "Ensign",
    "symbol": "ENSG"
  },
  {
    "name": "Enanta Pharmaceuticals",
    "symbol": "ENTA"
  },
  {
    "name": "Entegris",
    "symbol": "ENTG"
  },
  {
    "name": "Entero Therapeutics, Inc.",
    "symbol": "ENTO"
  },
  {
    "name": "Entera Bio Ltd.",
    "symbol": "ENTX"
  },
  {
    "name": "Enova",
    "symbol": "ENVA"
  },
  {
    "name": "Enveric Biosciences",
    "symbol": "ENVB"
  },
  {
    "name": "Enovix Corporation",
    "symbol": "ENVX"
  },
  {
    "name": "Enovix Corporation Warrant",
    "symbol": "ENVXW"
  },
  {
    "name": "Eaton Vance New York Municipal Bond Fund",
    "symbol": "ENX"
  },
  {
    "name": "iShares MSCI New Zealand ETF",
    "symbol": "ENZL"
  },
  {
    "name": "INNOVATOR EMERGING MARKETS POWER BUFFER ETF-OCTOBER",
    "symbol": "EOCT"
  },
  {
    "name": "Wells Fargo Global Dividend Opportunity Fund",
    "symbol": "EOD"
  },
  {
    "name": "EOG Resources",
    "symbol": "EOG"
  },
  {
    "name": "Eaton Vance Enhanced Equity Income Fund",
    "symbol": "EOI"
  },
  {
    "name": "Evolus Inc.",
    "symbol": "EOLS"
  },
  {
    "name": "EON RESOURCES INC",
    "symbol": "EONR"
  },
  {
    "name": "EON RESOURCES INC C/WTS 04/02/2026 (TO PUR COM)",
    "symbol": "EONR.WS"
  },
  {
    "name": "Eaton Vance Enhanced Equity Income Fund II",
    "symbol": "EOS"
  },
  {
    "name": "Eos Energy Enterprises Inc.",
    "symbol": "EOSE"
  },
  {
    "name": "EOS ENERGY ENTERPRISES INC C/WTS 17/11/2025(TO PUR COM)",
    "symbol": "EOSEW"
  },
  {
    "name": "Eaton Vance National Municipal Opportunities Trust",
    "symbol": "EOT"
  },
  {
    "name": "Empire Petroleum Corp",
    "symbol": "EP"
  },
  {
    "name": "Enerpac Tool Group",
    "symbol": "EPAC"
  },
  {
    "name": "EPAM Systems Inc",
    "symbol": "EPAM"
  },
  {
    "name": "Edgewell Personal Care",
    "symbol": "EPC"
  },
  {
    "name": "Enterprise Products Partners LP",
    "symbol": "EPD"
  },
  {
    "name": "Harbor Emerging Markets Equity ETF",
    "symbol": "EPEM"
  },
  {
    "name": "iShares MSCI Philippines ETF",
    "symbol": "EPHE"
  },
  {
    "name": "WisdomTree India Earnings Fund",
    "symbol": "EPI"
  },
  {
    "name": "Harbor International Equity ETF",
    "symbol": "EPIN"
  },
  {
    "name": "ESSA Pharma",
    "symbol": "EPIX"
  },
  {
    "name": "Evolution",
    "symbol": "EPM"
  },
  {
    "name": "Harbor Mid Cap Core ETF",
    "symbol": "EPMB"
  },
  {
    "name": "Harbor Mid Cap Value ETF",
    "symbol": "EPMV"
  },
  {
    "name": "iShares MSCI Poland ETF",
    "symbol": "EPOL"
  },
  {
    "name": "Sunrise New Energy",
    "symbol": "EPOW"
  },
  {
    "name": "iShares MSCI Pacific ex Japan ETF",
    "symbol": "EPP"
  },
  {
    "name": "EPR Properties",
    "symbol": "EPR"
  },
  {
    "name": "Innovator S&P Investment Grade Preferred ETF",
    "symbol": "EPRF"
  },
  {
    "name": "Essential Properties Realty Trust Inc.",
    "symbol": "EPRT"
  },
  {
    "name": "Eupraxia Pharmaceuticals",
    "symbol": "EPRX"
  },
  {
    "name": "WisdomTree U.S. LargeCap Fund",
    "symbol": "EPS"
  },
  {
    "name": "Harbor SMID Cap Core ETF",
    "symbol": "EPSB"
  },
  {
    "name": "Epsium Enterprise Ltd.",
    "symbol": "EPSM"
  },
  {
    "name": "Epsilon Energy Ltd.",
    "symbol": "EPSN"
  },
  {
    "name": "Harbor SMID Cap Value ETF",
    "symbol": "EPSV"
  },
  {
    "name": "ISHARES MSCI PERU AND GLOBAL EXPOSURE ETF",
    "symbol": "EPU"
  },
  {
    "name": "ProShares UltraShort FTSE Europe",
    "symbol": "EPV"
  },
  {
    "name": "EPWK Holdings Ltd.",
    "symbol": "EPWK"
  },
  {
    "name": "Equillium Inc.",
    "symbol": "EQ"
  },
  {
    "name": "Invesco Russell 1000 Equal Weight ETF",
    "symbol": "EQAL"
  },
  {
    "name": "Equity Bancshares",
    "symbol": "EQBK"
  },
  {
    "name": "Axa Equitable Holdings",
    "symbol": "EQH"
  },
  {
    "name": "COLUMBIA U.S. EQUITY INCOME ETF",
    "symbol": "EQIN"
  },
  {
    "name": "Equinix",
    "symbol": "EQIX"
  },
  {
    "name": "ALPS Equal Sector Weight ETF",
    "symbol": "EQL"
  },
  {
    "name": "Ishares Msci Emerging Markets Quality Factor Etf",
    "symbol": "EQLT"
  },
  {
    "name": "Equinor ASA",
    "symbol": "EQNR"
  },
  {
    "name": "Diginex Limited Warrants 2025/10/01 11.5C",
    "symbol": "EQOSW"
  },
  {
    "name": "Equity",
    "symbol": "EQR"
  },
  {
    "name": "ProShares Equities for Rising Rates ETF",
    "symbol": "EQRR"
  },
  {
    "name": "EQRX INC C/WTS (TO PUR COM)",
    "symbol": "EQRXW"
  },
  {
    "name": "Equus Total Return",
    "symbol": "EQS"
  },
  {
    "name": "EQT Corp",
    "symbol": "EQT"
  },
  {
    "name": "KOVITZ CORE EQUITY ETF",
    "symbol": "EQTY"
  },
  {
    "name": "EQV VENTURES ACQUISITION CORP",
    "symbol": "EQV"
  },
  {
    "name": "EQV Ventures",
    "symbol": "EQV.U"
  },
  {
    "name": "EQV VENTURES ACQUISITION CORP C/WTS 01/07/2031 (TO PUR COM)",
    "symbol": "EQV.WS"
  },
  {
    "name": "EQV Ventures Acquisition Corp.",
    "symbol": "EQVU"
  },
  {
    "name": "Invesco S&P 100 Equal Weight ETF",
    "symbol": "EQWL"
  },
  {
    "name": "Equinox Gold Corp.",
    "symbol": "EQX"
  },
  {
    "name": "Erasca, Inc.",
    "symbol": "ERAS"
  },
  {
    "name": "Wells Fargo Advantage Multi-Sector Income Fund",
    "symbol": "ERC"
  },
  {
    "name": "ISHARES ENVIRONMENTALLY AWARE REAL ESTATE ETF",
    "symbol": "ERET"
  },
  {
    "name": "Wells Fargo Advantage Utilities and High Income Fund",
    "symbol": "ERH"
  },
  {
    "name": "LM Ericsson Telephone",
    "symbol": "ERIC"
  },
  {
    "name": "Erie Indemnity",
    "symbol": "ERIE"
  },
  {
    "name": "Energy Recovery",
    "symbol": "ERII"
  },
  {
    "name": "Embraer SA",
    "symbol": "ERJ"
  },
  {
    "name": "Eterna Therapeutics Inc.",
    "symbol": "ERNA"
  },
  {
    "name": "Trueshares Active Yield ETF",
    "symbol": "ERNZ"
  },
  {
    "name": "Ero Copper",
    "symbol": "ERO"
  },
  {
    "name": "ERShares NextGen Entrepreneurs ETF",
    "symbol": "ERSX"
  },
  {
    "name": "Invesco MSCI Sustainable Future ETF",
    "symbol": "ERTH"
  },
  {
    "name": "Direxion Daily Energy Bull 2x Shares",
    "symbol": "ERX"
  },
  {
    "name": "Direxion Daily Energy Bear 2x Shares",
    "symbol": "ERY"
  },
  {
    "name": "Eversource",
    "symbol": "ES"
  },
  {
    "name": "ESAB Corporation",
    "symbol": "ESAB"
  },
  {
    "name": "Empire State Realty OP LP",
    "symbol": "ESBA"
  },
  {
    "name": "Escalade",
    "symbol": "ESCA"
  },
  {
    "name": "ESCO Technologies Inc",
    "symbol": "ESE"
  },
  {
    "name": "Euroseas",
    "symbol": "ESEA"
  },
  {
    "name": "Euroseas Ltd",
    "symbol": "ESEAV"
  },
  {
    "name": "FlexShares STOXX US ESG Select Index Fund",
    "symbol": "ESG"
  },
  {
    "name": "iShares ESG Aware MSCI EAFE ETF",
    "symbol": "ESGD"
  },
  {
    "name": "iShares ESG Aware MSCI EM ETF",
    "symbol": "ESGE"
  },
  {
    "name": "FlexShares STOXX Global ESG Select Index Fund",
    "symbol": "ESGG"
  },
  {
    "name": "ESGL HOLDINGS LTD",
    "symbol": "ESGL"
  },
  {
    "name": "ESGL HOLDINGS LTD C/WTS 19/10/28 (TO PUR COM)",
    "symbol": "ESGLW"
  },
  {
    "name": "EnStar Group Ltd",
    "symbol": "ESGRO"
  },
  {
    "name": "Perpetual Non-Cumulative Preferred Share, Series D, Par Value $1.00 Per Share",
    "symbol": "ESGRP"
  },
  {
    "name": "iShares ESG Aware MSCI USA ETF",
    "symbol": "ESGU"
  },
  {
    "name": "Vanguard ESG U.S. Stock ETF",
    "symbol": "ESGV"
  },
  {
    "name": "ESH Acquisition Corp",
    "symbol": "ESHA"
  },
  {
    "name": "ESH Acquisition Corp",
    "symbol": "ESHAR"
  },
  {
    "name": "Element Solutions",
    "symbol": "ESI"
  },
  {
    "name": "SPDR S&P SMALLCAP 600 ESG ETF",
    "symbol": "ESIX"
  },
  {
    "name": "Estrella Immunopharma",
    "symbol": "ESLA"
  },
  {
    "name": "Estrella Immunopharma Inc.",
    "symbol": "ESLAW"
  },
  {
    "name": "Elbit Systems Ltd",
    "symbol": "ESLT"
  },
  {
    "name": "iShares ESG Aware MSCI USA Small-Cap ETF",
    "symbol": "ESML"
  },
  {
    "name": "iShares ESG MSCI USA Min Vol Factor ETF",
    "symbol": "ESMV"
  },
  {
    "name": "Essential 40 Stock ETF",
    "symbol": "ESN"
  },
  {
    "name": "Essent",
    "symbol": "ESNT"
  },
  {
    "name": "Energy Services of America Corp.",
    "symbol": "ESOA"
  },
  {
    "name": "Espey Manufacturing & Electronics",
    "symbol": "ESP"
  },
  {
    "name": "VanEck Video Gaming and eSports ETF",
    "symbol": "ESPO"
  },
  {
    "name": "Esperion Therapeutics",
    "symbol": "ESPR"
  },
  {
    "name": "Esquire Financial Holdings Inc.",
    "symbol": "ESQ"
  },
  {
    "name": "Empire State",
    "symbol": "ESRT"
  },
  {
    "name": "Essex Property",
    "symbol": "ESS"
  },
  {
    "name": "Establishment Labs Holdings Inc.",
    "symbol": "ESTA"
  },
  {
    "name": "Elastic N.V.",
    "symbol": "ESTC"
  },
  {
    "name": "Earthstone",
    "symbol": "ESTE"
  },
  {
    "name": "Energy Transfer LP",
    "symbol": "ET"
  },
  {
    "name": "Eaton Vance Tax-Managed Buy-Write Income Fund",
    "symbol": "ETB"
  },
  {
    "name": "Ethan Allen Interiors",
    "symbol": "ETD"
  },
  {
    "name": "ISHARES BREAKTHROUGH ENVIRONMENTAL SOLUTIONS ETF",
    "symbol": "ETEC"
  },
  {
    "name": "Eaton Vance Tax-Advantaged Global Dividend Income Fund",
    "symbol": "ETG"
  },
  {
    "name": "Grayscale Ethereum Mini Trust ETF",
    "symbol": "ETH"
  },
  {
    "name": "iShares Ethereum Trust ETF",
    "symbol": "ETHA"
  },
  {
    "name": "UltraShort Ether ETF",
    "symbol": "ETHD"
  },
  {
    "name": "Grayscale Ethereum Trust ETF",
    "symbol": "ETHE"
  },
  {
    "name": "Amplify Etho Climate Leadership U.S. ETF",
    "symbol": "ETHO"
  },
  {
    "name": "Ultra Ether ETF",
    "symbol": "ETHT"
  },
  {
    "name": "2X ETHER ETF",
    "symbol": "ETHU"
  },
  {
    "name": "Vaneck Ethereum ETF",
    "symbol": "ETHV"
  },
  {
    "name": "Bitwise Ethereum ETF",
    "symbol": "ETHW"
  },
  {
    "name": "Eaton Vance Risk-Managed Diversified Equity Income Fund",
    "symbol": "ETJ"
  },
  {
    "name": "Eaton Corp PLC",
    "symbol": "ETN"
  },
  {
    "name": "89Bio, Inc.",
    "symbol": "ETNB"
  },
  {
    "name": "Eaton Vance Tax-Advantaged Global Dividend Opportunities Fund",
    "symbol": "ETO"
  },
  {
    "name": "Eton Pharmaceuticals, Inc.",
    "symbol": "ETON"
  },
  {
    "name": "eToro Group Ltd.",
    "symbol": "ETOR"
  },
  {
    "name": "ECOFIN DIGITAL PAYMENTS INFRASTRUCTURE FUND",
    "symbol": "ETPA"
  },
  {
    "name": "T-Rex 2X Inverse Ether Daily Target ETF",
    "symbol": "ETQ"
  },
  {
    "name": "Entergy",
    "symbol": "ETR"
  },
  {
    "name": "Elite Express Holding Inc.",
    "symbol": "ETS"
  },
  {
    "name": "Etsy",
    "symbol": "ETSY"
  },
  {
    "name": "T-Rex 2X Long Ether Daily Target ETF",
    "symbol": "ETU"
  },
  {
    "name": "Eaton Vance Tax-Managed Buy-Write Opportunities Fund",
    "symbol": "ETV"
  },
  {
    "name": "Eaton Vance Tax-Managed Global Buy-Write Opportunities Fund",
    "symbol": "ETW"
  },
  {
    "name": "E2open Parent Holdings, Inc.",
    "symbol": "ETWO"
  },
  {
    "name": "E2open Parent Holdings, Inc. Warrant",
    "symbol": "ETWO.WS"
  },
  {
    "name": "Eaton Vance Municipal Income 2028 Term Trust",
    "symbol": "ETX"
  },
  {
    "name": "Eaton Vance Tax-Managed Diversified Equity Income Fund",
    "symbol": "ETY"
  },
  {
    "name": "ENCORE ENERGY CORP",
    "symbol": "EU"
  },
  {
    "name": "Select STOXX Europe Aerospace & Defense ETF",
    "symbol": "EUAD"
  },
  {
    "name": "EUDA Health Holdings Limited",
    "symbol": "EUDA"
  },
  {
    "name": "EUDA HEALTH HOLDINGS LIMITED C/WTS 24/09/2026 (TO PUR COM)",
    "symbol": "EUDAW"
  },
  {
    "name": "WisdomTree Europe Quality Dividend Growth Fund",
    "symbol": "EUDG"
  },
  {
    "name": "ProShares MSCI Europe Dividend Growers ETF",
    "symbol": "EUDV"
  },
  {
    "name": "iShares MSCI Europe Financials ETF",
    "symbol": "EUFN"
  },
  {
    "name": "ProShares Short MSCI Emerging Markets",
    "symbol": "EUM"
  },
  {
    "name": "ProShares UltraShort Euro",
    "symbol": "EUO"
  },
  {
    "name": "Eureka Acquisition Corp",
    "symbol": "EURK"
  },
  {
    "name": "Eureka Acquisition Corp",
    "symbol": "EURKR"
  },
  {
    "name": "EUREKA ACQUISITION CORP",
    "symbol": "EURKU"
  },
  {
    "name": "Direxion Daily FTSE Europe Bull 3X Shares",
    "symbol": "EURL"
  },
  {
    "name": "iShares MSCI USA Equal Weighted ETF",
    "symbol": "EUSA"
  },
  {
    "name": "iShares ESG Advanced Total USD Bond Market ETF",
    "symbol": "EUSB"
  },
  {
    "name": "Eventide US Market ETF",
    "symbol": "EUSM"
  },
  {
    "name": "EQV VENTURES ACQUISITION CORP. II UNIT (1 ORD CL A & 1/3 WT) 30/06/2032",
    "symbol": "EVAC.U"
  },
  {
    "name": "EQV Ventures Acquisition Corp. II",
    "symbol": "EVACU"
  },
  {
    "name": "DIREXION DAILY ELECTRIC AND AUTONOMOUS VEHICLES BULL 2X SHARES",
    "symbol": "EVAV"
  },
  {
    "name": "Evaxion Biotech A/S",
    "symbol": "EVAX"
  },
  {
    "name": "Entravision",
    "symbol": "EVC"
  },
  {
    "name": "EverCommerce Inc.",
    "symbol": "EVCM"
  },
  {
    "name": "EVe Mobility Acquisition Corp",
    "symbol": "EVE"
  },
  {
    "name": "EVe Mobility Acquisition Corp",
    "symbol": "EVE.U"
  },
  {
    "name": "Eve Mobility Acquisition Corp C/WTS 31/12/2028 (TO PUR COM)",
    "symbol": "EVE.WS"
  },
  {
    "name": "Everquote Inc.",
    "symbol": "EVER"
  },
  {
    "name": "Eve Holding",
    "symbol": "EVEX"
  },
  {
    "name": "Eve Holding Inc C/WTS (TO SUB FOR ORD)",
    "symbol": "EVEX.WS"
  },
  {
    "name": "Eaton Vance Senior Income Trust",
    "symbol": "EVF"
  },
  {
    "name": "Eaton Vance Short Duration Diversified Income Fund",
    "symbol": "EVG"
  },
  {
    "name": "Evogene",
    "symbol": "EVGN"
  },
  {
    "name": "EVgo Inc​.",
    "symbol": "EVGO"
  },
  {
    "name": "EVgo Inc​. Warrant",
    "symbol": "EVGOW"
  },
  {
    "name": "Evolent Health",
    "symbol": "EVH"
  },
  {
    "name": "EATON VANCE HIGH YIELD ETF",
    "symbol": "EVHY"
  },
  {
    "name": "EVI Industries",
    "symbol": "EVI"
  },
  {
    "name": "EATON VANCE INTERMEDIATE MUNICIPAL INCOME ETF",
    "symbol": "EVIM"
  },
  {
    "name": "Eaton Vance Floating Rate ETF",
    "symbol": "EVLN"
  },
  {
    "name": "Ishares Msci Emerging Markets Value Factor Etf",
    "symbol": "EVLU"
  },
  {
    "name": "Evolv Technologies Holdings, Inc.",
    "symbol": "EVLV"
  },
  {
    "name": "Evolv Technologies Holdings, Inc. Warrant",
    "symbol": "EVLVW"
  },
  {
    "name": "Eaton Vance California Municipal Bond Fund",
    "symbol": "EVM"
  },
  {
    "name": "EV Mobility, Inc.",
    "symbol": "EVMO"
  },
  {
    "name": "Invesco Electric Vehicle Metals Commodity Strategy No K-1 ETF",
    "symbol": "EVMT"
  },
  {
    "name": "Eaton Vance Municipal Income Trust",
    "symbol": "EVN"
  },
  {
    "name": "AltShares Event-Driven ETF",
    "symbol": "EVNT"
  },
  {
    "name": "Evotec SE",
    "symbol": "EVO"
  },
  {
    "name": "Evoke Pharma",
    "symbol": "EVOK"
  },
  {
    "name": "Evercore Partners",
    "symbol": "EVR"
  },
  {
    "name": "Evergy, Inc.",
    "symbol": "EVRG"
  },
  {
    "name": "EATON VANCE ULTRA-SHORT INCOME ETF",
    "symbol": "EVSB"
  },
  {
    "name": "Eaton Vance Short Duration Income ETF",
    "symbol": "EVSD"
  },
  {
    "name": "Eaton Vance Short Duration Municipal Income ETF",
    "symbol": "EVSM"
  },
  {
    "name": "Eaton Vance Tax-Advantaged Dividend Income Fund",
    "symbol": "EVT"
  },
  {
    "name": "Evertec",
    "symbol": "EVTC"
  },
  {
    "name": "Vertical Aerospace",
    "symbol": "EVTL"
  },
  {
    "name": "Vertical Aerospace Warrant",
    "symbol": "EVTL.WS"
  },
  {
    "name": "Eaton Vance Total Return Bond ETF",
    "symbol": "EVTR"
  },
  {
    "name": "Envirotech Vehicles Inc.",
    "symbol": "EVTV"
  },
  {
    "name": "ISHARES ESG AWARE MSCI USA VALUE ETF",
    "symbol": "EVUS"
  },
  {
    "name": "Eaton Vance Limited Duration Income Fund",
    "symbol": "EVV"
  },
  {
    "name": "VanEck Environmental Services ETF",
    "symbol": "EVX"
  },
  {
    "name": "Eaton Vance High Income Municipal ETF",
    "symbol": "EVYM"
  },
  {
    "name": "Edwards Lifesciences",
    "symbol": "EW"
  },
  {
    "name": "iShares MSCI Australia ETF",
    "symbol": "EWA"
  },
  {
    "name": "East West",
    "symbol": "EWBC"
  },
  {
    "name": "iShares MSCI Canada ETF",
    "symbol": "EWC"
  },
  {
    "name": "European Wax Center, Inc.",
    "symbol": "EWCZ"
  },
  {
    "name": "iShares MSCI Sweden ETF",
    "symbol": "EWD"
  },
  {
    "name": "iShares MSCI Germany ETF",
    "symbol": "EWG"
  },
  {
    "name": "iShares MSCI Hong Kong ETF",
    "symbol": "EWH"
  },
  {
    "name": "iShares MSCI Italy ETF",
    "symbol": "EWI"
  },
  {
    "name": "iShares MSCI Japan ETF",
    "symbol": "EWJ"
  },
  {
    "name": "iShares MSCI Japan Value ETF",
    "symbol": "EWJV"
  },
  {
    "name": "iShares MSCI Belgium ETF",
    "symbol": "EWK"
  },
  {
    "name": "iShares MSCI Switzerland ETF",
    "symbol": "EWL"
  },
  {
    "name": "iShares MSCI Malaysia ETF",
    "symbol": "EWM"
  },
  {
    "name": "iShares MSCI Netherlands ETF",
    "symbol": "EWN"
  },
  {
    "name": "iShares MSCI Austria ETF",
    "symbol": "EWO"
  },
  {
    "name": "iShares MSCI Spain ETF",
    "symbol": "EWP"
  },
  {
    "name": "iShares MSCI France ETF",
    "symbol": "EWQ"
  },
  {
    "name": "iShares MSCI Singapore ETF",
    "symbol": "EWS"
  },
  {
    "name": "iShares MSCI Taiwan ETF",
    "symbol": "EWT"
  },
  {
    "name": "Edgewise Therapeutics, Inc.",
    "symbol": "EWTX"
  },
  {
    "name": "Ishares MSCI United Kingdom ETF",
    "symbol": "EWU"
  },
  {
    "name": "iShares MSCI United Kingdom Small-Cap ETF",
    "symbol": "EWUS"
  },
  {
    "name": "ProShares UltraShort MSCI Japan",
    "symbol": "EWV"
  },
  {
    "name": "iShares MSCI Mexico ETF",
    "symbol": "EWW"
  },
  {
    "name": "SPDR S&P Emerging Markets SmallCap ETF",
    "symbol": "EWX"
  },
  {
    "name": "iShares MSCI South Korea ETF",
    "symbol": "EWY"
  },
  {
    "name": "iShares MSCI Brazil ETF",
    "symbol": "EWZ"
  },
  {
    "name": "iShares MSCI Brazil Small-Cap ETF",
    "symbol": "EWZS"
  },
  {
    "name": "Exact Sciences",
    "symbol": "EXAS"
  },
  {
    "name": "Exelon",
    "symbol": "EXC"
  },
  {
    "name": "EXPAND ENERGY CORPORATION",
    "symbol": "EXE"
  },
  {
    "name": "EXPAND ENERGY CORPORATION C/WTS 09/02/2026 CL C (TO PUR COM)",
    "symbol": "EXEEL"
  },
  {
    "name": "EXPAND ENERGY CORPORATION C/WTS 01/03/2026 CL A(TO PUR COM)",
    "symbol": "EXEEW"
  },
  {
    "name": "EXPAND ENERGY CORPORATION C/WTS 01/03/2026 CL B (TO PUR COM)",
    "symbol": "EXEEZ"
  },
  {
    "name": "Exelixis",
    "symbol": "EXEL"
  },
  {
    "name": "Expensify",
    "symbol": "EXFY"
  },
  {
    "name": "Eaton Vance Tax-Managed Global Diversified Equity Income Fund",
    "symbol": "EXG"
  },
  {
    "name": "iShares Global Industrials ETF",
    "symbol": "EXI"
  },
  {
    "name": "Endeavour Silver",
    "symbol": "EXK"
  },
  {
    "name": "ExlService",
    "symbol": "EXLS"
  },
  {
    "name": "Exodus Movement, Inc.",
    "symbol": "EXOD"
  },
  {
    "name": "eXoZymes Inc",
    "symbol": "EXOZ"
  },
  {
    "name": "Eagle Materials",
    "symbol": "EXP"
  },
  {
    "name": "Expeditors",
    "symbol": "EXPD"
  },
  {
    "name": "Expedia",
    "symbol": "EXPE"
  },
  {
    "name": "eXp World Holdings, Inc.",
    "symbol": "EXPI"
  },
  {
    "name": "Exponent",
    "symbol": "EXPO"
  },
  {
    "name": "Extra Space Storage",
    "symbol": "EXR"
  },
  {
    "name": "Extreme Networks",
    "symbol": "EXTR"
  },
  {
    "name": "Macquarie Focused International Core ETF",
    "symbol": "EXUS"
  },
  {
    "name": "National Vision",
    "symbol": "EYE"
  },
  {
    "name": "AB CORPORATE BOND ETF",
    "symbol": "EYEG"
  },
  {
    "name": "Cambria Emerging Shareholder Yield ETF",
    "symbol": "EYLD"
  },
  {
    "name": "EyePoint",
    "symbol": "EYPT"
  },
  {
    "name": "iShares MSCI South Africa ETF",
    "symbol": "EZA"
  },
  {
    "name": "Franklin Bitcoin ETF",
    "symbol": "EZBC"
  },
  {
    "name": "Franklin Ethereum Etf",
    "symbol": "EZET"
  },
  {
    "name": "EZGO Technologies Ltd.",
    "symbol": "EZGO"
  },
  {
    "name": "ProShares Ultra MSCI Japan",
    "symbol": "EZJ"
  },
  {
    "name": "WisdomTree U.S. MidCap Fund",
    "symbol": "EZM"
  },
  {
    "name": "EZCORP Inc",
    "symbol": "EZPW"
  },
  {
    "name": "FRANKLIN CRYPTO INDEX ETF",
    "symbol": "EZPZ"
  },
  {
    "name": "iShares MSCI Eurozone ETF",
    "symbol": "EZU"
  },
  {
    "name": "Ford",
    "symbol": "F"
  },
  {
    "name": "FORD MOTOR CO 6.500% NOTES DUE 15/08/2062 USD25",
    "symbol": "F-D"
  },
  {
    "name": "First Advantage Corp.",
    "symbol": "FA"
  },
  {
    "name": "First Trust Alternative Absolute Return Strategy ETF",
    "symbol": "FAAR"
  },
  {
    "name": "DigiAsia",
    "symbol": "FAAS"
  },
  {
    "name": "DIGIASIA CORP C/WTS 07/12/2028 (TO PUR COM)",
    "symbol": "FAASW"
  },
  {
    "name": "First Trust Multi Cap Value AlphaDEX Fund",
    "symbol": "FAB"
  },
  {
    "name": "FACT II ACQUISITION CORP",
    "symbol": "FACT"
  },
  {
    "name": "Freedom Acquisition I Corp.",
    "symbol": "FACT.U"
  },
  {
    "name": "FACT II Acquisition Corp.",
    "symbol": "FACTU"
  },
  {
    "name": "FACT II ACQUISITION CORP C/WTS 26/11/2031 (TO PUR COM)",
    "symbol": "FACTW"
  },
  {
    "name": "First Trust Multi Cap Growth AlphaDEX Fund",
    "symbol": "FAD"
  },
  {
    "name": "First American",
    "symbol": "FAF"
  },
  {
    "name": "First Trust Bloomberg Artificial Intelligence ETF",
    "symbol": "FAI"
  },
  {
    "name": "iShares Fallen Angels USD Bond ETF",
    "symbol": "FALN"
  },
  {
    "name": "Farmmi, Inc.",
    "symbol": "FAMI"
  },
  {
    "name": "First Trust Global Wind Energy ETF",
    "symbol": "FAN"
  },
  {
    "name": "Diamondback",
    "symbol": "FANG"
  },
  {
    "name": "FT Vest U.S. Equity Buffer ETF - April",
    "symbol": "FAPR"
  },
  {
    "name": "Farmer Bros",
    "symbol": "FARM"
  },
  {
    "name": "Frontier Asset Absolute Return ETF",
    "symbol": "FARX"
  },
  {
    "name": "Direxion Daily Financial Bull 3x Shares",
    "symbol": "FAS"
  },
  {
    "name": "Fastenal",
    "symbol": "FAST"
  },
  {
    "name": "Fat Brands Inc",
    "symbol": "FAT"
  },
  {
    "name": "FAT Brands Inc",
    "symbol": "FATAV"
  },
  {
    "name": "FAT Brands Inc",
    "symbol": "FATBB"
  },
  {
    "name": "FAT Brands Inc",
    "symbol": "FATBP"
  },
  {
    "name": "FAT Brands Inc",
    "symbol": "FATBV"
  },
  {
    "name": "FAT Brands Equity Warrants Exp 30th June 2025",
    "symbol": "FATBW"
  },
  {
    "name": "Fate Therapeutics",
    "symbol": "FATE"
  },
  {
    "name": "FatPipe Inc.",
    "symbol": "FATN"
  },
  {
    "name": "FT Vest U.S. Equity Buffer ETF - August",
    "symbol": "FAUG"
  },
  {
    "name": "First Trust Australia AlphaDEX Fund",
    "symbol": "FAUS"
  },
  {
    "name": "Aberdeen Asia-Pacific Income Fund Inc",
    "symbol": "FAX"
  },
  {
    "name": "Direxion Daily Financial Bear 3x Shares",
    "symbol": "FAZ"
  },
  {
    "name": "FaZe Holdings Inc.",
    "symbol": "FAZEW"
  },
  {
    "name": "ProShares S&P 500 Dynamic Buffer ETF",
    "symbol": "FB"
  },
  {
    "name": "Fidelity Blue Chip Growth ETF",
    "symbol": "FBCG"
  },
  {
    "name": "Fidelity Blue Chip Value ETF",
    "symbol": "FBCV"
  },
  {
    "name": "FT Confluence BDC & Specialty Finance Income ETF",
    "symbol": "FBDC"
  },
  {
    "name": "FBS Global Ltd.",
    "symbol": "FBGL"
  },
  {
    "name": "Fortune Brands Home & Security",
    "symbol": "FBIN"
  },
  {
    "name": "Fortress Biotech",
    "symbol": "FBIO"
  },
  {
    "name": "Fortress Biotech Inc Series A P",
    "symbol": "FBIOP"
  },
  {
    "name": "First Business",
    "symbol": "FBIZ"
  },
  {
    "name": "FB Financial Corp",
    "symbol": "FBK"
  },
  {
    "name": "GRANITESHARES 2X LONG META DAILY ETF",
    "symbol": "FBL"
  },
  {
    "name": "FB Bancorp Inc",
    "symbol": "FBLA"
  },
  {
    "name": "FibroBiologics",
    "symbol": "FBLG"
  },
  {
    "name": "First",
    "symbol": "FBNC"
  },
  {
    "name": "Fidelity Total Bond ETF",
    "symbol": "FBND"
  },
  {
    "name": "Fidelity Disruptive Automation ETF",
    "symbol": "FBOT"
  },
  {
    "name": "First BanCorp",
    "symbol": "FBP"
  },
  {
    "name": "Franklin BSP Realty Trust Inc",
    "symbol": "FBRT"
  },
  {
    "name": "Forte BioSciences Inc",
    "symbol": "FBRX"
  },
  {
    "name": "First Trust NYSE Arca Biotechnology Index Fund",
    "symbol": "FBT"
  },
  {
    "name": "Fidelity Wise Origin Bitcoin Fund",
    "symbol": "FBTC"
  },
  {
    "name": "Fidelity Dynamic Buffered Equity ETF",
    "symbol": "FBUF"
  },
  {
    "name": "YIELDMAX META OPTION INCOME STRATEGY ETF",
    "symbol": "FBY"
  },
  {
    "name": "FALCON'S BEYOND GLOBAL, INC",
    "symbol": "FBYD"
  },
  {
    "name": "FALCONS BEYOND GLOBAL INC COM USD0.0001 CLASS A",
    "symbol": "FBYDP"
  },
  {
    "name": "FALCON'S BEYOND GLOBAL INC C/WTS 16/03/26(TO PUR COM)",
    "symbol": "FBYDW"
  },
  {
    "name": "First Trust Brazil AlphaDEX Fund",
    "symbol": "FBZ"
  },
  {
    "name": "Franklin Covey",
    "symbol": "FC"
  },
  {
    "name": "First Trust China AlphaDEX Fund",
    "symbol": "FCA"
  },
  {
    "name": "Falcon Capital Acquisition Corp.",
    "symbol": "FCACU"
  },
  {
    "name": "First Trust California Municipal High income ETF",
    "symbol": "FCAL"
  },
  {
    "name": "First Capital",
    "symbol": "FCAP"
  },
  {
    "name": "First Community Bancshares",
    "symbol": "FCBC"
  },
  {
    "name": "Frontier Asset Core Bond ETF",
    "symbol": "FCBD"
  },
  {
    "name": "First Choice Bancorp",
    "symbol": "FCBP"
  },
  {
    "name": "First Community",
    "symbol": "FCCO"
  },
  {
    "name": "First Trust Income Opportunities ETF",
    "symbol": "FCEF"
  },
  {
    "name": "FuelCell",
    "symbol": "FCEL"
  },
  {
    "name": "First Commonwealth",
    "symbol": "FCF"
  },
  {
    "name": "First Cash",
    "symbol": "FCFS"
  },
  {
    "name": "FIRST TRUST S&P 500 DIVERSIFIED FREE CASH FLOW ETF",
    "symbol": "FCFY"
  },
  {
    "name": "First Trust Natural Gas ETF",
    "symbol": "FCG"
  },
  {
    "name": "Fitness Champs Holdings Limited",
    "symbol": "FCHL"
  },
  {
    "name": "Fidelity Cloud Computing ETF",
    "symbol": "FCLD"
  },
  {
    "name": "FTI Consulting",
    "symbol": "FCN"
  },
  {
    "name": "First Citizens BancShares",
    "symbol": "FCNCA"
  },
  {
    "name": "First Citizens BancShares, Inc",
    "symbol": "FCNCO"
  },
  {
    "name": "First Citizens BancShares Inc (DE)",
    "symbol": "FCNCP"
  },
  {
    "name": "Aberdeen Global Income Fund Inc.",
    "symbol": "FCO"
  },
  {
    "name": "Fidelity MSCI Communication Services Index ETF",
    "symbol": "FCOM"
  },
  {
    "name": "Fidelity Corporate Bond ETF",
    "symbol": "FCOR"
  },
  {
    "name": "Fidelity Stocks For Inflation ETF",
    "symbol": "FCPI"
  },
  {
    "name": "Four Corners Property",
    "symbol": "FCPT"
  },
  {
    "name": "First Eagle Alternative Capital BDC, Inc",
    "symbol": "FCRW"
  },
  {
    "name": "CRESCENT CAPITAL BDC INC 5.00% NOTES DUE 2026",
    "symbol": "FCRX"
  },
  {
    "name": "Federated Hermes Short Duration Corporate ETF",
    "symbol": "FCSH"
  },
  {
    "name": "First Trust Senior Floating Rate Income Fund II",
    "symbol": "FCT"
  },
  {
    "name": "SMI 3Fourteen Full-Cycle Trend ETF",
    "symbol": "FCTE"
  },
  {
    "name": "First Trust Lunt U.S. Factor Rotation ETF",
    "symbol": "FCTR"
  },
  {
    "name": "PINNACLE FOCUSED OPPORTUNITIES ETF",
    "symbol": "FCUS"
  },
  {
    "name": "Focus Universal, Inc.",
    "symbol": "FCUV"
  },
  {
    "name": "First Trust SSI Strategic Convertible Securities ETF",
    "symbol": "FCVT"
  },
  {
    "name": "Freeport-McMoRan",
    "symbol": "FCX"
  },
  {
    "name": "TACTICAL ADVANTAGE ETF",
    "symbol": "FDAT"
  },
  {
    "name": "Fidelity D & D Bancorp, Inc.",
    "symbol": "FDBC"
  },
  {
    "name": "Fidelity Disruptive Communications ETF",
    "symbol": "FDCF"
  },
  {
    "name": "First Trust Stoxx European Select Dividend Index Fund",
    "symbol": "FDD"
  },
  {
    "name": "FT Vest U.S. Equity Buffer ETF - December",
    "symbol": "FDEC"
  },
  {
    "name": "Fidelity Emerging Markets Multifactor ETF",
    "symbol": "FDEM"
  },
  {
    "name": "Fidelity International Multifactor ETF",
    "symbol": "FDEV"
  },
  {
    "name": "Fidelity Disruptive Finance ETF",
    "symbol": "FDFF"
  },
  {
    "name": "American Century Focused Dynamic Growth ETF",
    "symbol": "FDG"
  },
  {
    "name": "Fidelity Digital Health ETF",
    "symbol": "FDHT"
  },
  {
    "name": "Fidelity High Yield Factor ETF",
    "symbol": "FDHY"
  },
  {
    "name": "Fidelity Disruptors ETF",
    "symbol": "FDIF"
  },
  {
    "name": "Fidelity Crypto Industry and Digital Payments ETF",
    "symbol": "FDIG"
  },
  {
    "name": "Fidelity MSCI Consumer Discretionary Index ETF",
    "symbol": "FDIS"
  },
  {
    "name": "MarketDesk Focused U.S. Dividend ETF",
    "symbol": "FDIV"
  },
  {
    "name": "First Trust Morningstar Dividend Leaders Index Fund",
    "symbol": "FDL"
  },
  {
    "name": "Fidelity Low Volatility Factor ETF",
    "symbol": "FDLO"
  },
  {
    "name": "INSPIRE FIDELIS MULTI FACTOR ETF",
    "symbol": "FDLS"
  },
  {
    "name": "First Trust Dow Jones Select MicroCap Index Fund",
    "symbol": "FDM"
  },
  {
    "name": "Federal-Mogul",
    "symbol": "FDML"
  },
  {
    "name": "Fidelity Momentum Factor ETF",
    "symbol": "FDMO"
  },
  {
    "name": "4D Molecular Therapeutics",
    "symbol": "FDMT"
  },
  {
    "name": "First Trust Dow Jones Internet Index Fund",
    "symbol": "FDN"
  },
  {
    "name": "FT Vest Dow Jones Internet & Target Income ETF",
    "symbol": "FDND"
  },
  {
    "name": "First Trust Dow Jones International Internet ETF",
    "symbol": "FDNI"
  },
  {
    "name": "Fresh Del Monte Produce",
    "symbol": "FDP"
  },
  {
    "name": "Fidelity Dividend ETF for Rising Rates",
    "symbol": "FDRR"
  },
  {
    "name": "Fidelity Electric Vehicles and Future Transportation ETF",
    "symbol": "FDRV"
  },
  {
    "name": "FactSet Research",
    "symbol": "FDS"
  },
  {
    "name": "Fifth District Bancorp Inc",
    "symbol": "FDSB"
  },
  {
    "name": "First Trust Developed Markets ex-Us Alphadex Fund",
    "symbol": "FDT"
  },
  {
    "name": "First Trust Developed Markets ex-US Small Cap AlphaDEX Fund",
    "symbol": "FDTS"
  },
  {
    "name": "Fidelity Disruptive Technology ETF",
    "symbol": "FDTX"
  },
  {
    "name": "Fidus Investment",
    "symbol": "FDUS"
  },
  {
    "name": "Fidus Investment Corp",
    "symbol": "FDUSG"
  },
  {
    "name": "Fidus Investment Corp",
    "symbol": "FDUSZ"
  },
  {
    "name": "FEDERATED HERMES U.S. STRATEGIC DIVIDEND ETF",
    "symbol": "FDV"
  },
  {
    "name": "Fidelity High Dividend ETF",
    "symbol": "FDVV"
  },
  {
    "name": "Fidelity Women's Leadership ETF",
    "symbol": "FDWM"
  },
  {
    "name": "FedEx",
    "symbol": "FDX"
  },
  {
    "name": "FirstEnergy",
    "symbol": "FE"
  },
  {
    "name": "Fidelity Enhanced US All-Cap Equity ETF",
    "symbol": "FEAC"
  },
  {
    "name": "5E Advanced Materials Inc",
    "symbol": "FEAM"
  },
  {
    "name": "YIELDMAX DORSEY WRIGHT FEATURED 5 INCOME ETF",
    "symbol": "FEAT"
  },
  {
    "name": "FT Vest US Equity Max Buffer ETF - February",
    "symbol": "FEBM"
  },
  {
    "name": "Fenbo Holdings Limited",
    "symbol": "FEBO"
  },
  {
    "name": "PGIM S&P 500 Buffer 12 ETF - February",
    "symbol": "FEBP"
  },
  {
    "name": "AllianzIM U.S. Large Cap Buffer10 Feb ETF",
    "symbol": "FEBT"
  },
  {
    "name": "AllianzIM US Equity Buffer15 Uncapped Feb ETF",
    "symbol": "FEBU"
  },
  {
    "name": "AllianzIM U.S. Large Cap Buffer20 Feb ETF",
    "symbol": "FEBW"
  },
  {
    "name": "TrueShares Structured Outcome (February) ETF",
    "symbol": "FEBZ"
  },
  {
    "name": "FlexShares ESG & Climate Developed Markets ex-US Core Index Fund",
    "symbol": "FEDM"
  },
  {
    "name": "Four Seasons Education Inc.",
    "symbol": "FEDU"
  },
  {
    "name": "First Eagle Global Equity ETF",
    "symbol": "FEGE"
  },
  {
    "name": "FlexShares ESG & Climate Investment Grade Corporate Core Index Fund",
    "symbol": "FEIG"
  },
  {
    "name": "Frequency Electronics",
    "symbol": "FEIM"
  },
  {
    "name": "FIDELITY ENHANCED LARGE CAP CORE ETF",
    "symbol": "FELC"
  },
  {
    "name": "Franklin",
    "symbol": "FELE"
  },
  {
    "name": "FIDELITY ENHANCED LARGE CAP GROWTH ETF",
    "symbol": "FELG"
  },
  {
    "name": "FIDELITY ENHANCED LARGE CAP VALUE ETF",
    "symbol": "FELV"
  },
  {
    "name": "First Trust Emerging Markets AlphaDEX Fund",
    "symbol": "FEM"
  },
  {
    "name": "First Trust Emerging Markets Local Currency Bond ETF",
    "symbol": "FEMB"
  },
  {
    "name": "Fidelity Enhanced Emerging Markets ETF",
    "symbol": "FEMR"
  },
  {
    "name": "First Trust Emerging Markets Small Cap AlphaDEX Fund",
    "symbol": "FEMS"
  },
  {
    "name": "Femasys Inc",
    "symbol": "FEMY"
  },
  {
    "name": "Fennec Pharmaceuticals Inc.",
    "symbol": "FENC"
  },
  {
    "name": "Phoenix New Media",
    "symbol": "FENG"
  },
  {
    "name": "FIDELITY ENHANCED INTERNATIONAL ETF",
    "symbol": "FENI"
  },
  {
    "name": "Fidelity MSCI Energy Index ETF",
    "symbol": "FENY"
  },
  {
    "name": "First Eagle Overseas Equity ETF",
    "symbol": "FEOE"
  },
  {
    "name": "First Trust Europe AlphaDEX Fund",
    "symbol": "FEP"
  },
  {
    "name": "REX FANG & INNOVATION EQUITY PREMIUM INCOME ETF",
    "symbol": "FEPI"
  },
  {
    "name": "Ferrovial SE",
    "symbol": "FER"
  },
  {
    "name": "Fifth Era Acquisition Corp I",
    "symbol": "FERA"
  },
  {
    "name": "Fifth Era Acquisition Corp I",
    "symbol": "FERAR"
  },
  {
    "name": "Fifth Era Acquisition Corp I",
    "symbol": "FERAU"
  },
  {
    "name": "Ferguson Plc.",
    "symbol": "FERG"
  },
  {
    "name": "FIDELITY ENHANCED SMALL CAP ETF",
    "symbol": "FESM"
  },
  {
    "name": "Forum",
    "symbol": "FET"
  },
  {
    "name": "Fidelity Ethereum Fund",
    "symbol": "FETH"
  },
  {
    "name": "‎FlexShares ESG & Climate US Large Cap Core Index Fund",
    "symbol": "FEUS"
  },
  {
    "name": "First Trust Eurozone AlphaDEX ETF",
    "symbol": "FEUZ"
  },
  {
    "name": "First Trust Large Cap Core AlphaDEX Fund",
    "symbol": "FEX"
  },
  {
    "name": "Fintech Ecosystem Development Corp",
    "symbol": "FEXD"
  },
  {
    "name": "Fintech Ecosystem Development Corp",
    "symbol": "FEXDU"
  },
  {
    "name": "Fintech Ecosystem Development Equity Warrant Exp 1st Apr 2026 Warrant",
    "symbol": "FEXDW"
  },
  {
    "name": "SPDR EURO STOXX 50 ETF",
    "symbol": "FEZ"
  },
  {
    "name": "FutureFuel Corporation",
    "symbol": "FF"
  },
  {
    "name": "First Trust Enhanced Equity Income Fund",
    "symbol": "FFA"
  },
  {
    "name": "Faraday Future Intelligent Electric Inc.",
    "symbol": "FFAI"
  },
  {
    "name": "Faraday Future Intelligent Electric Inc.",
    "symbol": "FFAIW"
  },
  {
    "name": "First",
    "symbol": "FFBC"
  },
  {
    "name": "Flaherty & Crumrine Preferred Securities Income Fund",
    "symbol": "FFC"
  },
  {
    "name": "Fidelity Fundamental Developed International ETF",
    "symbol": "FFDI"
  },
  {
    "name": "FT Vest U.S. Equity Buffer ETF - February",
    "symbol": "FFEB"
  },
  {
    "name": "Fidelity Fundamental Emerging Markets ETF",
    "symbol": "FFEM"
  },
  {
    "name": "Fuxing China Group Limited",
    "symbol": "FFFZ"
  },
  {
    "name": "Fidelity Fundamental Global ex-U.S. ETF",
    "symbol": "FFGX"
  },
  {
    "name": "Flushing",
    "symbol": "FFIC"
  },
  {
    "name": "Faraday Future Intelligent Electric Inc. Warrants 2027/08/28 11.5C",
    "symbol": "FFIEW"
  },
  {
    "name": "First Financial Bankshares",
    "symbol": "FFIN"
  },
  {
    "name": "UVA Unconstrained Medium-Term Fixed Income ETF",
    "symbol": "FFIU"
  },
  {
    "name": "F5 Inc",
    "symbol": "FFIV"
  },
  {
    "name": "Fidelity Fundamental Large Cap Core ETF",
    "symbol": "FFLC"
  },
  {
    "name": "Fidelity Fundamental Large Cap Growth ETF",
    "symbol": "FFLG"
  },
  {
    "name": "The Future Fund Long/Short ETF",
    "symbol": "FFLS"
  },
  {
    "name": "Fidelity Fundamental Large Cap Value ETF",
    "symbol": "FFLV"
  },
  {
    "name": "The Future Fund Active ETF",
    "symbol": "FFND"
  },
  {
    "name": "First Financial Northwest",
    "symbol": "FFNW"
  },
  {
    "name": "FRANKLIN FOCUSED GROWTH ETF",
    "symbol": "FFOG"
  },
  {
    "name": "FUNDX FUTURE FUND OPPORTUNITIES ETF",
    "symbol": "FFOX"
  },
  {
    "name": "Fidelity Fundamental Small-Mid Cap ETF",
    "symbol": "FFSM"
  },
  {
    "name": "Innovator IBD 50 ETF",
    "symbol": "FFTY"
  },
  {
    "name": "Fidelity Managed Futures ETF",
    "symbol": "FFUT"
  },
  {
    "name": "First Foundation",
    "symbol": "FFWM"
  },
  {
    "name": "F&G ANNUITIES & LIFE INC",
    "symbol": "FG"
  },
  {
    "name": "First Guaranty Bancshares",
    "symbol": "FGBI"
  },
  {
    "name": "First Guaranty Bancshares Inc",
    "symbol": "FGBIP"
  },
  {
    "name": "First Trust Dow Jones Global Select Dividend Index Fund",
    "symbol": "FGD"
  },
  {
    "name": "Franklin Responsibly Sourced Gold ETF",
    "symbol": "FGDL"
  },
  {
    "name": "FibroGen",
    "symbol": "FGEN"
  },
  {
    "name": "Fundamental Global",
    "symbol": "FGF"
  },
  {
    "name": "Fundamental Global Inc.",
    "symbol": "FGFPP"
  },
  {
    "name": "FGI Industries Ltd.",
    "symbol": "FGI"
  },
  {
    "name": "FGI Industries Equity Warrant Exp 21st Jan 2027 Warrant",
    "symbol": "FGIWW"
  },
  {
    "name": "Founder Group Ltd",
    "symbol": "FGL"
  },
  {
    "name": "First Trust Germany AlphaDEX Fund",
    "symbol": "FGM"
  },
  {
    "name": "FG MERGER II CORP",
    "symbol": "FGMC"
  },
  {
    "name": "FG MERGER II CORP COM USD0.0001 11/02/2030 (SUBS/RTS)",
    "symbol": "FGMCR"
  },
  {
    "name": "FG Merger Corp.",
    "symbol": "FGMCU"
  },
  {
    "name": "F&G ANNUITIES & LIFE INC 7.95% SNR NTS 15/12/2053 USD25",
    "symbol": "FGN"
  },
  {
    "name": "FG Holdings Limited",
    "symbol": "FGO"
  },
  {
    "name": "FT Vest Growth Strength & Target Income ETF",
    "symbol": "FGSI"
  },
  {
    "name": "Frontier Asset Global Small Cap Equity ETF",
    "symbol": "FGSM"
  },
  {
    "name": "F&G ANNUITIES & LIFE INC 7.300% JR SUBORDINATED NOTES DUE 2065",
    "symbol": "FGSN"
  },
  {
    "name": "First Hawaiian",
    "symbol": "FHB"
  },
  {
    "name": "FT Vest U.S. Equity Quarterly Dynamic Buffer ETF",
    "symbol": "FHDG"
  },
  {
    "name": "Fidelity Hedged Equity ETF",
    "symbol": "FHEQ"
  },
  {
    "name": "Federated Hermes Inc",
    "symbol": "FHI"
  },
  {
    "name": "Fidelity MSCI Health Care Index ETF",
    "symbol": "FHLC"
  },
  {
    "name": "Future Health Esg Corp",
    "symbol": "FHLT"
  },
  {
    "name": "Future Health Esg Corp",
    "symbol": "FHLTU"
  },
  {
    "name": "Future Health Esg Corp Warrant",
    "symbol": "FHLTW"
  },
  {
    "name": "First Horizon National",
    "symbol": "FHN"
  },
  {
    "name": "Foghorn Therapeutics Inc.",
    "symbol": "FHTX"
  },
  {
    "name": "Federated Hermes Short Duration High Yield ETF",
    "symbol": "FHYS"
  },
  {
    "name": "FISERV INC",
    "symbol": "FI"
  },
  {
    "name": "YieldMax Short COIN Option Income Strategy ETF",
    "symbol": "FIAT"
  },
  {
    "name": "NICHOLAS FIXED INCOME ALTERNATIVE ETF",
    "symbol": "FIAX"
  },
  {
    "name": "First Interstate BancSystem",
    "symbol": "FIBK"
  },
  {
    "name": "iShares U.S. Fixed Income Balanced Risk Systematic ETF",
    "symbol": "FIBR"
  },
  {
    "name": "Fair Isaac",
    "symbol": "FICO"
  },
  {
    "name": "First Trust International Developed Capital Strength ETF",
    "symbol": "FICS"
  },
  {
    "name": "Frontier Investment Corp",
    "symbol": "FICV"
  },
  {
    "name": "Frontier Investment Corp Warrant",
    "symbol": "FICVW"
  },
  {
    "name": "First Trust S&P International Dividend Aristocrats ETF",
    "symbol": "FID"
  },
  {
    "name": "Fidelity International High Dividend ETF",
    "symbol": "FIDI"
  },
  {
    "name": "Fidelity MSCI Industrials Index ETF",
    "symbol": "FIDU"
  },
  {
    "name": "FiEE, Inc ",
    "symbol": "FIEE"
  },
  {
    "name": "Figma",
    "symbol": "FIG"
  },
  {
    "name": "Fidelity Investment Grade Bond ETF",
    "symbol": "FIGB"
  },
  {
    "name": "FIGS, Inc.",
    "symbol": "FIGS"
  },
  {
    "name": "FIGX Capital Acquisition Corp.",
    "symbol": "FIGXU"
  },
  {
    "name": "Fidelis Insurance Holdings Ltd.",
    "symbol": "FIHL"
  },
  {
    "name": "FIRST TRUST INTERMEDIATE DURATION INVESTMENT GRADE CORPORATE ETF",
    "symbol": "FIIG"
  },
  {
    "name": "iShares MSCI Global Energy Producers ETF",
    "symbol": "FILL"
  },
  {
    "name": "THEMES EUROPEAN LUXURY ETF",
    "symbol": "FINE"
  },
  {
    "name": "Angel Oak Financial Strategies Income Term Trust",
    "symbol": "FINS"
  },
  {
    "name": "Frontier Asset Total International Equity ETF",
    "symbol": "FINT"
  },
  {
    "name": "FinVolution Group",
    "symbol": "FINV"
  },
  {
    "name": "Finwise Bancorp",
    "symbol": "FINW"
  },
  {
    "name": "Global X FinTech ETF",
    "symbol": "FINX"
  },
  {
    "name": "FTAI Infrastructure Inc.",
    "symbol": "FIP"
  },
  {
    "name": "FIRE Funds Income Target ETF",
    "symbol": "FIRI"
  },
  {
    "name": "FIRE Funds Wealth Builder ETF",
    "symbol": "FIRS"
  },
  {
    "name": "Fidelity National Information",
    "symbol": "FIS"
  },
  {
    "name": "Financial Institutions",
    "symbol": "FISI"
  },
  {
    "name": "Empire State Realty OP LP",
    "symbol": "FISK"
  },
  {
    "name": "SPDR SSGA Fixed Income Sector Rotation ETF",
    "symbol": "FISR"
  },
  {
    "name": "Fifth Third",
    "symbol": "FITB"
  },
  {
    "name": "Fifth Third",
    "symbol": "FITBI"
  },
  {
    "name": "Fifth Third",
    "symbol": "FITBO"
  },
  {
    "name": "Fifth Third",
    "symbol": "FITBP"
  },
  {
    "name": "SPDR Kensho Future Security ETF",
    "symbol": "FITE"
  },
  {
    "name": "Fidelity International Value Factor ETF",
    "symbol": "FIVA"
  },
  {
    "name": "Five Below",
    "symbol": "FIVE"
  },
  {
    "name": "Five9",
    "symbol": "FIVN"
  },
  {
    "name": "YIELDMAX DORSEY WRIGHT HYBRID 5 INCOME ETF",
    "symbol": "FIVY"
  },
  {
    "name": "First Trust Water ETF",
    "symbol": "FIW"
  },
  {
    "name": "Comfort Systems USA",
    "symbol": "FIX"
  },
  {
    "name": "First Trust TCW Opportunistic Fixed Income ETF",
    "symbol": "FIXD"
  },
  {
    "name": "FOLIOBEYOND ENHANCED FIXED INCOME PREMIUM ETF",
    "symbol": "FIXP"
  },
  {
    "name": "PROCURE DISASTER RECOVERY STRATEGY ETF",
    "symbol": "FIXT"
  },
  {
    "name": "National Beverage",
    "symbol": "FIZZ"
  },
  {
    "name": "FT Vest U.S. Equity Buffer ETF - January",
    "symbol": "FJAN"
  },
  {
    "name": "First Trust Japan AlphaDEX Fund",
    "symbol": "FJP"
  },
  {
    "name": "FT Vest U.S. Equity Buffer ETF - July",
    "symbol": "FJUL"
  },
  {
    "name": "FT Vest U.S. Equity Buffer ETF - June",
    "symbol": "FJUN"
  },
  {
    "name": "First Trust United Kingdom AlphaDEX Fund",
    "symbol": "FKU"
  },
  {
    "name": "FRANKLIN WIRELESS CORP",
    "symbol": "FKWL"
  },
  {
    "name": "Foot Locker",
    "symbol": "FL"
  },
  {
    "name": "Global X S&P 500 U.S. Market Leaders Top 50 ETF",
    "symbol": "FLAG"
  },
  {
    "name": "Flewber Global",
    "symbol": "FLAI"
  },
  {
    "name": "AllianzIM U.S. Equity 6 Month Floor5 Apr/Oct ETF",
    "symbol": "FLAO"
  },
  {
    "name": "Franklin FTSE Australia ETF",
    "symbol": "FLAU"
  },
  {
    "name": "Franklin FTSE Asia ex Japan ETF",
    "symbol": "FLAX"
  },
  {
    "name": "Franklin Senior Loan ETF",
    "symbol": "FLBL"
  },
  {
    "name": "Franklin FTSE Brazil ETF",
    "symbol": "FLBR"
  },
  {
    "name": "Flaherty & CrumrineTotal Return Fund",
    "symbol": "FLC"
  },
  {
    "name": "Franklin FTSE Canada ETF",
    "symbol": "FLCA"
  },
  {
    "name": "Franklin U.S. Core Bond ETF",
    "symbol": "FLCB"
  },
  {
    "name": "Federated Hermes MDT Large Cap Core ETF",
    "symbol": "FLCC"
  },
  {
    "name": "Frontier Asset U.S. Large Cap Equity ETF",
    "symbol": "FLCE"
  },
  {
    "name": "Federated Hermes MDT Large Cap Growth ETF",
    "symbol": "FLCG"
  },
  {
    "name": "Franklin FTSE China ETF",
    "symbol": "FLCH"
  },
  {
    "name": "Franklin Investment Grade Corporate ETF",
    "symbol": "FLCO"
  },
  {
    "name": "Federated Hermes MDT Large Cap Value ETF",
    "symbol": "FLCV"
  },
  {
    "name": "Fold Holdings, Inc",
    "symbol": "FLD"
  },
  {
    "name": "Fidelity Low Duration Bond ETF",
    "symbol": "FLDB"
  },
  {
    "name": "FTAC Emerald Acquisition Corp.",
    "symbol": "FLDDW"
  },
  {
    "name": "Fidelity Low Duration Bond Factor ETF",
    "symbol": "FLDR"
  },
  {
    "name": "RiverNorth Patriot ETF",
    "symbol": "FLDZ"
  },
  {
    "name": "Franklin FTSE Europe ETF",
    "symbol": "FLEE"
  },
  {
    "name": "Franklin FTSE Eurozone ETF",
    "symbol": "FLEU"
  },
  {
    "name": "Flex Ltd",
    "symbol": "FLEX"
  },
  {
    "name": "Feutune Light Acquisition Equity Warrants Exp 01 June 2029 Warrant",
    "symbol": "FLFVW"
  },
  {
    "name": "Flagstar Financial, Inc.",
    "symbol": "FLG"
  },
  {
    "name": "SPDR Portfolio S&P 500 Growth ETF",
    "symbol": "FLG-A"
  },
  {
    "name": "FLAGSTAR FINANCIAL INC DEP SHS REP 1/40 INT FXD/FLTG RATE SER A",
    "symbol": "FLG.PRA"
  },
  {
    "name": "Franklin FTSE United Kingdom ETF",
    "symbol": "FLGB"
  },
  {
    "name": "Flora Growth Corp.",
    "symbol": "FLGC"
  },
  {
    "name": "Franklin FTSE Germany ETF",
    "symbol": "FLGR"
  },
  {
    "name": "Fulgent Genetics Inc.",
    "symbol": "FLGT"
  },
  {
    "name": "Franklin U.S. Treasury Bond ETF",
    "symbol": "FLGV"
  },
  {
    "name": "Franklin High Yield Corporate ETF",
    "symbol": "FLHY"
  },
  {
    "name": "Franklin International Aggregate Bond ETF",
    "symbol": "FLIA"
  },
  {
    "name": "First of Long Island",
    "symbol": "FLIC"
  },
  {
    "name": "Franklin FTSE India ETF",
    "symbol": "FLIN"
  },
  {
    "name": "Franklin FTSE Japan Hedged ETF",
    "symbol": "FLJH"
  },
  {
    "name": "AllianzIM U.S. Equity 6 Month Floor5 Jan/Jul ETF",
    "symbol": "FLJJ"
  },
  {
    "name": "Franklin FTSE Japan ETF",
    "symbol": "FLJP"
  },
  {
    "name": "Franklin FTSE South Korea ETF",
    "symbol": "FLKR"
  },
  {
    "name": "Full House",
    "symbol": "FLL"
  },
  {
    "name": "Franklin FTSE Latin America ETF",
    "symbol": "FLLA"
  },
  {
    "name": "Franklin Municipal Green Bond ETF",
    "symbol": "FLMB"
  },
  {
    "name": "Franklin Dynamic Municipal Bond ETF",
    "symbol": "FLMI"
  },
  {
    "name": "Franklin FTSE Mexico ETF",
    "symbol": "FLMX"
  },
  {
    "name": "First Trust Latin America AlphaDEX Fund",
    "symbol": "FLN"
  },
  {
    "name": "Fluence Energy, Inc.",
    "symbol": "FLNC"
  },
  {
    "name": "FLEX LNG ORD",
    "symbol": "FLNG"
  },
  {
    "name": "Fluent Inc.",
    "symbol": "FLNT"
  },
  {
    "name": "Flowers",
    "symbol": "FLO"
  },
  {
    "name": "Flowco Holdings Inc.",
    "symbol": "FLOC"
  },
  {
    "name": "iShares Floating Rate Bond ETF",
    "symbol": "FLOT"
  },
  {
    "name": "Global X US Cash Flow Kings 100 ETF",
    "symbol": "FLOW"
  },
  {
    "name": "Franklin U.S. Large Cap Multifactor Index ETF",
    "symbol": "FLQL"
  },
  {
    "name": "Franklin U.S. Mid Cap Multifactor Index ETF",
    "symbol": "FLQM"
  },
  {
    "name": "Franklin U.S. Small Cap Multifactor Index ETF",
    "symbol": "FLQS"
  },
  {
    "name": "Fluor",
    "symbol": "FLR"
  },
  {
    "name": "Fidelity U.S. Multifactor ETF",
    "symbol": "FLRG"
  },
  {
    "name": "SPDR Bloomberg Investment Grade Floating Rate ETF",
    "symbol": "FLRN"
  },
  {
    "name": "Pacer Pacific Asset Floating Rate High Income ETF",
    "symbol": "FLRT"
  },
  {
    "name": "Franklin FTSE Russia ETF",
    "symbol": "FLRU"
  },
  {
    "name": "Flowserve",
    "symbol": "FLS"
  },
  {
    "name": "Franklin FTSE Saudi Arabia ETF",
    "symbol": "FLSA"
  },
  {
    "name": "Franklin Systematic Style Premia ETF",
    "symbol": "FLSP"
  },
  {
    "name": "Franklin FTSE Switzerland ETF",
    "symbol": "FLSW"
  },
  {
    "name": "Fidelity Limited Term Bond ETF",
    "symbol": "FLTB"
  },
  {
    "name": "VanEck IG Floating Rate ETF",
    "symbol": "FLTR"
  },
  {
    "name": "Franklin FTSE Taiwan ETF",
    "symbol": "FLTW"
  },
  {
    "name": "Franklin Ultra Short Bond ETF",
    "symbol": "FLUD"
  },
  {
    "name": "Flutter Entertainment PLC",
    "symbol": "FLUT"
  },
  {
    "name": "FLUX POWER HOLDINGS",
    "symbol": "FLUX"
  },
  {
    "name": "American Century Focused Large Cap Value ETF",
    "symbol": "FLV"
  },
  {
    "name": "1-800-Flowers.com",
    "symbol": "FLWS"
  },
  {
    "name": "BingEx",
    "symbol": "FLX"
  },
  {
    "name": "Horizon Flexible Income ETF",
    "symbol": "FLXN"
  },
  {
    "name": "TCW Flexible Income ETF",
    "symbol": "FLXR"
  },
  {
    "name": "Flexsteel",
    "symbol": "FLXS"
  },
  {
    "name": "MicroSectors Travel -3x Inverse Leveraged ETN",
    "symbol": "FLYD"
  },
  {
    "name": "FLY-E Group Inc.",
    "symbol": "FLYE"
  },
  {
    "name": "MicroSectors Travel 3x Leveraged ETN",
    "symbol": "FLYU"
  },
  {
    "name": "Flywire Corp.",
    "symbol": "FLYW"
  },
  {
    "name": "FLYEXCLUSIVE INC",
    "symbol": "FLYX"
  },
  {
    "name": "FLYEXCLUSIVE INC C/WTS (TO PUR COM)",
    "symbol": "FLYX.WS"
  },
  {
    "name": "Spirit Aviation Holdings Inc",
    "symbol": "FLYY"
  },
  {
    "name": "Fidelity Magellan ETF",
    "symbol": "FMAG"
  },
  {
    "name": "Farmers & Merchants Bancorp, Inc.",
    "symbol": "FMAO"
  },
  {
    "name": "FT Vest U.S. Equity Buffer ETF - March",
    "symbol": "FMAR"
  },
  {
    "name": "Fidelity MSCI Materials Index ETF",
    "symbol": "FMAT"
  },
  {
    "name": "FT Vest U.S. Equity Buffer ETF - May",
    "symbol": "FMAY"
  },
  {
    "name": "First Trust Managed Municipal ETF",
    "symbol": "FMB"
  },
  {
    "name": "First Mid-Illinois Bancshares",
    "symbol": "FMBH"
  },
  {
    "name": "FMC Corp",
    "symbol": "FMC"
  },
  {
    "name": "FM Compounders Equity ETF",
    "symbol": "FMCE"
  },
  {
    "name": "Forum Merger II Corporation Unit",
    "symbol": "FMCIU"
  },
  {
    "name": "FMC Excelsior Focus Equity ETF",
    "symbol": "FMCX"
  },
  {
    "name": "FIDELITY ENHANCED MID CAP ETF",
    "symbol": "FMDE"
  },
  {
    "name": "Fidelity Disruptive Medicine ETF",
    "symbol": "FMED"
  },
  {
    "name": "Fidelity Metaverse ETF",
    "symbol": "FMET"
  },
  {
    "name": "First Trust Managed Futures Strategy Fund",
    "symbol": "FMF"
  },
  {
    "name": "Kandal M Venture Limited",
    "symbol": "FMFC"
  },
  {
    "name": "First Trust Municipal High Income ETF",
    "symbol": "FMHI"
  },
  {
    "name": "The Free Markets ETF",
    "symbol": "FMKT"
  },
  {
    "name": "Federated Premier Municipal Income Fund",
    "symbol": "FMN"
  },
  {
    "name": "Farmers National Banc",
    "symbol": "FMNB"
  },
  {
    "name": "First Trust New York Municipal High Income ETF",
    "symbol": "FMNY"
  },
  {
    "name": "FMQQ The Next Frontier Internet & Ecommerce ETF",
    "symbol": "FMQQ"
  },
  {
    "name": "Fresenius Medical Care AG & Co. KGaA",
    "symbol": "FMS"
  },
  {
    "name": "Foremost Clean Energy",
    "symbol": "FMST"
  },
  {
    "name": "Foremost Lithium Resource & Technology Ltd.",
    "symbol": "FMSTU"
  },
  {
    "name": "FOREMOST LITHIUM RESOURCE & TECHNOL C/WTS 24/08/2028 (TO PUR COM)",
    "symbol": "FMSTW"
  },
  {
    "name": "MARKETDESK FOCUSED U.S. MOMENTUM ETF",
    "symbol": "FMTM"
  },
  {
    "name": "Fidelity Municipal Bond Opportunities ETF",
    "symbol": "FMUB"
  },
  {
    "name": "Fidelity Systematic Municipal Bond Index ETF",
    "symbol": "FMUN"
  },
  {
    "name": "FEMSA",
    "symbol": "FMX"
  },
  {
    "name": "First Trust Mortgage Income Fund",
    "symbol": "FMY"
  },
  {
    "name": "Fabrinet",
    "symbol": "FN"
  },
  {
    "name": "Paragon 28, Inc.",
    "symbol": "FNA"
  },
  {
    "name": "F.N.B. Corp",
    "symbol": "FNB"
  },
  {
    "name": "Fidelity MSCI Financials Index ETF",
    "symbol": "FNCL"
  },
  {
    "name": "Floor & Decor Holdings Inc.",
    "symbol": "FND"
  },
  {
    "name": "Schwab Fundamental U.S. Small Company ETF",
    "symbol": "FNDA"
  },
  {
    "name": "Schwab Fundamental U.S. Broad Market ETF",
    "symbol": "FNDB"
  },
  {
    "name": "Schwab Fundamental International Small Equity ETF",
    "symbol": "FNDC"
  },
  {
    "name": "Schwab Fundamental Emerging Markets Equity ETF",
    "symbol": "FNDE"
  },
  {
    "name": "Schwab Fundamental International Equity ETF",
    "symbol": "FNDF"
  },
  {
    "name": "Schwab Fundamental U.S. Large Company ETF",
    "symbol": "FNDX"
  },
  {
    "name": "Fidelity National",
    "symbol": "FNF"
  },
  {
    "name": "MicroSectors FANG+ Index -3X Inverse Leveraged ETN",
    "symbol": "FNGD"
  },
  {
    "name": "Direxion Daily NYSE FANG+ Bull 2X Shares",
    "symbol": "FNGG"
  },
  {
    "name": "MicroSectors FANG+ Index 2X Leveraged ETN",
    "symbol": "FNGO"
  },
  {
    "name": "FingerMotion, Inc.",
    "symbol": "FNGR"
  },
  {
    "name": "MicroSectors FANG+ Index ETN",
    "symbol": "FNGS"
  },
  {
    "name": "MicroSectors FANG+ 3X Leveraged ETN",
    "symbol": "FNGU"
  },
  {
    "name": "First Trust Mid Cap Value AlphaDEX Fund",
    "symbol": "FNK"
  },
  {
    "name": "Funko Inc.",
    "symbol": "FNKO"
  },
  {
    "name": "First",
    "symbol": "FNLC"
  },
  {
    "name": "FT Vest U.S. Equity Buffer ETF - November",
    "symbol": "FNOV"
  },
  {
    "name": "Franco-Nevada",
    "symbol": "FNV"
  },
  {
    "name": "First Northwest",
    "symbol": "FNWB"
  },
  {
    "name": "Finward Bancorp",
    "symbol": "FNWD"
  },
  {
    "name": "First Trust Mid Cap Core Alphadex Fund",
    "symbol": "FNX"
  },
  {
    "name": "First Trust Mid Cap Growth AlphaDEX Fund",
    "symbol": "FNY"
  },
  {
    "name": "Finance of America Companies Inc",
    "symbol": "FOA"
  },
  {
    "name": "Finance of America Companies Inc Warrant",
    "symbol": "FOA.WS"
  },
  {
    "name": "FT Vest U.S. Equity Buffer ETF - October",
    "symbol": "FOCT"
  },
  {
    "name": "Cohen & Steers Closed-End Opportunity Fund",
    "symbol": "FOF"
  },
  {
    "name": "Amicus Therapeutics",
    "symbol": "FOLD"
  },
  {
    "name": "Fonar",
    "symbol": "FONR"
  },
  {
    "name": "Frontier Asset Opportunistic Credit ETF",
    "symbol": "FOPC"
  },
  {
    "name": "Forestar",
    "symbol": "FOR"
  },
  {
    "name": "Forian Inc.",
    "symbol": "FORA"
  },
  {
    "name": "Forward",
    "symbol": "FORD"
  },
  {
    "name": "ForgeRock, Inc.",
    "symbol": "FORG"
  },
  {
    "name": "Formidable ETF",
    "symbol": "FORH"
  },
  {
    "name": "FOUR LEAF ACQUISITION CORPORATION",
    "symbol": "FORL"
  },
  {
    "name": "Four Leaf Acquisition Corp.",
    "symbol": "FORLU"
  },
  {
    "name": "FORLW FOUR LEAF ACQUISITION CORPORATION C/WTS (TO PUR COM)",
    "symbol": "FORLW"
  },
  {
    "name": "FormFactor",
    "symbol": "FORM"
  },
  {
    "name": "Forrester Research",
    "symbol": "FORR"
  },
  {
    "name": "Formula Systems (1985)",
    "symbol": "FORTY"
  },
  {
    "name": "Fossil",
    "symbol": "FOSL"
  },
  {
    "name": "Fossil Group, Inc.",
    "symbol": "FOSLL"
  },
  {
    "name": "Shift4 Payments, Inc.",
    "symbol": "FOUR"
  },
  {
    "name": "iShares Focused Value Factor ETF",
    "symbol": "FOVL"
  },
  {
    "name": "Pacer Solactive Whitney Future of Warfare ETF",
    "symbol": "FOWF"
  },
  {
    "name": "Fox Corporation Class B",
    "symbol": "FOX"
  },
  {
    "name": "Fox Corporation Class A",
    "symbol": "FOXA"
  },
  {
    "name": "Fox Factory",
    "symbol": "FOXF"
  },
  {
    "name": "FOXO Technologies",
    "symbol": "FOXO"
  },
  {
    "name": "Foxx Development Holdings Inc",
    "symbol": "FOXX"
  },
  {
    "name": "FOXX DEVELOPMENT HOLDINGS INC C/WTS 26/09/2029 (TO PUR COM)",
    "symbol": "FOXXW"
  },
  {
    "name": "Simplify Currency Strategy ETF",
    "symbol": "FOXY"
  },
  {
    "name": "ForU Worldwide Inc.",
    "symbol": "FOYO"
  },
  {
    "name": "First Trust Asia Pacific Ex-Japan AlphaDEX Fund",
    "symbol": "FPA"
  },
  {
    "name": "FPA Global Equity ETF",
    "symbol": "FPAG"
  },
  {
    "name": "FPA Short Duration Government ETF",
    "symbol": "FPAS"
  },
  {
    "name": "FlexShopper Inc",
    "symbol": "FPAY"
  },
  {
    "name": "First Trust Preferred Securities and Income ETF",
    "symbol": "FPE"
  },
  {
    "name": "First Trust Institutional Preferred Securities and Income ETF",
    "symbol": "FPEI"
  },
  {
    "name": "First Trust Intermediate Duration Preferred & Income Fund",
    "symbol": "FPF"
  },
  {
    "name": "Fidelity Preferred Securities & Income ETF",
    "symbol": "FPFD"
  },
  {
    "name": "Five Point Holdings LLC",
    "symbol": "FPH"
  },
  {
    "name": "Farmland Partners",
    "symbol": "FPI"
  },
  {
    "name": "Fidelity Real Estate Investment ETF",
    "symbol": "FPRO"
  },
  {
    "name": "First Trust US Equity Opportunities ETF",
    "symbol": "FPX"
  },
  {
    "name": "First Trust IPOX Europe Equity Opportunities ETF",
    "symbol": "FPXE"
  },
  {
    "name": "First Trust International Equity Opportunities ETF",
    "symbol": "FPXI"
  },
  {
    "name": "Fidelity Quality Factor ETF",
    "symbol": "FQAL"
  },
  {
    "name": "First Industrial",
    "symbol": "FR"
  },
  {
    "name": "BlackRock Floating Rate Income Strategies Fund Inc",
    "symbol": "FRA"
  },
  {
    "name": "Franklin Financial Services Corp.",
    "symbol": "FRAF"
  },
  {
    "name": "First Bank Williamstown NJ",
    "symbol": "FRBA"
  },
  {
    "name": "Friedman",
    "symbol": "FRD"
  },
  {
    "name": "Direxion Daily F Bear 1X ETF",
    "symbol": "FRDD"
  },
  {
    "name": "Freedom 100 Emerging Markets ETF",
    "symbol": "FRDM"
  },
  {
    "name": "Direxion Daily F Bull 2X ETF",
    "symbol": "FRDU"
  },
  {
    "name": "Whole Earth Brands Inc",
    "symbol": "FREE"
  },
  {
    "name": "Fidelity MSCI Real Estate Index ETF",
    "symbol": "FREL"
  },
  {
    "name": "Fresh2",
    "symbol": "FRES"
  },
  {
    "name": "Freyr Battery Warrant",
    "symbol": "FREY.WS"
  },
  {
    "name": "Forge Global Holdings, Inc.",
    "symbol": "FRGE"
  },
  {
    "name": "Freight Technologies, Inc.",
    "symbol": "FRGT"
  },
  {
    "name": "Euronext CAC Health Care",
    "symbol": "FRHC"
  },
  {
    "name": "First Trust S&P REIT Index Fund",
    "symbol": "FRI"
  },
  {
    "name": "First Merchants",
    "symbol": "FRME"
  },
  {
    "name": "FIRST MERCHANTS CORP 7.50% DEP SHS REP 1/100TH PR PFD SER A",
    "symbol": "FRMEP"
  },
  {
    "name": "Fidelity Clean Energy ETF",
    "symbol": "FRNW"
  },
  {
    "name": "FRONTLINE PLC",
    "symbol": "FRO"
  },
  {
    "name": "FrogAds, Inc.",
    "symbol": "FROG"
  },
  {
    "name": "FRP Holdings Inc",
    "symbol": "FRPH"
  },
  {
    "name": "Freshpet",
    "symbol": "FRPT"
  },
  {
    "name": "Freshworks",
    "symbol": "FRSH"
  },
  {
    "name": "Primis Financial Corp.",
    "symbol": "FRST"
  },
  {
    "name": "FORESIGHT AUTONOMOUS HOLDINGS LTD SPON ADR EACH 30 ORD (POST REV SPLIT)",
    "symbol": "FRSX"
  },
  {
    "name": "Federal Realty Investment",
    "symbol": "FRT"
  },
  {
    "name": "Alger Mid Cap 40 ETF",
    "symbol": "FRTY"
  },
  {
    "name": "Five Star Bancorp",
    "symbol": "FSBC"
  },
  {
    "name": "Fidelity Sustainable Core Plus Bond ETF",
    "symbol": "FSBD"
  },
  {
    "name": "FS Bancorp Inc",
    "symbol": "FSBW"
  },
  {
    "name": "Federated Hermes MDT Small Cap Core ETF",
    "symbol": "FSCC"
  },
  {
    "name": "FS CREDIT OPPORTUNITIES CORP",
    "symbol": "FSCO"
  },
  {
    "name": "First Trust SMID Capital Strength ETF",
    "symbol": "FSCS"
  },
  {
    "name": "FIRST SEACOAST BANCORP INC",
    "symbol": "FSEA"
  },
  {
    "name": "Fidelity Investment Grade Securitized ETF",
    "symbol": "FSEC"
  },
  {
    "name": "FT Vest U.S. Equity Buffer ETF - September",
    "symbol": "FSEP"
  },
  {
    "name": "First Savings",
    "symbol": "FSFG"
  },
  {
    "name": "First Trust SMID Growth Strength ETF",
    "symbol": "FSGS"
  },
  {
    "name": "FLAG SHIP ACQUISITION CORPORATION",
    "symbol": "FSHP"
  },
  {
    "name": "FLAG SHIP ACQUISITION CORPORATION COM USD0.001 (SUB/RIGHT 31/03/2026)",
    "symbol": "FSHPR"
  },
  {
    "name": "Flag Ship Acquisition Corp.",
    "symbol": "FSHPU"
  },
  {
    "name": "Flexible Solutions",
    "symbol": "FSI"
  },
  {
    "name": "First Trust Limited Duration Investment Grade Corporate ETF",
    "symbol": "FSIG"
  },
  {
    "name": "FS KKR Capital",
    "symbol": "FSK"
  },
  {
    "name": "Fidelity Sustainable Low Duration Bond ETF",
    "symbol": "FSLD"
  },
  {
    "name": "First Solar",
    "symbol": "FSLR"
  },
  {
    "name": "Fastly, Inc.",
    "symbol": "FSLY"
  },
  {
    "name": "Fortuna Silver Mines",
    "symbol": "FSM"
  },
  {
    "name": "First Trust Short Duration Managed Municipal ETF",
    "symbol": "FSMB"
  },
  {
    "name": "Fidelity Small-Mid Multifactor ETF",
    "symbol": "FSMD"
  },
  {
    "name": "Fusion Acquisition Corp II",
    "symbol": "FSNB"
  },
  {
    "name": "Fusion Acquisition Corp. II",
    "symbol": "FSNB.U"
  },
  {
    "name": "Franklin Street Properties",
    "symbol": "FSP"
  },
  {
    "name": "Federal Signal",
    "symbol": "FSS"
  },
  {
    "name": "Fidelity Sustainable U.S. Equity ETF",
    "symbol": "FSST"
  },
  {
    "name": "Fidelity MSCI Consumer Staples Index ETF",
    "symbol": "FSTA"
  },
  {
    "name": "L.B. Foster",
    "symbol": "FSTR"
  },
  {
    "name": "F-star Therapeutics, Inc. ",
    "symbol": "FSTX"
  },
  {
    "name": "FirstSun Capital Bancorp",
    "symbol": "FSUN"
  },
  {
    "name": "FirstService",
    "symbol": "FSV"
  },
  {
    "name": "Fidelity Sustainable High Yield ETF",
    "symbol": "FSYD"
  },
  {
    "name": "First Trust Switzerland AlphaDEX Fund",
    "symbol": "FSZ"
  },
  {
    "name": "Franklin Universal",
    "symbol": "FT"
  },
  {
    "name": "First Trust Large Cap Value AlphaDEX Fund",
    "symbol": "FTA"
  },
  {
    "name": "First Trust Indxx Global Agriculture ETF",
    "symbol": "FTAG"
  },
  {
    "name": "FTAI AVIATION LTD",
    "symbol": "FTAI"
  },
  {
    "name": "FTAIM",
    "symbol": "FTAIM"
  },
  {
    "name": "FORTRESS TRANSN & INFRAS INVS LLC 8.25% FIXD RATE SER C CUM PRE RED PFD",
    "symbol": "FTAIN"
  },
  {
    "name": "FTAI AVIATION LTD 8.00% FIX TO FLTNG SER A CUM PER RED PRE",
    "symbol": "FTAIO"
  },
  {
    "name": "FIDELITY TACTICAL BOND ETF",
    "symbol": "FTBD"
  },
  {
    "name": "First Trust Balanced Income ETF",
    "symbol": "FTBI"
  },
  {
    "name": "First Trust Large Cap Growth AlphaDEX Fund",
    "symbol": "FTC"
  },
  {
    "name": "FIRST TRUST CORE INVESTMENT GRADE ETF",
    "symbol": "FTCB"
  },
  {
    "name": "First Trust New Constructs Core Earnings Leaders ETF",
    "symbol": "FTCE"
  },
  {
    "name": "FTC Solar, Inc.",
    "symbol": "FTCI"
  },
  {
    "name": "First Trust Capital Strength ETF",
    "symbol": "FTCS"
  },
  {
    "name": "Frontdoor Inc",
    "symbol": "FTDR"
  },
  {
    "name": "First Trust Dividend Strength ETF",
    "symbol": "FTDS"
  },
  {
    "name": "Fidelity MSCI Information Technology Index ETF",
    "symbol": "FTEC"
  },
  {
    "name": "Fuel Tech",
    "symbol": "FTEK"
  },
  {
    "name": "Fitell Corporation",
    "symbol": "FTEL"
  },
  {
    "name": "Franklin Limited Duration Income Trust",
    "symbol": "FTF"
  },
  {
    "name": "Future FinTech Group Inc.",
    "symbol": "FTFT"
  },
  {
    "name": "Fortegra Group (The)",
    "symbol": "FTG"
  },
  {
    "name": "First Trust Global Tactical Commodity Strategy Fund",
    "symbol": "FTGC"
  },
  {
    "name": "First Trust Growth Strength ETF",
    "symbol": "FTGS"
  },
  {
    "name": "First Trust Emerging Markets Human Flourishing ETF",
    "symbol": "FTHF"
  },
  {
    "name": "First Trust BuyWrite Income ETF",
    "symbol": "FTHI"
  },
  {
    "name": "Fathom Holdings",
    "symbol": "FTHM"
  },
  {
    "name": "First Trust High Yield Opportunities 2027 Term Fund",
    "symbol": "FTHY"
  },
  {
    "name": "Technipfmc Plc",
    "symbol": "FTI"
  },
  {
    "name": "First Trust Bloomberg Inflation Sensitive Equity ETF",
    "symbol": "FTIF"
  },
  {
    "name": "Flotek",
    "symbol": "FTK"
  },
  {
    "name": "First Trust Small Cap BuyWrite Income ETF",
    "symbol": "FTKI"
  },
  {
    "name": "FitLife Brands, Inc.",
    "symbol": "FTLF"
  },
  {
    "name": "First Trust Long/Short Equity ETF",
    "symbol": "FTLS"
  },
  {
    "name": "Fortinet",
    "symbol": "FTNT"
  },
  {
    "name": "First Trust NASDAQ BuyWrite Income ETF",
    "symbol": "FTQI"
  },
  {
    "name": "FEDERATED HERMES TOTAL RETURN BOND ETF",
    "symbol": "FTRB"
  },
  {
    "name": "Fortrea Holdings Inc.",
    "symbol": "FTRE"
  },
  {
    "name": "First Trust Indxx Global Natural Resources Income ETF",
    "symbol": "FTRI"
  },
  {
    "name": "Fast Track Solutions Inc.",
    "symbol": "FTRK"
  },
  {
    "name": "Fortis Inc",
    "symbol": "FTS"
  },
  {
    "name": "Franklin Liberty Short Duration US Government ETF",
    "symbol": "FTSD"
  },
  {
    "name": "First Trust Senior Loan ETF",
    "symbol": "FTSL"
  },
  {
    "name": "First Trust Enhanced Short Maturity ETF",
    "symbol": "FTSM"
  },
  {
    "name": "Fortive",
    "symbol": "FTV"
  },
  {
    "name": "Strive Natural Resources and Security ETF",
    "symbol": "FTWO"
  },
  {
    "name": "First Trust Nasdaq Food & Beverage ETF",
    "symbol": "FTXG"
  },
  {
    "name": "First Trust Nasdaq Pharmaceuticals ETF",
    "symbol": "FTXH"
  },
  {
    "name": "First Trust Nasdaq Semiconductor ETF",
    "symbol": "FTXL"
  },
  {
    "name": "First Trust Nasdaq Oil & Gas ETF",
    "symbol": "FTXN"
  },
  {
    "name": "First Trust Nasdaq Bank ETF",
    "symbol": "FTXO"
  },
  {
    "name": "First Trust Nasdaq Transportation ETF",
    "symbol": "FTXR"
  },
  {
    "name": "fuboTV Inc.",
    "symbol": "FUBO"
  },
  {
    "name": "BITFUFU INC",
    "symbol": "FUFU"
  },
  {
    "name": "BITFUFU INC C/WTS 15/11/2027 (TO PUR COM)",
    "symbol": "FUFUW"
  },
  {
    "name": "H.B. Fuller",
    "symbol": "FUL"
  },
  {
    "name": "Fulcrum Therapeutics",
    "symbol": "FULC"
  },
  {
    "name": "Fulton",
    "symbol": "FULT"
  },
  {
    "name": "Fulton Financial Corp",
    "symbol": "FULTP"
  },
  {
    "name": "First Trust Ultra Short Duration Municipal ETF",
    "symbol": "FUMB"
  },
  {
    "name": "Six Flags Entertainment Corporation",
    "symbol": "FUN"
  },
  {
    "name": "First United",
    "symbol": "FUNC"
  },
  {
    "name": "Sprott Focus Trust Inc.",
    "symbol": "FUND"
  },
  {
    "name": "CornerCap Fundametrics Large-Cap ETF",
    "symbol": "FUNL"
  },
  {
    "name": "Fury Gold Mines Ltd",
    "symbol": "FURY"
  },
  {
    "name": "First US Bancshares, Inc.",
    "symbol": "FUSB"
  },
  {
    "name": "AMERICAN CENTURY MULTISECTOR FLOATING INCOME ETF",
    "symbol": "FUSI"
  },
  {
    "name": "Futu Holdings Limited",
    "symbol": "FUTU"
  },
  {
    "name": "Fidelity MSCI Utilities Index ETF",
    "symbol": "FUTY"
  },
  {
    "name": "First Trust Dorsey Wright Focus 5 ETF",
    "symbol": "FV"
  },
  {
    "name": "Fidelity Value Factor ETF",
    "symbol": "FVAL"
  },
  {
    "name": "First Trust Dorsey Wright Dynamic Focus 5 ETF",
    "symbol": "FVC"
  },
  {
    "name": "FVCBankcorp, Inc.",
    "symbol": "FVCB"
  },
  {
    "name": "First Trust Value Line Dividend Index Fund",
    "symbol": "FVD"
  },
  {
    "name": "Future Vision II Acquisition Corp",
    "symbol": "FVN"
  },
  {
    "name": "Future Vision II Acquisition Corp",
    "symbol": "FVNNR"
  },
  {
    "name": "Future Vision II Acquisition Corp.",
    "symbol": "FVNNU"
  },
  {
    "name": "FrontView REIT, Inc.",
    "symbol": "FVR"
  },
  {
    "name": "Fiverr International Ltd.",
    "symbol": "FVRR"
  },
  {
    "name": "AB DISRUPTORS ETF",
    "symbol": "FWD"
  },
  {
    "name": "Liberty Media Corporation Series A",
    "symbol": "FWONA"
  },
  {
    "name": "Liberty Media Corporation Series C",
    "symbol": "FWONK"
  },
  {
    "name": "Forward Air",
    "symbol": "FWRD"
  },
  {
    "name": "First Watch Restaurant Group, Inc.",
    "symbol": "FWRG"
  },
  {
    "name": "Invesco CurrencyShares Australian Dollar Trust",
    "symbol": "FXA"
  },
  {
    "name": "Invesco CurrencyShares British Pound Sterling Trust",
    "symbol": "FXB"
  },
  {
    "name": "Invesco CurrencyShares Canadian Dollar Trust",
    "symbol": "FXC"
  },
  {
    "name": "First Trust Consumer Discretionary AlphaDEX Fund",
    "symbol": "FXD"
  },
  {
    "name": "Invesco CurrencyShares Euro Trust",
    "symbol": "FXE"
  },
  {
    "name": "Sound Enhanced Fixed Income ETF",
    "symbol": "FXED"
  },
  {
    "name": "Invesco CurrencyShares Swiss Franc Trust",
    "symbol": "FXF"
  },
  {
    "name": "First Trust Consumer Staples Alphadex Fund",
    "symbol": "FXG"
  },
  {
    "name": "First Trust Health Care AlphaDEX Fund",
    "symbol": "FXH"
  },
  {
    "name": "iShares China Large-Cap ETF",
    "symbol": "FXI"
  },
  {
    "name": "First Trust Technology AlphaDEX Fund",
    "symbol": "FXL"
  },
  {
    "name": "First Trust Energy Alphadex Fund",
    "symbol": "FXN"
  },
  {
    "name": "First National Corp",
    "symbol": "FXNC"
  },
  {
    "name": "First Trust Financials AlphaDEX Fund",
    "symbol": "FXO"
  },
  {
    "name": "ProShares UltraShort FTSE China 50",
    "symbol": "FXP"
  },
  {
    "name": "First Trust Industrials/Producer Durables AlphaDEX Fund",
    "symbol": "FXR"
  },
  {
    "name": "First Trust Utilities AlphaDEX Fund",
    "symbol": "FXU"
  },
  {
    "name": "Invesco CurrencyShares Japanese Yen Trust",
    "symbol": "FXY"
  },
  {
    "name": "First Trust Materials AlphaDEX Fund",
    "symbol": "FXZ"
  },
  {
    "name": "Frontier Communications Parent Inc.",
    "symbol": "FYBR"
  },
  {
    "name": "First Trust Small Cap Growth AlphaDEX Fund",
    "symbol": "FYC"
  },
  {
    "name": "Fidelity Yield Enhanced Equity ETF",
    "symbol": "FYEE"
  },
  {
    "name": "Cambria Foreign Shareholder Yield ETF",
    "symbol": "FYLD"
  },
  {
    "name": "First Trust Small Cap Value AlphaDEX Fund",
    "symbol": "FYT"
  },
  {
    "name": "First Trust Small Cap Core AlphaDEX Fund",
    "symbol": "FYX"
  },
  {
    "name": "Genpact",
    "symbol": "G"
  },
  {
    "name": "Cambria Global Asset Allocation ETF",
    "symbol": "GAA"
  },
  {
    "name": "Gabelli Equity Trust",
    "symbol": "GAB"
  },
  {
    "name": "German American",
    "symbol": "GABC"
  },
  {
    "name": "Gabelli Financial Services Opportunities ETF",
    "symbol": "GABF"
  },
  {
    "name": "Simplify Gamma Emerging Market Bond ETF",
    "symbol": "GAEM"
  },
  {
    "name": "Gaia Inc",
    "symbol": "GAIA"
  },
  {
    "name": "Gladstone Investment",
    "symbol": "GAIN"
  },
  {
    "name": "Gladstone Investment Corp",
    "symbol": "GAINI"
  },
  {
    "name": "Gladstone Investment Corp",
    "symbol": "GAINL"
  },
  {
    "name": "Gladstone Investment Corporation 5% Notes",
    "symbol": "GAINN"
  },
  {
    "name": "Gladstone Investment Corp",
    "symbol": "GAINZ"
  },
  {
    "name": "SPDR SSgA Global Allocation ETF",
    "symbol": "GAL"
  },
  {
    "name": "Galectin Therapeutics",
    "symbol": "GALT"
  },
  {
    "name": "General American Investors, Inc.",
    "symbol": "GAM"
  },
  {
    "name": "Gambling.com Group Limited",
    "symbol": "GAMB"
  },
  {
    "name": "GameSquare",
    "symbol": "GAME"
  },
  {
    "name": "Amplify Video Game Leaders ETF",
    "symbol": "GAMR"
  },
  {
    "name": "Gain Therapeutics, Inc.",
    "symbol": "GANX"
  },
  {
    "name": "Gap, Inc",
    "symbol": "GAP"
  },
  {
    "name": "FT Vest U.S. Equity Moderate Buffer ETF - April",
    "symbol": "GAPR"
  },
  {
    "name": "GENERATION ASIA I ACQUISITION LIMITED",
    "symbol": "GAQ"
  },
  {
    "name": "ISHARES MSCI USA QUALITY GARP ETF",
    "symbol": "GARP"
  },
  {
    "name": "StealthGas",
    "symbol": "GASS"
  },
  {
    "name": "Gabelli Asset ETF",
    "symbol": "GAST"
  },
  {
    "name": "Marblegate Acquisition Corp",
    "symbol": "GATE"
  },
  {
    "name": "Marblegate Acquisition Corp",
    "symbol": "GATEU"
  },
  {
    "name": "Marblegate Acquisition Equity Warrant Exp 31st Aug 2028",
    "symbol": "GATEW"
  },
  {
    "name": "GATX Corp",
    "symbol": "GATX"
  },
  {
    "name": "Galiano Gold Inc.",
    "symbol": "GAU"
  },
  {
    "name": "FT Vest U.S. Equity Moderate Buffer ETF - August",
    "symbol": "GAUG"
  },
  {
    "name": "Gauzy Ltd.",
    "symbol": "GAUZ"
  },
  {
    "name": "Global Blue Group Holding AG",
    "symbol": "GB"
  },
  {
    "name": "GLOBAL BLUE GROUP HOLDING AG C/WTS 28/08/2025 (TO PUR COM)",
    "symbol": "GB.WS"
  },
  {
    "name": "Guggenheim Taxable Municipal Managed Duration Trust",
    "symbol": "GBAB"
  },
  {
    "name": "Global Blockchain Acquisition Corp",
    "symbol": "GBBK"
  },
  {
    "name": "Global Blockchain Acquisition Corp",
    "symbol": "GBBKR"
  },
  {
    "name": "Global Blockchain Acquisition Equity Warrant Exp 9th May 2027 Warrant",
    "symbol": "GBBKW"
  },
  {
    "name": "Glacier",
    "symbol": "GBCI"
  },
  {
    "name": "Golub Capital BDC",
    "symbol": "GBDC"
  },
  {
    "name": "iShares Government/Credit Bond ETF",
    "symbol": "GBF"
  },
  {
    "name": "GBank Financial Holdings Inc.",
    "symbol": "GBFH"
  },
  {
    "name": "Goldman Sachs Access Treasury 0-1 Year ETF",
    "symbol": "GBIL"
  },
  {
    "name": "Generation Bio Co.",
    "symbol": "GBIO"
  },
  {
    "name": "Invesco MSCI Green Building ETF",
    "symbol": "GBLD"
  },
  {
    "name": "Global Indemnity PLC",
    "symbol": "GBLI"
  },
  {
    "name": "Goldman Sachs Core Bond ETF",
    "symbol": "GBND"
  },
  {
    "name": "New Concept",
    "symbol": "GBR"
  },
  {
    "name": "Gbs Inc",
    "symbol": "GBSG"
  },
  {
    "name": "Grayscale Bitcoin Trust ETF",
    "symbol": "GBTC"
  },
  {
    "name": "Global Business Travel Group, Inc.",
    "symbol": "GBTG"
  },
  {
    "name": "Pacer iPath Gold ETN",
    "symbol": "GBUG"
  },
  {
    "name": "Greenbrier",
    "symbol": "GBX"
  },
  {
    "name": "Goldman Sachs US Large Cap Buffer 1 ETF",
    "symbol": "GBXA"
  },
  {
    "name": "Goldman Sachs US Large Cap Buffer 2 ETF",
    "symbol": "GBXB"
  },
  {
    "name": "Goldman Sachs U.S. Large Cap Buffer 3 ETF",
    "symbol": "GBXC"
  },
  {
    "name": "Gabelli Commercial Aerospace & Defense ETF",
    "symbol": "GCAD"
  },
  {
    "name": "GOLDMAN SACHS DYNAMIC CALIFORNIA MUNICIPAL INCOME ETF",
    "symbol": "GCAL"
  },
  {
    "name": "Greene County",
    "symbol": "GCBC"
  },
  {
    "name": "WisdomTree Continuous Commodity Index Fund",
    "symbol": "GCC"
  },
  {
    "name": "Green Circle Decarbonize Technology Limited",
    "symbol": "GCDT"
  },
  {
    "name": "Gannett",
    "symbol": "GCI"
  },
  {
    "name": "GCL GLOBAL HOLDINGS LTD",
    "symbol": "GCL"
  },
  {
    "name": "GCL GLOBAL HOLDINGS LTD C/WTS 13/02/2030 (TO PUR COM)",
    "symbol": "GCLWW"
  },
  {
    "name": "Gcm Grosvenor Inc",
    "symbol": "GCMG"
  },
  {
    "name": "Gcm Grosvenor Inc Warrant",
    "symbol": "GCMGW"
  },
  {
    "name": "Genesco",
    "symbol": "GCO"
  },
  {
    "name": "Goldman Sachs Access U.S. Aggregate Bond ETF",
    "symbol": "GCOR"
  },
  {
    "name": "Pacer Global Cash Cows Dividend ETF",
    "symbol": "GCOW"
  },
  {
    "name": "GigaCloud Technology Inc",
    "symbol": "GCT"
  },
  {
    "name": "GlucoTrack, Inc.",
    "symbol": "GCTK"
  },
  {
    "name": "GCT Semiconductor, Inc.",
    "symbol": "GCTS"
  },
  {
    "name": "GCT SEMICONDUCTOR HOLDING INC C/WTS 01/03/2029(TO PUR COM)",
    "symbol": "GCTS.WS"
  },
  {
    "name": "Gabelli Convertible & Income Securities",
    "symbol": "GCV"
  },
  {
    "name": "General Dynamics Corp",
    "symbol": "GD"
  },
  {
    "name": "GD Culture Group Limited",
    "symbol": "GDC"
  },
  {
    "name": "Healthy Green Group Holding Ltd",
    "symbol": "GDD"
  },
  {
    "name": "GoDaddy",
    "symbol": "GDDY"
  },
  {
    "name": "WisdomTree Efficient Gold Plus Equity Strategy Fund",
    "symbol": "GDE"
  },
  {
    "name": "FT Vest U.S. Equity Moderate Buffer ETF - December",
    "symbol": "GDEC"
  },
  {
    "name": "Golden Entertainment",
    "symbol": "GDEN"
  },
  {
    "name": "GDEV Inc",
    "symbol": "GDEV"
  },
  {
    "name": "NEXTERS INC C/WTS (TO PUR COM)",
    "symbol": "GDEVW"
  },
  {
    "name": "Golden Heaven Group Ltd.",
    "symbol": "GDHG"
  },
  {
    "name": "Harbor Dividend Growth Leaders ETF",
    "symbol": "GDIV"
  },
  {
    "name": "GDL Fund",
    "symbol": "GDL"
  },
  {
    "name": "Gadsden Dynamic Multi-Asset ETF",
    "symbol": "GDMA"
  },
  {
    "name": "WisdomTree Efficient Gold Plus Gold Miners Strategy Fund",
    "symbol": "GDMN"
  },
  {
    "name": "Western Asset Global Corporate Defined Opportunity Fund",
    "symbol": "GDO"
  },
  {
    "name": "Goldman Sachs Future Health Care Equity ETF",
    "symbol": "GDOC"
  },
  {
    "name": "Green Dot",
    "symbol": "GDOT"
  },
  {
    "name": "Goodrich Petroleum Corporation",
    "symbol": "GDP"
  },
  {
    "name": "GoodRx Holdings, Inc.",
    "symbol": "GDRX"
  },
  {
    "name": "GDS Holdings Ltd",
    "symbol": "GDS"
  },
  {
    "name": "CytoMed Therapeutics Limited",
    "symbol": "GDTC"
  },
  {
    "name": "Gabelli Dividend & Income Trust",
    "symbol": "GDV"
  },
  {
    "name": "VanEck Gold Miners ETF",
    "symbol": "GDX"
  },
  {
    "name": "MicroSectors Gold Miners -3x Inverse Leveraged ETN",
    "symbol": "GDXD"
  },
  {
    "name": "VanEck Junior Gold Miners ETF",
    "symbol": "GDXJ"
  },
  {
    "name": "MicroSectors Gold Miners 3x Leveraged ETN",
    "symbol": "GDXU"
  },
  {
    "name": "YieldMax Gold Miners Option Income Strategy ETF",
    "symbol": "GDXY"
  },
  {
    "name": "Grid Dynamics Holdings, Inc.",
    "symbol": "GDYN"
  },
  {
    "name": "GE Aerospace",
    "symbol": "GE"
  },
  {
    "name": "REVELYST INC",
    "symbol": "GEAR"
  },
  {
    "name": "Great Elm Capital Corp",
    "symbol": "GECC"
  },
  {
    "name": "GREAT ELM CAPITAL CORP 8.125% NTS 31/12/29 USD25",
    "symbol": "GECCH"
  },
  {
    "name": "GREAT ELM CAPITAL CORP 8.5% NTS 30/04/29 USD25",
    "symbol": "GECCI"
  },
  {
    "name": "Great Elm Capital Corp",
    "symbol": "GECCL"
  },
  {
    "name": "Great Elm Capital Corp",
    "symbol": "GECCM"
  },
  {
    "name": "Great Elm Capital Corp",
    "symbol": "GECCN"
  },
  {
    "name": "Great Elm Capital Corp",
    "symbol": "GECCO"
  },
  {
    "name": "GREAT ELM CAPITAL CORP 8.75% NOTES 30/09/2028 USD25",
    "symbol": "GECCZ"
  },
  {
    "name": "Greif",
    "symbol": "GEF"
  },
  {
    "name": "Greif",
    "symbol": "GEF.B"
  },
  {
    "name": "Great Elm Capital",
    "symbol": "GEG"
  },
  {
    "name": "reat Elm Capital Corp",
    "symbol": "GEGGL"
  },
  {
    "name": "GE HEALTHCARE TECHNOLOGIES INC",
    "symbol": "GEHC"
  },
  {
    "name": "Genesis Energy LP",
    "symbol": "GEL"
  },
  {
    "name": "Gelteq",
    "symbol": "GELS"
  },
  {
    "name": "Goldman Sachs ActiveBeta Emerging Markets Equity ETF",
    "symbol": "GEM"
  },
  {
    "name": "Goldman Sachs Access Emerging Markets USD Bond ETF",
    "symbol": "GEMD"
  },
  {
    "name": "PACIFIC NORTH OF SOUTH EM EQUITY ACTIVE ETF",
    "symbol": "GEME"
  },
  {
    "name": "GEN DIGITAL INC",
    "symbol": "GEN"
  },
  {
    "name": "Gencor",
    "symbol": "GENC"
  },
  {
    "name": "Genter Capital Dividend Income ETF",
    "symbol": "GEND"
  },
  {
    "name": "Genius Sports Ltd",
    "symbol": "GENI"
  },
  {
    "name": "GEN Restaurant Group, Inc.",
    "symbol": "GENK"
  },
  {
    "name": "Genter Capital Municipal Quality Intermediate ETF",
    "symbol": "GENM"
  },
  {
    "name": "Genter Capital Taxable Quality Intermediate ETF",
    "symbol": "GENT"
  },
  {
    "name": "Gen Digital Inc",
    "symbol": "GENVR"
  },
  {
    "name": "Genter Capital International Dividend ETF",
    "symbol": "GENW"
  },
  {
    "name": "Principal Millennial Global Growth ETF",
    "symbol": "GENY"
  },
  {
    "name": "Geo Group Inc",
    "symbol": "GEO"
  },
  {
    "name": "WisdomTree GeoAlpha Opportunities Fund",
    "symbol": "GEOA"
  },
  {
    "name": "Geospace",
    "symbol": "GEOS"
  },
  {
    "name": "Geron",
    "symbol": "GERN"
  },
  {
    "name": "Guess?",
    "symbol": "GES"
  },
  {
    "name": "Getty Images Holdings, Inc",
    "symbol": "GETY"
  },
  {
    "name": "GE Vernova Inc.",
    "symbol": "GEV"
  },
  {
    "name": "Gevo",
    "symbol": "GEVO"
  },
  {
    "name": "Tradr 2X Long GEV Daily ETF",
    "symbol": "GEVX"
  },
  {
    "name": "New Germany Fund Inc.",
    "symbol": "GF"
  },
  {
    "name": "GUARDFORCE AI CO., LIMITED",
    "symbol": "GFAI"
  },
  {
    "name": "Guardforce AI Co., Ltd",
    "symbol": "GFAIW"
  },
  {
    "name": "FT Vest U.S. Equity Moderate Buffer ETF - February",
    "symbol": "GFEB"
  },
  {
    "name": "Griffon",
    "symbol": "GFF"
  },
  {
    "name": "Growth for Good Acquisition Corp",
    "symbol": "GFGD"
  },
  {
    "name": "Guru Favorite Stocks ETF",
    "symbol": "GFGF"
  },
  {
    "name": "Gold Fields",
    "symbol": "GFI"
  },
  {
    "name": "GFL Environmental Holdings Inc.",
    "symbol": "GFL"
  },
  {
    "name": "VictoryShares Free Cash Flow Growth ETF",
    "symbol": "GFLW"
  },
  {
    "name": "General Finance",
    "symbol": "GFN"
  },
  {
    "name": "General Finance",
    "symbol": "GFNCP"
  },
  {
    "name": "General Finance Corp",
    "symbol": "GFNSZ"
  },
  {
    "name": "Graf Acquisition Corp. IV",
    "symbol": "GFOR.U"
  },
  {
    "name": "Greenfire Resources Ltd",
    "symbol": "GFR"
  },
  {
    "name": "GLOBALFOUNDRIES Inc.",
    "symbol": "GFS"
  },
  {
    "name": "Goldcorp",
    "symbol": "GG"
  },
  {
    "name": "Grupo Financiero Galicia SA",
    "symbol": "GGAL"
  },
  {
    "name": "Gerdau SA",
    "symbol": "GGB"
  },
  {
    "name": "Graco",
    "symbol": "GGG"
  },
  {
    "name": "Games Global Limited",
    "symbol": "GGL"
  },
  {
    "name": "DIREXION DAILY GOOGL BULL 2X SHARES",
    "symbol": "GGLL"
  },
  {
    "name": "Direxion Daily GOOGL Bear 1X Shares",
    "symbol": "GGLS"
  },
  {
    "name": "GGM Macro Alignment ETF",
    "symbol": "GGM"
  },
  {
    "name": "INVESCO NEXT GEN MEDIA AND GAMING ETF",
    "symbol": "GGME"
  },
  {
    "name": "GAMCO Global Gold, Natural Resources & Income Trust",
    "symbol": "GGN"
  },
  {
    "name": "iShares Global Government Bond USD Hedged Active ETF",
    "symbol": "GGOV"
  },
  {
    "name": "General Growth Properties",
    "symbol": "GGP"
  },
  {
    "name": "Gogoro",
    "symbol": "GGR"
  },
  {
    "name": "Gogoro Warrant 2025/04/05 11.5C",
    "symbol": "GGROW"
  },
  {
    "name": "Gabelli Growth Innovators ETF",
    "symbol": "GGRW"
  },
  {
    "name": "The Gabelli Multimedia Trust Inc.",
    "symbol": "GGT"
  },
  {
    "name": "GOLDMAN SACHS MARKETBETA RUSSELL 1000 GROWTH EQUITY ETF",
    "symbol": "GGUS"
  },
  {
    "name": "The Gabelli Global Small & Mid Cap Value Trust",
    "symbol": "GGZ"
  },
  {
    "name": "Guardant Health Inc.",
    "symbol": "GH"
  },
  {
    "name": "Graham",
    "symbol": "GHC"
  },
  {
    "name": "Rex Gold Hedged FTSE Emerging Mkts ETF",
    "symbol": "GHE"
  },
  {
    "name": "Greentree Hospitality Group",
    "symbol": "GHG"
  },
  {
    "name": "Greystone Housing Impact Investors",
    "symbol": "GHI"
  },
  {
    "name": "Gores Holdings IX Inc",
    "symbol": "GHIX"
  },
  {
    "name": "Gores Holdings IX Inc Warrant",
    "symbol": "GHIXW"
  },
  {
    "name": "Guild Holdings Company",
    "symbol": "GHLD"
  },
  {
    "name": "Graham",
    "symbol": "GHM"
  },
  {
    "name": "GOOSE HOLLOW MULTI-STRATEGY INCOME ETF",
    "symbol": "GHMS"
  },
  {
    "name": "GH Research PLC",
    "symbol": "GHRS"
  },
  {
    "name": "Rex Gold Hedged S&P 500 ETF",
    "symbol": "GHS"
  },
  {
    "name": "Goose Hollow Tactical Allocation ETF",
    "symbol": "GHTA"
  },
  {
    "name": "Gores Holdings VI, Inc.",
    "symbol": "GHVIU"
  },
  {
    "name": "Prudential Global Short Duration High Yield Fund",
    "symbol": "GHY"
  },
  {
    "name": "Goldman Sachs Access High Yield Corporate Bond ETF",
    "symbol": "GHYB"
  },
  {
    "name": "iShares US & Intl High Yield Corp Bond ETF",
    "symbol": "GHYG"
  },
  {
    "name": "NICHOLAS GLOBAL EQUITY AND INCOME ETF",
    "symbol": "GIAX"
  },
  {
    "name": "CGI Group Inc",
    "symbol": "GIB"
  },
  {
    "name": "GIBO Holdings Ltd",
    "symbol": "GIBO"
  },
  {
    "name": "GIBO HLDGS LTD C/WTS 05/08/2030 (TO PUR COM)",
    "symbol": "GIBOW"
  },
  {
    "name": "Global Industry Company",
    "symbol": "GIC"
  },
  {
    "name": "Gulf Island Fabrication",
    "symbol": "GIFI"
  },
  {
    "name": "Giftify",
    "symbol": "GIFT"
  },
  {
    "name": "GigCapital7 Corp",
    "symbol": "GIG"
  },
  {
    "name": "Goldman Sachs Access Investment Grade Corporate Bond ETF",
    "symbol": "GIGB"
  },
  {
    "name": "GigCapital4, Inc.",
    "symbol": "GIGGU"
  },
  {
    "name": "GigCapital4, Inc. Warrant",
    "symbol": "GIGGW"
  },
  {
    "name": "Goldman Sachs Corporate Bond ETF",
    "symbol": "GIGL"
  },
  {
    "name": "GigaMedia",
    "symbol": "GIGM"
  },
  {
    "name": "SPDR S&P Global Infrastructure ETF",
    "symbol": "GII"
  },
  {
    "name": "G-III Apparel",
    "symbol": "GIII"
  },
  {
    "name": "Gildan Activewear",
    "symbol": "GIL"
  },
  {
    "name": "Gilead Sciences",
    "symbol": "GILD"
  },
  {
    "name": "Gilat Satellite Networks",
    "symbol": "GILT"
  },
  {
    "name": "Goldman Sachs India Equity ETF",
    "symbol": "GIND"
  },
  {
    "name": "Goldman Sachs Innovate Equity ETF",
    "symbol": "GINN"
  },
  {
    "name": "SGI ENHANCED GLOBAL INCOME ETF",
    "symbol": "GINX"
  },
  {
    "name": "Generation Income Properties Inc.",
    "symbol": "GIPR"
  },
  {
    "name": "Generation Income Properties Inc Warrant",
    "symbol": "GIPRW"
  },
  {
    "name": "General Mills",
    "symbol": "GIS"
  },
  {
    "name": "Global Interactive Technologies Inc.",
    "symbol": "GITS"
  },
  {
    "name": "FT Vest U.S. Equity Moderate Buffer ETF - January",
    "symbol": "GJAN"
  },
  {
    "name": "STRATS Trust for U.S. Cellular Corp. SEC Series 2004-6",
    "symbol": "GJH"
  },
  {
    "name": "STRATS Trust for Wal Mart Stores, Inc. Series 2005-4",
    "symbol": "GJO"
  },
  {
    "name": "STRATS Trust for Dominion Resources, Inc. Series 2005-6",
    "symbol": "GJP"
  },
  {
    "name": "STRATS Trust for Procter & Gamble 2006-1",
    "symbol": "GJR"
  },
  {
    "name": "STRATS Trust for Goldman Sachs Group Series 2006-2",
    "symbol": "GJS"
  },
  {
    "name": "STRATS Trust for Allstate Corp. Series 2006-3",
    "symbol": "GJT"
  },
  {
    "name": "FT Vest U.S. Equity Moderate Buffer ETF - July",
    "symbol": "GJUL"
  },
  {
    "name": "FT Vest U.S. Equity Moderate Buffer ETF - June",
    "symbol": "GJUN"
  },
  {
    "name": "AdvisorShares Gerber Kawasaki ETF",
    "symbol": "GK"
  },
  {
    "name": "Glaukos",
    "symbol": "GKOS"
  },
  {
    "name": "Globe Life Inc.",
    "symbol": "GL"
  },
  {
    "name": "Gladstone Capital",
    "symbol": "GLAD"
  },
  {
    "name": "GLADSTONE CAPITAL CORP 7.75% NOTES 01/09/2028 USD25",
    "symbol": "GLADZ"
  },
  {
    "name": "Globis Acquisition Corp.",
    "symbol": "GLAQU"
  },
  {
    "name": "Global-E Online Ltd.",
    "symbol": "GLBE"
  },
  {
    "name": "Pacer Msci World Industry Advantage Etf",
    "symbol": "GLBL"
  },
  {
    "name": "Globus Maritime",
    "symbol": "GLBS"
  },
  {
    "name": "Glen Burnie",
    "symbol": "GLBZ"
  },
  {
    "name": "GLACIERSHARES NASDAQ ICELAND ETF",
    "symbol": "GLCR"
  },
  {
    "name": "SPDR Gold Shares",
    "symbol": "GLD"
  },
  {
    "name": "Great Lakes Dredge & Dock",
    "symbol": "GLDD"
  },
  {
    "name": "GoldMining Inc.",
    "symbol": "GLDG"
  },
  {
    "name": "ETRACS Gold Shares Covered Call ETN",
    "symbol": "GLDI"
  },
  {
    "name": "SPDR Gold MiniShares Trust",
    "symbol": "GLDM"
  },
  {
    "name": "Defiance Gold Enhanced Options Income ETF",
    "symbol": "GLDY"
  },
  {
    "name": "Global Engine Group Holding Limited",
    "symbol": "GLE"
  },
  {
    "name": "GCI Liberty, Inc.",
    "symbol": "GLIBA"
  },
  {
    "name": "GCI LLC",
    "symbol": "GLIBK"
  },
  {
    "name": "VanEck India Growth Leaders ETF",
    "symbol": "GLIN"
  },
  {
    "name": "ProShares UltraShort Gold",
    "symbol": "GLL"
  },
  {
    "name": "Galmed Pharmaceuticals",
    "symbol": "GLMD"
  },
  {
    "name": "Golar LNG",
    "symbol": "GLNG"
  },
  {
    "name": "Clough Global Opportunities Fund",
    "symbol": "GLO"
  },
  {
    "name": "Globant SA",
    "symbol": "GLOB"
  },
  {
    "name": "ISHARES GLOBAL EQUITY FACTOR ETF",
    "symbol": "GLOF"
  },
  {
    "name": "GasLog",
    "symbol": "GLOG"
  },
  {
    "name": "GasLog Partners LP",
    "symbol": "GLOP"
  },
  {
    "name": "Goldman Sachs ActiveBeta World Low Vol Plus Equity ETF",
    "symbol": "GLOV"
  },
  {
    "name": "VictoryShares WestEnd Global Equity ETF",
    "symbol": "GLOW"
  },
  {
    "name": "Global Partners LP",
    "symbol": "GLP"
  },
  {
    "name": "Galapagos NV",
    "symbol": "GLPG"
  },
  {
    "name": "Gaming and Leisure Properties",
    "symbol": "GLPI"
  },
  {
    "name": "Clough Global Equity Fund",
    "symbol": "GLQ"
  },
  {
    "name": "Greenlight Capital Re",
    "symbol": "GLRE"
  },
  {
    "name": "Inspire Faithward Mid Cap Momentum ETF",
    "symbol": "GLRY"
  },
  {
    "name": "Greenwich Lifesciences Inc",
    "symbol": "GLSI"
  },
  {
    "name": "Galecto Inc.",
    "symbol": "GLTO"
  },
  {
    "name": "abrdn Physical Precious Metals Basket Shares ETF",
    "symbol": "GLTR"
  },
  {
    "name": "Gabelli Global Utility & Income Trust",
    "symbol": "GLU"
  },
  {
    "name": "Monte Rosa Therapeutics",
    "symbol": "GLUE"
  },
  {
    "name": "Clough Global Dividend and Income Fund",
    "symbol": "GLV"
  },
  {
    "name": "Corning",
    "symbol": "GLW"
  },
  {
    "name": "Galaxy Payroll Group Ltd",
    "symbol": "GLXG"
  },
  {
    "name": "Galaxy Digital Holdings Ltd.",
    "symbol": "GLXY"
  },
  {
    "name": "General Motors",
    "symbol": "GM"
  },
  {
    "name": "Genmab A/S",
    "symbol": "GMAB"
  },
  {
    "name": "FT Vest U.S. Equity Moderate Buffer ETF - March",
    "symbol": "GMAR"
  },
  {
    "name": "FT Vest U.S. Equity Moderate Buffer ETF - May",
    "symbol": "GMAY"
  },
  {
    "name": "GameStop",
    "symbol": "GME"
  },
  {
    "name": "Globus Medical",
    "symbol": "GMED"
  },
  {
    "name": "VANECK GREEN METALS ETF",
    "symbol": "GMET"
  },
  {
    "name": "T-REX 2X Long GME Daily Target ETF",
    "symbol": "GMEU"
  },
  {
    "name": "Spdr S&P Emerging Asia Pacific Etf",
    "symbol": "GMF"
  },
  {
    "name": "Aetherium Acquisition Corp",
    "symbol": "GMFI"
  },
  {
    "name": "Aetherium Acquisition Corp",
    "symbol": "GMFIU"
  },
  {
    "name": "Aetherium Acquisition Corp Warrant",
    "symbol": "GMFIW"
  },
  {
    "name": "Golden Matrix Group, Inc.",
    "symbol": "GMGI"
  },
  {
    "name": "Gamehaus Holdings Inc",
    "symbol": "GMHS"
  },
  {
    "name": "Spdr S&P Emerging Latin America Etf",
    "symbol": "GML"
  },
  {
    "name": "Global Mofy Metaverse Limited",
    "symbol": "GMM"
  },
  {
    "name": "Gammaroad Market Navigation Etf",
    "symbol": "GMMA"
  },
  {
    "name": "ISHARES GOVERNMENT MONEY MARKET ETF",
    "symbol": "GMMF"
  },
  {
    "name": "GOLDMAN SACHS DYNAMIC NEW YORK MUNICIPAL INCOME ETF",
    "symbol": "GMNY"
  },
  {
    "name": "GMO International Value ETF",
    "symbol": "GMOI"
  },
  {
    "name": "Cambria Global Momentum ETF",
    "symbol": "GMOM"
  },
  {
    "name": "GMO U.S. VALUE ETF",
    "symbol": "GMOV"
  },
  {
    "name": "Global Medical",
    "symbol": "GMRE"
  },
  {
    "name": "GMS Inc",
    "symbol": "GMS"
  },
  {
    "name": "GOLDMAN SACHS MUNICIPAL INCOME ETF",
    "symbol": "GMUB"
  },
  {
    "name": "GOLDMAN SACHS COMMUNITY MUNICIPAL BOND ETF",
    "symbol": "GMUN"
  },
  {
    "name": "Genie",
    "symbol": "GNE"
  },
  {
    "name": "Genfit S.A.",
    "symbol": "GNFT"
  },
  {
    "name": "Genco Shipping & Trading",
    "symbol": "GNK"
  },
  {
    "name": "Global Net Lease",
    "symbol": "GNL"
  },
  {
    "name": "GLOBAL NET LEASE INC 7.50% CUM RED PER PFRD STOCK SER D",
    "symbol": "GNL-D"
  },
  {
    "name": "GLOBAL NET LEASE INC 7.375% CUM RED PER PFRD STOCK SER E",
    "symbol": "GNL-E"
  },
  {
    "name": "Greenlane Holdings Inc.",
    "symbol": "GNLN"
  },
  {
    "name": "Genelux Corporation",
    "symbol": "GNLX"
  },
  {
    "name": "iShares GNMA Bond ETF",
    "symbol": "GNMA"
  },
  {
    "name": "Golden Nugget Online Gaming, Inc. Warrant 2026/05/09 11.5C",
    "symbol": "GNOGW"
  },
  {
    "name": "Global X Genomics & Biotechnology ETF",
    "symbol": "GNOM"
  },
  {
    "name": "FT Vest U.S. Equity Moderate Buffer ETF - November",
    "symbol": "GNOV"
  },
  {
    "name": "Genprex, Inc.",
    "symbol": "GNPX"
  },
  {
    "name": "SPDR S&P Global Natural Resources ETF",
    "symbol": "GNR"
  },
  {
    "name": "Generac",
    "symbol": "GNRC"
  },
  {
    "name": "Genius Group Limited",
    "symbol": "GNS"
  },
  {
    "name": "Genasys Inc.",
    "symbol": "GNSS"
  },
  {
    "name": "GAMCO Natural Resources Gold & Income Trust",
    "symbol": "GNT"
  },
  {
    "name": "Genenta Science S.p.A.",
    "symbol": "GNTA"
  },
  {
    "name": "Gentex",
    "symbol": "GNTX"
  },
  {
    "name": "Guaranty Bancshares, Inc.",
    "symbol": "GNTY"
  },
  {
    "name": "Genworth",
    "symbol": "GNW"
  },
  {
    "name": "Grocery Outlet Holding",
    "symbol": "GO"
  },
  {
    "name": "U.S. Global GO GOLD and Precious Metal Miners ETF",
    "symbol": "GOAU"
  },
  {
    "name": "GoHealth",
    "symbol": "GOCO"
  },
  {
    "name": "FT Vest U.S. Equity Moderate Buffer ETF - October",
    "symbol": "GOCT"
  },
  {
    "name": "Golden Star Acquisition Corp",
    "symbol": "GODNR"
  },
  {
    "name": "Canoo Inc. Warrant 2025/09/05 11.5C",
    "symbol": "GOEVW"
  },
  {
    "name": "Global X Gold Explorers ETF",
    "symbol": "GOEX"
  },
  {
    "name": "Guggenheim Strategic Opportunities Fund",
    "symbol": "GOF"
  },
  {
    "name": "Golden Ocean",
    "symbol": "GOGL"
  },
  {
    "name": "Gogo",
    "symbol": "GOGO"
  },
  {
    "name": "Barrick Gold Corp",
    "symbol": "GOLD"
  },
  {
    "name": "Acushnet Holdings Corp.",
    "symbol": "GOLF"
  },
  {
    "name": "Strategy Shares Gold Enhanced Yield ETF",
    "symbol": "GOLY"
  },
  {
    "name": "Gladstone Commercial",
    "symbol": "GOOD"
  },
  {
    "name": "Gladstone Commercial",
    "symbol": "GOODM"
  },
  {
    "name": "Gladstone Commercial Corporation",
    "symbol": "GOODN"
  },
  {
    "name": "Gladstone Commercial",
    "symbol": "GOODO"
  },
  {
    "name": "Alphabet",
    "symbol": "GOOG"
  },
  {
    "name": "Alphabet",
    "symbol": "GOOGL"
  },
  {
    "name": "KURV YIELD PREMIUM STRATEGY GOOGLE (GOOGL) ETF",
    "symbol": "GOOP"
  },
  {
    "name": "Canada Goose",
    "symbol": "GOOS"
  },
  {
    "name": "Roundhill GOOGL WeeklyPay ETF",
    "symbol": "GOOW"
  },
  {
    "name": "T-REX 2X LONG ALPHABET DAILY TARGET ETF",
    "symbol": "GOOX"
  },
  {
    "name": "YIELDMAX GOOGL OPTION INCOME STRATEGY ETF",
    "symbol": "GOOY"
  },
  {
    "name": "UNUSUAL WHALES SUBVERSIVE REPUBLICAN TRADING ETF",
    "symbol": "GOP"
  },
  {
    "name": "Gold Resource",
    "symbol": "GORO"
  },
  {
    "name": "Lazydays",
    "symbol": "GORV"
  },
  {
    "name": "Gossamer Bio Inc.",
    "symbol": "GOSS"
  },
  {
    "name": "Gaotu Techedu Inc.",
    "symbol": "GOTU"
  },
  {
    "name": "Invesco Equal Weight 0-30 Year Treasury ETF",
    "symbol": "GOVI"
  },
  {
    "name": "iShares U.S. Treasury Bond ETF",
    "symbol": "GOVT"
  },
  {
    "name": "GeoVax Labs Inc",
    "symbol": "GOVX"
  },
  {
    "name": "GeoVax Labs Inc",
    "symbol": "GOVXW"
  },
  {
    "name": "iShares 25+ Year Treasury STRIPS Bond ETF",
    "symbol": "GOVZ"
  },
  {
    "name": "GreenPower Motor Company Inc.",
    "symbol": "GP"
  },
  {
    "name": "Global Partner Acquisition Corp II",
    "symbol": "GPACU"
  },
  {
    "name": "GP-Act III Acquisition Corp",
    "symbol": "GPAT"
  },
  {
    "name": "GP-Act III Acquisition Corp. (New 2024 Filing)",
    "symbol": "GPATU"
  },
  {
    "name": "GP-ACT III ACQUISITION CORP C/WTS (TO PUR COM)",
    "symbol": "GPATW"
  },
  {
    "name": "Genuine Parts",
    "symbol": "GPC"
  },
  {
    "name": "STRUCTURE THERAPEUTICS INC SPON ADS EACH REP 3 ORD",
    "symbol": "GPCR"
  },
  {
    "name": "Group 1",
    "symbol": "GPI"
  },
  {
    "name": "GOLDMAN SACHS NASDAQ 100 CORE PREMIUM INCOME ETF",
    "symbol": "GPIQ"
  },
  {
    "name": "GOLDMAN SACHS S&P 500 CORE PREMIUM INCOME ETF",
    "symbol": "GPIX"
  },
  {
    "name": "Georgia Power Company",
    "symbol": "GPJA"
  },
  {
    "name": "Graphic Packaging",
    "symbol": "GPK"
  },
  {
    "name": "Granite Point Mortgage Trust Inc.",
    "symbol": "GPMT"
  },
  {
    "name": "Granite Point Mortgage Trust Inc.",
    "symbol": "GPMT-A"
  },
  {
    "name": "Global Payments",
    "symbol": "GPN"
  },
  {
    "name": "Gulfport",
    "symbol": "GPOR"
  },
  {
    "name": "Green Plains",
    "symbol": "GPRE"
  },
  {
    "name": "Goldman Sachs Access U.S. Preferred Stock and Hybrid Securities ETF",
    "symbol": "GPRF"
  },
  {
    "name": "GeoPark",
    "symbol": "GPRK"
  },
  {
    "name": "GoPro",
    "symbol": "GPRO"
  },
  {
    "name": "Gramercy Property",
    "symbol": "GPT"
  },
  {
    "name": "YIELDMAX AI & TECH PORTFOLIO OPTION INCOME ETF",
    "symbol": "GPTY"
  },
  {
    "name": "HYPERSCALE DATA INC",
    "symbol": "GPUS"
  },
  {
    "name": "HYPERSCALE DATA INC 13.00%CUM RED PER PREF STK SER D USD25",
    "symbol": "GPUS.PRD"
  },
  {
    "name": "VanEck Alternative Asset Manager ETF",
    "symbol": "GPZ"
  },
  {
    "name": "GQG US Equity ETF",
    "symbol": "GQGU"
  },
  {
    "name": "NATIXIS GATEWAY QUALITY INCOME ETF",
    "symbol": "GQI"
  },
  {
    "name": "Astoria US Quality Growth Kings ETF",
    "symbol": "GQQQ"
  },
  {
    "name": "FlexShares Global Quality Real Estate Index Fund",
    "symbol": "GQRE"
  },
  {
    "name": "Grab Holdings",
    "symbol": "GRAB"
  },
  {
    "name": "Grab Holdings WTS 2026/01/12 11.5C",
    "symbol": "GRABW"
  },
  {
    "name": "GRAF GLOBAL CORP",
    "symbol": "GRAF"
  },
  {
    "name": "Graf Global Corp.",
    "symbol": "GRAF.U"
  },
  {
    "name": "GRAF GLOBAL CORP C/WTS 31/05/2032 (TO PUR COM)",
    "symbol": "GRAF.WS"
  },
  {
    "name": "GRAIL, Inc.",
    "symbol": "GRAL"
  },
  {
    "name": "Grande Group Limited",
    "symbol": "GRAN"
  },
  {
    "name": "Green Brick Partners",
    "symbol": "GRBK"
  },
  {
    "name": "Gorman-Rupp",
    "symbol": "GRC"
  },
  {
    "name": "GRACE THERAPEUTICS INC",
    "symbol": "GRCE"
  },
  {
    "name": "Guardian Pharmacy Services, Inc.",
    "symbol": "GRDN"
  },
  {
    "name": "Greenidge Generation Holdings Inc.",
    "symbol": "GREE"
  },
  {
    "name": "Greenidge Generation Holdings Inc.",
    "symbol": "GREEL"
  },
  {
    "name": "Global X MSCI Greece ETF",
    "symbol": "GREK"
  },
  {
    "name": "Eagle Capital Growth Fund, Inc.",
    "symbol": "GRF"
  },
  {
    "name": "Grifols SA",
    "symbol": "GRFS"
  },
  {
    "name": "GRI BIO INC",
    "symbol": "GRI"
  },
  {
    "name": "First Trust NASDAQ Clean Edge Smart Grid Infrastructure Index Fund",
    "symbol": "GRID"
  },
  {
    "name": "VictoryShares International Free Cash Flow Growth ETF",
    "symbol": "GRIN"
  },
  {
    "name": "Garmin",
    "symbol": "GRMN"
  },
  {
    "name": "iPath Series B Carbon ETN",
    "symbol": "GRN"
  },
  {
    "name": "GreenLight Biosciences 2027/02/02 11.5C",
    "symbol": "GRNAW"
  },
  {
    "name": "VanEck Green Bond ETF",
    "symbol": "GRNB"
  },
  {
    "name": "GRINDR INC",
    "symbol": "GRND"
  },
  {
    "name": "Greenpro Capital Corp.",
    "symbol": "GRNQ"
  },
  {
    "name": "Global X Green Building ETF",
    "symbol": "GRNR"
  },
  {
    "name": "Granite Ridge Resources",
    "symbol": "GRNT"
  },
  {
    "name": "Fundstrat Granny Shots U.S. Large Cap ETF",
    "symbol": "GRNY"
  },
  {
    "name": "Brazil Potash Corp.",
    "symbol": "GRO"
  },
  {
    "name": "Grove Collaborative",
    "symbol": "GROV"
  },
  {
    "name": "US Global Investors",
    "symbol": "GROW"
  },
  {
    "name": "Gold Royalty Corp",
    "symbol": "GROY"
  },
  {
    "name": "Gold Royalty Corp Warrant",
    "symbol": "GROY.WS"
  },
  {
    "name": "ZACKS FOCUS GROWTH ETF",
    "symbol": "GROZ"
  },
  {
    "name": "Granite Real Estate Inc. Units",
    "symbol": "GRP.U"
  },
  {
    "name": "Invesco S&P MidCap 400 GARP ETF",
    "symbol": "GRPM"
  },
  {
    "name": "Groupon",
    "symbol": "GRPN"
  },
  {
    "name": "Invesco S&P SmallCap 600 GARP ETF",
    "symbol": "GRPZ"
  },
  {
    "name": "Gorilla Technology",
    "symbol": "GRRR"
  },
  {
    "name": "Gorilla Technology Group Inc",
    "symbol": "GRRRW"
  },
  {
    "name": "Gores Holdings V",
    "symbol": "GRSVU"
  },
  {
    "name": "Gravity Co Ltd",
    "symbol": "GRVY"
  },
  {
    "name": "TCW Compounders ETF",
    "symbol": "GRW"
  },
  {
    "name": "GrowGeneration Corp.",
    "symbol": "GRWG"
  },
  {
    "name": "Gabelli Healthcare & WellnessRx Trust",
    "symbol": "GRX"
  },
  {
    "name": "Gryphon Digital Mining",
    "symbol": "GRYP"
  },
  {
    "name": "Goldman Sachs",
    "symbol": "GS"
  },
  {
    "name": "Globalstar",
    "symbol": "GSAT"
  },
  {
    "name": "Great Southern",
    "symbol": "GSBC"
  },
  {
    "name": "Goldman Sachs BDC",
    "symbol": "GSBD"
  },
  {
    "name": "GOLDMAN SACHS SMALL CAP CORE EQUITY ETF",
    "symbol": "GSC"
  },
  {
    "name": "Goldman Sachs MarketBeta Emerging Markets Equity ETF",
    "symbol": "GSEE"
  },
  {
    "name": "FT Vest U.S. Equity Moderate Buffer ETF - September",
    "symbol": "GSEP"
  },
  {
    "name": "Goldman Sachs ActiveBeta Europe Equity ETF",
    "symbol": "GSEU"
  },
  {
    "name": "Goldman Sachs Equal Weight U.S. Large Cap Equity ETF",
    "symbol": "GSEW"
  },
  {
    "name": "iShares S&P GSCI Commodity-Indexed Trust",
    "symbol": "GSG"
  },
  {
    "name": "Goosehead Insurance",
    "symbol": "GSHD"
  },
  {
    "name": "Gesher Acquisition Corp II",
    "symbol": "GSHR"
  },
  {
    "name": "Gesher Acquisition Corp II",
    "symbol": "GSHRU"
  },
  {
    "name": "GESHER ACQUISITION CORPORATION II C/WTS 11/03/2030 (TO PUR COM)",
    "symbol": "GSHRW"
  },
  {
    "name": "THEMES GLOBAL SYSTEMICALLY IMPORTANT BANKS ETF",
    "symbol": "GSIB"
  },
  {
    "name": "Goldman Sachs MarketBeta International Equity ETF",
    "symbol": "GSID"
  },
  {
    "name": "Goldman Sachs ActiveBeta International Equity ETF",
    "symbol": "GSIE"
  },
  {
    "name": "Goldman Sachs Access Investment Grade Corporate 1-5 Year Bond ETF",
    "symbol": "GSIG"
  },
  {
    "name": "GSI Technology",
    "symbol": "GSIT"
  },
  {
    "name": "Garden Stage Ltd.",
    "symbol": "GSIW"
  },
  {
    "name": "Goldman Sachs ActiveBeta Japan Equity ETF",
    "symbol": "GSJY"
  },
  {
    "name": "GlaxoSmithKline PLC",
    "symbol": "GSK"
  },
  {
    "name": "GSK plc ADRhedged",
    "symbol": "GSKH"
  },
  {
    "name": "Global Ship Lease",
    "symbol": "GSL"
  },
  {
    "name": "Goldman Sachs ActiveBeta U.S. Large Cap Equity ETF",
    "symbol": "GSLC"
  },
  {
    "name": "Ferroglobe PLC",
    "symbol": "GSM"
  },
  {
    "name": "Glory Star Media Group Holding Limited Warrants.",
    "symbol": "GSMGW"
  },
  {
    "name": "Gotham Enhanced 500 ETF",
    "symbol": "GSPY"
  },
  {
    "name": "GSR III Acquisition Corp",
    "symbol": "GSRT"
  },
  {
    "name": "GSR III ACQUISITION CORP COM USD0.0001 CL A (SUBS/RTS)",
    "symbol": "GSRTR"
  },
  {
    "name": "GSR III Acquisition Corp",
    "symbol": "GSRTU"
  },
  {
    "name": "Goldman Sachs ActiveBeta U.S. Small Cap Equity ETF",
    "symbol": "GSSC"
  },
  {
    "name": "Goldman Sachs Ultra Short Bond ETF",
    "symbol": "GSST"
  },
  {
    "name": "Golden Sun Health Technology",
    "symbol": "GSUN"
  },
  {
    "name": "Goldman Sachs MarketBeta U.S. Equity ETF",
    "symbol": "GSUS"
  },
  {
    "name": "Invesco Ultra Short Duration ETF",
    "symbol": "GSY"
  },
  {
    "name": "Goodyear",
    "symbol": "GT"
  },
  {
    "name": "Global Technology Acquisition Corp I",
    "symbol": "GTAC"
  },
  {
    "name": "Global Technology Acquisition Corp I Warrant",
    "symbol": "GTACW"
  },
  {
    "name": "GT Biopharma Inc.",
    "symbol": "GTBP"
  },
  {
    "name": "Gran Tierra",
    "symbol": "GTE"
  },
  {
    "name": "Greenland Technologies Holding Corporation",
    "symbol": "GTEC"
  },
  {
    "name": "Goldman Sachs Future Tech Leaders Equity ETF",
    "symbol": "GTEK"
  },
  {
    "name": "GORES HOLDINGS X INC",
    "symbol": "GTEN"
  },
  {
    "name": "GORES HLDGS X INC UNIT 1 CL A ORD SH & 1/4 WT",
    "symbol": "GTENU"
  },
  {
    "name": "GORES HLDGS X INC C/WTS 02/05/2030 (TO PUR COM)",
    "symbol": "GTENW"
  },
  {
    "name": "Globa Terra Acquisition Corp",
    "symbol": "GTERA"
  },
  {
    "name": "Globa Terra Acquisition Corp",
    "symbol": "GTERR"
  },
  {
    "name": "Globa Terra Acquisition Corp.",
    "symbol": "GTERU"
  },
  {
    "name": "GLOBA TERRA ACQUISITION CORPORATION C/WTS 17/06/2030 (TO PUR COM)",
    "symbol": "GTERW"
  },
  {
    "name": "Gates Industrial Corp PLC",
    "symbol": "GTES"
  },
  {
    "name": "Genetron Holdings Ltd",
    "symbol": "GTH"
  },
  {
    "name": "Graphjet Technology",
    "symbol": "GTI"
  },
  {
    "name": "Good Times Restaurants",
    "symbol": "GTIM"
  },
  {
    "name": "Goldman Sachs Access Inflation Protected USD Bond ETF",
    "symbol": "GTIP"
  },
  {
    "name": "GitLab, Inc.",
    "symbol": "GTLB"
  },
  {
    "name": "Chart",
    "symbol": "GTLS"
  },
  {
    "name": "ZoomInfo Technologies Inc.",
    "symbol": "GTM"
  },
  {
    "name": "Gray Television",
    "symbol": "GTN"
  },
  {
    "name": "Gray Television",
    "symbol": "GTN.A"
  },
  {
    "name": "Invesco Total Return Bond ETF",
    "symbol": "GTO"
  },
  {
    "name": "Invesco Core Fixed Income ETF",
    "symbol": "GTOC"
  },
  {
    "name": "Invesco Short Duration Total Return Bond ETF",
    "symbol": "GTOS"
  },
  {
    "name": "WisdomTree Target Range Fund",
    "symbol": "GTR"
  },
  {
    "name": "Gates Group Inc.",
    "symbol": "GTSG"
  },
  {
    "name": "Garrett Motion Inc.",
    "symbol": "GTX"
  },
  {
    "name": "Garrett Motion Inc.",
    "symbol": "GTXAP"
  },
  {
    "name": "Getty",
    "symbol": "GTY"
  },
  {
    "name": "Guggenheim Active Allocation Fund",
    "symbol": "GUG"
  },
  {
    "name": "GOLDMAN SACHS ULTRA SHORT MUNICIPAL INCOME ETF",
    "symbol": "GUMI"
  },
  {
    "name": "FlexShares Morningstar Global Upstream Natural Resources Index Fund",
    "symbol": "GUNR"
  },
  {
    "name": "SPDR S&P Emerging Europe ETF",
    "symbol": "GUR"
  },
  {
    "name": "Gulf Resources",
    "symbol": "GURE"
  },
  {
    "name": "Global X Guru Index ETF",
    "symbol": "GURU"
  },
  {
    "name": "Goldman Sachs MarketBeta US 1000 Equity ETF",
    "symbol": "GUSA"
  },
  {
    "name": "Direxion Daily S&P Oil & Gas Exp. & Prod. Bull 2X Shares",
    "symbol": "GUSH"
  },
  {
    "name": "Gabelli Utility Trust",
    "symbol": "GUT"
  },
  {
    "name": "Fractyl Health",
    "symbol": "GUTS"
  },
  {
    "name": "Visionary Education Technology Holdings Group Inc",
    "symbol": "GV"
  },
  {
    "name": "Granite Construction",
    "symbol": "GVA"
  },
  {
    "name": "Cambria Global Value ETF",
    "symbol": "GVAL"
  },
  {
    "name": "Globavend Holdings Ltd.",
    "symbol": "GVH"
  },
  {
    "name": "iShares Intermediate Government/Credit Bond ETF",
    "symbol": "GVI"
  },
  {
    "name": "Goldman Sachs Hedge Industry VIP ETF",
    "symbol": "GVIP"
  },
  {
    "name": "Gotham 1000 Value ETF",
    "symbol": "GVLU"
  },
  {
    "name": "GOLDMAN SACHS MARKETBETA RUSSELL 1000 VALUE EQUITY ETF",
    "symbol": "GVUS"
  },
  {
    "name": "Greenwave Technology Solutions Inc.",
    "symbol": "GWAV"
  },
  {
    "name": "ESS Tech Inc.",
    "symbol": "GWH"
  },
  {
    "name": "ESS TECH INC C/WTS 08/10/2026 (TO PUR COM)",
    "symbol": "GWH.WS"
  },
  {
    "name": "Guidewire",
    "symbol": "GWRE"
  },
  {
    "name": "Global Water Resources",
    "symbol": "GWRS"
  },
  {
    "name": "W.W. Grainger",
    "symbol": "GWW"
  },
  {
    "name": "SPDR S&P International Small Cap ETF",
    "symbol": "GWX"
  },
  {
    "name": "Gaxos.ai",
    "symbol": "GXAI"
  },
  {
    "name": "SPDR S&P China ETF",
    "symbol": "GXC"
  },
  {
    "name": "Global X Dorsey Wright Thematic ETF",
    "symbol": "GXDW"
  },
  {
    "name": "Global X Investment Grade Corporate Bond ETF",
    "symbol": "GXIG"
  },
  {
    "name": "GXO Logistics Inc",
    "symbol": "GXO"
  },
  {
    "name": "Global X PureCapMSCI Communication Services ETF",
    "symbol": "GXPC"
  },
  {
    "name": "Global X PureCapMSCI Consumer Discretionary ETF",
    "symbol": "GXPD"
  },
  {
    "name": "Global X PureCapMSCI Energy ETF",
    "symbol": "GXPE"
  },
  {
    "name": "Global X PureCapMSCI Consumer Staples ETF",
    "symbol": "GXPS"
  },
  {
    "name": "Global X PureCapMSCI Information Technology ETF",
    "symbol": "GXPT"
  },
  {
    "name": "GOLDMAN SACHS MARKETBETA TOTAL INTERNATIONAL EQUITY ETF",
    "symbol": "GXUS"
  },
  {
    "name": "Arrow Dow Jones Global Yield ETF",
    "symbol": "GYLD"
  },
  {
    "name": "Gyre Therapeutics",
    "symbol": "GYRE"
  },
  {
    "name": "Gyrodyne LLC",
    "symbol": "GYRO"
  },
  {
    "name": "Hyatt",
    "symbol": "H"
  },
  {
    "name": "Amplify Cybersecurity ETF",
    "symbol": "HACK"
  },
  {
    "name": "Haemonetics",
    "symbol": "HAE"
  },
  {
    "name": "Hanmi",
    "symbol": "HAFC"
  },
  {
    "name": "Hafnia Ltd.",
    "symbol": "HAFN"
  },
  {
    "name": "Harden Technologies Inc.",
    "symbol": "HAHA"
  },
  {
    "name": "SPDR S&P Kensho Smart Mobility ETF",
    "symbol": "HAIL"
  },
  {
    "name": "Hain Celestial",
    "symbol": "HAIN"
  },
  {
    "name": "Halliburton",
    "symbol": "HAL"
  },
  {
    "name": "Halozyme Therapeutics",
    "symbol": "HALO"
  },
  {
    "name": "Haoxi Health Technology Ltd.",
    "symbol": "HAO"
  },
  {
    "name": "VanEck Natural Resources ETF",
    "symbol": "HAP"
  },
  {
    "name": "Harbor Human Capital Factor US Large Cap ETF",
    "symbol": "HAPI"
  },
  {
    "name": "Harbor Human Capital Factor US Small Cap ETF",
    "symbol": "HAPS"
  },
  {
    "name": "Harbor Human Capital Factor Unconstrained ETF",
    "symbol": "HAPY"
  },
  {
    "name": "SIMPLIFY COMMODITIES STRATEGY NO K-1 ETF",
    "symbol": "HARD"
  },
  {
    "name": "NYLI Healthy Hearts ETF",
    "symbol": "HART"
  },
  {
    "name": "Hasbro",
    "symbol": "HAS"
  },
  {
    "name": "Hannon Armstrong Sustainable Infrastructure Capital",
    "symbol": "HASI"
  },
  {
    "name": "Residential REIT ETF",
    "symbol": "HAUS"
  },
  {
    "name": "Xtrackers International Real Estate ETF",
    "symbol": "HAUZ"
  },
  {
    "name": "iShares Currency Hedged MSCI ACWI ex U.S. ETF",
    "symbol": "HAWX"
  },
  {
    "name": "Hayward Holdings, Inc.",
    "symbol": "HAYW"
  },
  {
    "name": "Huntington Bancshares",
    "symbol": "HBAN"
  },
  {
    "name": "HUNTINGTON BANCSHARES INC DEP SHS REPSTG 1/40TH INT NON CUM PERP J",
    "symbol": "HBANL"
  },
  {
    "name": "Huntington Bancshares Inc",
    "symbol": "HBANM"
  },
  {
    "name": "Huntington Bancshares",
    "symbol": "HBANO"
  },
  {
    "name": "Huntington Bancshares Incorporated",
    "symbol": "HBANP"
  },
  {
    "name": "Hamilton Beach Brands Holding Company",
    "symbol": "HBB"
  },
  {
    "name": "Home",
    "symbol": "HBCP"
  },
  {
    "name": "Hilton BDC Corporate Bond ETF",
    "symbol": "HBDC"
  },
  {
    "name": "Hanesbrands",
    "symbol": "HBI"
  },
  {
    "name": "Harvard Bioscience",
    "symbol": "HBIO"
  },
  {
    "name": "HudBay Minerals",
    "symbol": "HBM"
  },
  {
    "name": "Hotel101 Global Holdings Corp",
    "symbol": "HBNB"
  },
  {
    "name": "Horizon Bancorp",
    "symbol": "HBNC"
  },
  {
    "name": "HBT Financial, Inc.",
    "symbol": "HBT"
  },
  {
    "name": "HORIZON EXPEDITION PLUS ETF",
    "symbol": "HBTA"
  },
  {
    "name": "Fortuna Hedged Bitcoin Fund ETF",
    "symbol": "HBTC"
  },
  {
    "name": "Hca Healthcare Inc",
    "symbol": "HCA"
  },
  {
    "name": "Huachen AI Parking Management Technology Holding Co., Ltd.",
    "symbol": "HCAI"
  },
  {
    "name": "Health Catalyst, Inc.",
    "symbol": "HCAT"
  },
  {
    "name": "Warrior Met Coal LLC",
    "symbol": "HCC"
  },
  {
    "name": "Happy City Holdings Limited",
    "symbol": "HCHL"
  },
  {
    "name": "HCI Group Inc",
    "symbol": "HCI"
  },
  {
    "name": "Hackett",
    "symbol": "HCKT"
  },
  {
    "name": "Hutchison China Meditech",
    "symbol": "HCM"
  },
  {
    "name": "HCM Acquisition Equity Warrant Exp 20th Jan 2027 Warrant",
    "symbol": "HCMAW"
  },
  {
    "name": "Direxion HCM Tactical Enhanced U.S. ETF",
    "symbol": "HCMT"
  },
  {
    "name": "Amplify COWS Covered Call ETF",
    "symbol": "HCOW"
  },
  {
    "name": "HashiCorp, Inc.",
    "symbol": "HCP"
  },
  {
    "name": "Hartford Core Bond ETF",
    "symbol": "HCRB"
  },
  {
    "name": "Healthcare",
    "symbol": "HCSG"
  },
  {
    "name": "Healthcare Triangle, Inc.",
    "symbol": "HCTI"
  },
  {
    "name": "HCW Biologics Inc.",
    "symbol": "HCWB"
  },
  {
    "name": "Healthy Choice Wellness Corp",
    "symbol": "HCWC"
  },
  {
    "name": "Hercules Capital, Inc.",
    "symbol": "HCXY"
  },
  {
    "name": "Home Depot",
    "symbol": "HD"
  },
  {
    "name": "Xtrackers MSCI All World ex US High Dividend Yield Equity ETF",
    "symbol": "HDAW"
  },
  {
    "name": "HDFC Bank",
    "symbol": "HDB"
  },
  {
    "name": "Xtrackers MSCI EAFE High Dividend Yield Equity ETF",
    "symbol": "HDEF"
  },
  {
    "name": "ProShares Hedge Replication ETF",
    "symbol": "HDG"
  },
  {
    "name": "Ranger Equity Bear ETF",
    "symbol": "HDGE"
  },
  {
    "name": "Super Hi International Holding",
    "symbol": "HDL"
  },
  {
    "name": "ETRACS Monthly Pay 2xLeveraged US High Dividend Low Volatility ETN Series B",
    "symbol": "HDLB"
  },
  {
    "name": "First Trust Horizon Managed Volatility Developed International ETF",
    "symbol": "HDMV"
  },
  {
    "name": "Hudson",
    "symbol": "HDSN"
  },
  {
    "name": "HARTFORD DISCIPLINED US EQUITY ETF",
    "symbol": "HDUS"
  },
  {
    "name": "iShares Core High Dividend ETF",
    "symbol": "HDV"
  },
  {
    "name": "Hawaiian",
    "symbol": "HE"
  },
  {
    "name": "Global X HealthTech ETF",
    "symbol": "HEAL"
  },
  {
    "name": "Touchstone Climate Transition ETF",
    "symbol": "HEAT"
  },
  {
    "name": "Hedgeye Capital Allocation ETF",
    "symbol": "HECA"
  },
  {
    "name": "Hudson Executive Investment Corp.",
    "symbol": "HECCU"
  },
  {
    "name": "SPDR Galaxy Hedged Digital Asset Ecosystem ETF",
    "symbol": "HECO"
  },
  {
    "name": "WisdomTree Europe Hedged Equity Fund",
    "symbol": "HEDJ"
  },
  {
    "name": "iShares Currency Hedged MSCI Emerging Markets ETF",
    "symbol": "HEEM"
  },
  {
    "name": "iShares Currency Hedged MSCI EAFE ETF",
    "symbol": "HEFA"
  },
  {
    "name": "Swan Hedged Equity US Large Cap ETF",
    "symbol": "HEGD"
  },
  {
    "name": "Heico",
    "symbol": "HEI"
  },
  {
    "name": "Heico",
    "symbol": "HEI.A"
  },
  {
    "name": "VictoryShares Hedged Equity Income ETF",
    "symbol": "HEJD"
  },
  {
    "name": "Helen Of Troy",
    "symbol": "HELE"
  },
  {
    "name": "JPMorgan Hedged Equity Laddered Overlay ETF",
    "symbol": "HELO"
  },
  {
    "name": "Franklin Genomic Advancements ETF",
    "symbol": "HELX"
  },
  {
    "name": "D-MARKET Electronic Services & Trading",
    "symbol": "HEPS"
  },
  {
    "name": "John Hancock Hedged Equity & Income Fund",
    "symbol": "HEQ"
  },
  {
    "name": "JPMorgan Nasdaq Hedged Equity Laddered Overlay ETF",
    "symbol": "HEQQ"
  },
  {
    "name": "Simplify Hedged Equity ETF",
    "symbol": "HEQT"
  },
  {
    "name": "Pacer Cash Cows Fund of Funds ETF",
    "symbol": "HERD"
  },
  {
    "name": "Global X Video Games & Esports ETF",
    "symbol": "HERO"
  },
  {
    "name": "Herzfeld Caribbean Basin Fund Inc",
    "symbol": "HERZ"
  },
  {
    "name": "Hess",
    "symbol": "HES"
  },
  {
    "name": "Hess Midstream Partners LP",
    "symbol": "HESM"
  },
  {
    "name": "iShares Currency Hedged MSCI Germany ETF",
    "symbol": "HEWG"
  },
  {
    "name": "iShares Currency Hedged MSCI Japan ETF",
    "symbol": "HEWJ"
  },
  {
    "name": "iShares Currency Hedged MSCI Eurozone ETF",
    "symbol": "HEZU"
  },
  {
    "name": "DGA Absolute Return ETF",
    "symbol": "HF"
  },
  {
    "name": "Home Federal Bancorp Inc of louisiana",
    "symbol": "HFBL"
  },
  {
    "name": "UNLIMITED HFEQ EQUITY LONG/SHORT ETF",
    "symbol": "HFEQ"
  },
  {
    "name": "HF Foods Group Inc",
    "symbol": "HFFG"
  },
  {
    "name": "Unlimited HFGM Global Macro ETF",
    "symbol": "HFGM"
  },
  {
    "name": "Hartford Large Cap Growth ETF",
    "symbol": "HFGO"
  },
  {
    "name": "UNLIMITED HFMF MANAGED FUTURES ETF",
    "symbol": "HFMF"
  },
  {
    "name": "Unlimited HFND Multi-Strategy Return Tracker ETF",
    "symbol": "HFND"
  },
  {
    "name": "Highland Floating Rate Opportunities Fund",
    "symbol": "HFRO"
  },
  {
    "name": "Highland Opportunities and Income Fund",
    "symbol": "HFRO-B"
  },
  {
    "name": "HIGHLAND OPPORTUNITIES&INCOME FUND 5.375% SERIES B CUM PREFERRED SHARES",
    "symbol": "HFRO.PRB"
  },
  {
    "name": "HARTFORD STRATEGIC INCOME ETF",
    "symbol": "HFSI"
  },
  {
    "name": "TradersAI Large Cap Equity & Cash ETF",
    "symbol": "HFSP"
  },
  {
    "name": "Heritage",
    "symbol": "HFWA"
  },
  {
    "name": "NYLI FTSE International Equity Currency Neutral ETF",
    "symbol": "HFXI"
  },
  {
    "name": "Hamilton Insurance Group, Ltd.",
    "symbol": "HG"
  },
  {
    "name": "Heritage Global Inc.",
    "symbol": "HGBL"
  },
  {
    "name": "HARBOR ALL-WEATHER INFLATION FOCUS ETF",
    "symbol": "HGER"
  },
  {
    "name": "Hartford Financial Services Group Inc",
    "symbol": "HGH"
  },
  {
    "name": "Highland Global Allocation Fund",
    "symbol": "HGLB"
  },
  {
    "name": "Hedgeye Quality Growth Etf",
    "symbol": "HGRO"
  },
  {
    "name": "Hagerty",
    "symbol": "HGTY"
  },
  {
    "name": "Hilton Grand Vacations Inc.",
    "symbol": "HGV"
  },
  {
    "name": "HHG Capital Corp",
    "symbol": "HHGC"
  },
  {
    "name": "HHG Capital Corp Warrant",
    "symbol": "HHGCR"
  },
  {
    "name": "HHG Capital Corp",
    "symbol": "HHGCU"
  },
  {
    "name": "HHG Capital Corp Warrant",
    "symbol": "HHGCW"
  },
  {
    "name": "Howard Hughes Holding",
    "symbol": "HHH"
  },
  {
    "name": "Headhunter Group PLC",
    "symbol": "HHR"
  },
  {
    "name": "Harte-Hanks",
    "symbol": "HHS"
  },
  {
    "name": "Brookfield High Income Fund",
    "symbol": "HHY"
  },
  {
    "name": "Hillenbrand",
    "symbol": "HI"
  },
  {
    "name": "Direxion Daily S&P 500 High Beta Bull 3X Shares",
    "symbol": "HIBL"
  },
  {
    "name": "Direxion Daily S&P 500 High Beta Bear 3X Shares",
    "symbol": "HIBS"
  },
  {
    "name": "ALPHA ARCHITECT HIGH INFLATION AND DEFLATION ETF",
    "symbol": "HIDE"
  },
  {
    "name": "AB US HIGH DIVIDEND ETF",
    "symbol": "HIDV"
  },
  {
    "name": "Hingham Institution for Savings",
    "symbol": "HIFS"
  },
  {
    "name": "Hartford Insurance",
    "symbol": "HIG"
  },
  {
    "name": "Simplify Enhanced Income ETF",
    "symbol": "HIGH"
  },
  {
    "name": "HIGHWAY HOLDINGS LTD",
    "symbol": "HIHO"
  },
  {
    "name": "Huntington Ingalls",
    "symbol": "HII"
  },
  {
    "name": "Hims & Hers Health Inc.",
    "symbol": "HIMS"
  },
  {
    "name": "ISHARES HIGH YIELD MUNI ACTIVE ETF",
    "symbol": "HIMU"
  },
  {
    "name": "Himax",
    "symbol": "HIMX"
  },
  {
    "name": "DEFIANCE DAILY TARGET 2X LONG HIMS ETF",
    "symbol": "HIMZ"
  },
  {
    "name": "Western Asset High Income Opportunity Fund Inc.",
    "symbol": "HIO"
  },
  {
    "name": "Hippo Holdings Inc.",
    "symbol": "HIPO"
  },
  {
    "name": "Hippo Holdings Inc. Warrant",
    "symbol": "HIPO.WS"
  },
  {
    "name": "GraniteShares HIPS US High Income ETF",
    "symbol": "HIPS"
  },
  {
    "name": "First Trust High Income Strategic Focus ETF",
    "symbol": "HISF"
  },
  {
    "name": "Health in Tech",
    "symbol": "HIT"
  },
  {
    "name": "High Tide Inc.",
    "symbol": "HITI"
  },
  {
    "name": "Hive Blockchain",
    "symbol": "HIVE"
  },
  {
    "name": "Highwoods Properties",
    "symbol": "HIW"
  },
  {
    "name": "Western Asset High Income Fund II",
    "symbol": "HIX"
  },
  {
    "name": "INVESCO HIGH YIELD SELECT ETF",
    "symbol": "HIYS"
  },
  {
    "name": "AMTD Digital Inc.",
    "symbol": "HKD"
  },
  {
    "name": "Hitek Global",
    "symbol": "HKIT"
  },
  {
    "name": "Humankind US Stock ETF",
    "symbol": "HKND"
  },
  {
    "name": "Hong Kong Digital Technology Holdings Limited",
    "symbol": "HKPD"
  },
  {
    "name": "Hecla Mining",
    "symbol": "HL"
  },
  {
    "name": "Wahed FTSE USA Shariah ETF",
    "symbol": "HLAL"
  },
  {
    "name": "Helbiz, Inc. Warrant 2026/08/13 11.5C",
    "symbol": "HLBZW"
  },
  {
    "name": "Herbalife",
    "symbol": "HLF"
  },
  {
    "name": "Heliogen Warrant",
    "symbol": "HLGN.WS"
  },
  {
    "name": "Houlihan Lokey",
    "symbol": "HLI"
  },
  {
    "name": "Helios Technologies, Inc.",
    "symbol": "HLIO"
  },
  {
    "name": "Harmonic",
    "symbol": "HLIT"
  },
  {
    "name": "Holley Inc.",
    "symbol": "HLLY"
  },
  {
    "name": "Holley Inc. Warrant",
    "symbol": "HLLY.WS"
  },
  {
    "name": "Hillman Solutions Corp.",
    "symbol": "HLMN"
  },
  {
    "name": "Haleon",
    "symbol": "HLN"
  },
  {
    "name": "Hamilton Lane Inc",
    "symbol": "HLNE"
  },
  {
    "name": "Hongli Group Inc.",
    "symbol": "HLP"
  },
  {
    "name": "Hilton",
    "symbol": "HLT"
  },
  {
    "name": "HilleVax, Inc.",
    "symbol": "HLVX"
  },
  {
    "name": "Helix Energy Solutions",
    "symbol": "HLX"
  },
  {
    "name": "Helix Acquisition Corp. II",
    "symbol": "HLXB"
  },
  {
    "name": "Honda",
    "symbol": "HMC"
  },
  {
    "name": "Horace Mann Educators",
    "symbol": "HMN"
  },
  {
    "name": "HMN Financial Inc",
    "symbol": "HMNF"
  },
  {
    "name": "Hartford Municipal Opportunities ETF",
    "symbol": "HMOP"
  },
  {
    "name": "HEIDMAR MARITIME HOLDINGS CORP",
    "symbol": "HMR"
  },
  {
    "name": "HomeStreet",
    "symbol": "HMST"
  },
  {
    "name": "Harmony Gold Mining",
    "symbol": "HMY"
  },
  {
    "name": "Strategy Shares Nasdaq 7HANDL Index ETF",
    "symbol": "HNDL"
  },
  {
    "name": "Hinge Health, Inc.",
    "symbol": "HNGE"
  },
  {
    "name": "Hanger, Inc.",
    "symbol": "HNGR"
  },
  {
    "name": "HNI Corp",
    "symbol": "HNI"
  },
  {
    "name": "Hennessy Advisors",
    "symbol": "HNNA"
  },
  {
    "name": "Hennessy Advisors Inc",
    "symbol": "HNNAZ"
  },
  {
    "name": "Hallador",
    "symbol": "HNRG"
  },
  {
    "name": "The Honest Company, Inc.",
    "symbol": "HNST"
  },
  {
    "name": "Hanover Bancorp, Inc./NY",
    "symbol": "HNVR"
  },
  {
    "name": "Pioneer Diversified High Income Trust",
    "symbol": "HNW"
  },
  {
    "name": "INNOVATOR PREMIUM INCOME 9 BUFFER ETF - OCTOBER",
    "symbol": "HOCT"
  },
  {
    "name": "VanEck Bitcoin ETF",
    "symbol": "HODL"
  },
  {
    "name": "Hooker Furniture",
    "symbol": "HOFT"
  },
  {
    "name": "Harley-Davidson",
    "symbol": "HOG"
  },
  {
    "name": "JPMorgan International Hedged Equity Laddered Overlay ETF",
    "symbol": "HOLA"
  },
  {
    "name": "Hollysys Automation",
    "symbol": "HOLI"
  },
  {
    "name": "MicroCloud Hologram Inc.",
    "symbol": "HOLO"
  },
  {
    "name": "MicroCloud Hologram Inc.",
    "symbol": "HOLOW"
  },
  {
    "name": "Holicity Inc. Unit",
    "symbol": "HOLUU"
  },
  {
    "name": "Hologic",
    "symbol": "HOLX"
  },
  {
    "name": "Home BancShares",
    "symbol": "HOMB"
  },
  {
    "name": "At Home",
    "symbol": "HOME"
  },
  {
    "name": "Caliber Home Loans, Inc.",
    "symbol": "HOMS"
  },
  {
    "name": "Hoya Capital Housing ETF",
    "symbol": "HOMZ"
  },
  {
    "name": "Honeywell",
    "symbol": "HON"
  },
  {
    "name": "HCM II Acquisition Corp",
    "symbol": "HOND"
  },
  {
    "name": "HCM II Acquisition Corp.",
    "symbol": "HONDU"
  },
  {
    "name": "HCM II ACQUISITION CORP C/WS (TO PUR COM)",
    "symbol": "HONDW"
  },
  {
    "name": "HarborOne",
    "symbol": "HONE"
  },
  {
    "name": "Robinhood",
    "symbol": "HOOD"
  },
  {
    "name": "Leverage Shares 2X Long HOOD Daily ETF",
    "symbol": "HOOG"
  },
  {
    "name": "Hookipa Pharma Inc",
    "symbol": "HOOK"
  },
  {
    "name": "Roundhill HOOD WeeklyPay ETF",
    "symbol": "HOOW"
  },
  {
    "name": "Defiance Daily Target 2X Long HOOD ETF",
    "symbol": "HOOX"
  },
  {
    "name": "YIELDMAX HOOD OPTION INCOME STRATEGY ETF",
    "symbol": "HOOY"
  },
  {
    "name": "Hope",
    "symbol": "HOPE"
  },
  {
    "name": "Hoth Therapeutics",
    "symbol": "HOTH"
  },
  {
    "name": "Hour Loop Inc",
    "symbol": "HOUR"
  },
  {
    "name": "Anywhere Real Estate Inc.",
    "symbol": "HOUS"
  },
  {
    "name": "Hovnanian Enterprises",
    "symbol": "HOV"
  },
  {
    "name": "Hovnanian Enterprises",
    "symbol": "HOVNP"
  },
  {
    "name": "New Horizon Aircraft",
    "symbol": "HOVR"
  },
  {
    "name": "New Horizon Aircraft Ltd.",
    "symbol": "HOVRW"
  },
  {
    "name": "Werewolf Therapeutics, Inc.",
    "symbol": "HOWL"
  },
  {
    "name": "Helmerich & Payne",
    "symbol": "HP"
  },
  {
    "name": "Helport AI Ltd",
    "symbol": "HPAI"
  },
  {
    "name": "HELPORT AI LTD C/WTS EXP (TO PUR COM)",
    "symbol": "HPAIW"
  },
  {
    "name": "Hewlett Packard Enterprise",
    "symbol": "HPE"
  },
  {
    "name": "John Hancock Preferred Income Fund II",
    "symbol": "HPF"
  },
  {
    "name": "John Hancock Preferred Income Fund",
    "symbol": "HPI"
  },
  {
    "name": "Highpeak Energy Acquisition Corp",
    "symbol": "HPK"
  },
  {
    "name": "HighPeak Energy Equity Warrants Exp 21 Aug 2025",
    "symbol": "HPKEW"
  },
  {
    "name": "Great Restaurant Development Holdings Limited (The)",
    "symbol": "HPOT"
  },
  {
    "name": "Hudson Pacific Properties",
    "symbol": "HPP"
  },
  {
    "name": "HP Inc",
    "symbol": "HPQ"
  },
  {
    "name": "John Hancock Preferred Income Fund III",
    "symbol": "HPS"
  },
  {
    "name": "HARTFORD US QUALITY GROWTH ETF",
    "symbol": "HQGO"
  },
  {
    "name": "Tekla Healthcare Investors",
    "symbol": "HQH"
  },
  {
    "name": "HireQuest, Inc.",
    "symbol": "HQI"
  },
  {
    "name": "Tekla Life Sciences Investors",
    "symbol": "HQL"
  },
  {
    "name": "HealthEquity",
    "symbol": "HQY"
  },
  {
    "name": "Healthcare Realty Trust Inc",
    "symbol": "HR"
  },
  {
    "name": "H&R Block",
    "symbol": "HRB"
  },
  {
    "name": "Hill-Rom",
    "symbol": "HRC"
  },
  {
    "name": "Herc",
    "symbol": "HRI"
  },
  {
    "name": "Hormel",
    "symbol": "HRL"
  },
  {
    "name": "High Roller Technologies, Inc.",
    "symbol": "HRLR"
  },
  {
    "name": "Harmony Biosciences Holdings, Inc.",
    "symbol": "HRMY"
  },
  {
    "name": "Harrow Health Inc",
    "symbol": "HROW"
  },
  {
    "name": "Harrow Health Inc",
    "symbol": "HROWL"
  },
  {
    "name": "HARROW HEALTH INC 11.875% SENIOR NOTES 31/12/2027",
    "symbol": "HROWM"
  },
  {
    "name": "Heritage Insurance",
    "symbol": "HRTG"
  },
  {
    "name": "Tema Heart & Health ETF",
    "symbol": "HRTS"
  },
  {
    "name": "Heron Therapeutics",
    "symbol": "HRTX"
  },
  {
    "name": "Horizon Technology Finance",
    "symbol": "HRZN"
  },
  {
    "name": "Hesai Group",
    "symbol": "HSAI"
  },
  {
    "name": "HSBC Holdings PLC",
    "symbol": "HSBC"
  },
  {
    "name": "HSBC Holdings plc ADRhedged",
    "symbol": "HSBH"
  },
  {
    "name": "HeartSciences Inc",
    "symbol": "HSCS"
  },
  {
    "name": "HEART TEST LABORATORIES INC C/WTS 17/06/2027 (TO PUR COM)",
    "symbol": "HSCSW"
  },
  {
    "name": "iShares Currency Hedged MSCI EAFE Small-Cap ETF",
    "symbol": "HSCZ"
  },
  {
    "name": "Helius Medical Technologies, Inc.",
    "symbol": "HSDT"
  },
  {
    "name": "Himalaya Shipping Ltd.",
    "symbol": "HSHP"
  },
  {
    "name": "Henry Schein",
    "symbol": "HSIC"
  },
  {
    "name": "Heidrick & Struggles",
    "symbol": "HSII"
  },
  {
    "name": "First Trust Horizon Managed Volatility Small/Mid ETF",
    "symbol": "HSMV"
  },
  {
    "name": "Hudson Global",
    "symbol": "HSON"
  },
  {
    "name": "Horizon Space Acquisition I Corp",
    "symbol": "HSPO"
  },
  {
    "name": "Horizon Space Acquisition I Corp",
    "symbol": "HSPOR"
  },
  {
    "name": "Horizon Space Acquisition I Corp.",
    "symbol": "HSPOU"
  },
  {
    "name": "HORIZON SPACE ACQUISITION I CORP C/WTS 03/02/2029 (TO PUR ORD)",
    "symbol": "HSPOW"
  },
  {
    "name": "HORIZON SPACE ACQUISITION II Corp",
    "symbol": "HSPT"
  },
  {
    "name": "HORIZON SPACE ACQUISITION II Corp",
    "symbol": "HSPTR"
  },
  {
    "name": "Horizon Space Acquisition II Corp.",
    "symbol": "HSPTU"
  },
  {
    "name": "Host",
    "symbol": "HST"
  },
  {
    "name": "HealthStream",
    "symbol": "HSTM"
  },
  {
    "name": "Hershey",
    "symbol": "HSY"
  },
  {
    "name": "Hersha Hospitality",
    "symbol": "HT"
  },
  {
    "name": "Hartford Schroders Tax-Aware Bond ETF",
    "symbol": "HTAB"
  },
  {
    "name": "Macquarie National High-Yield Municipal Bond ETF",
    "symbol": "HTAX"
  },
  {
    "name": "HomeTrust Bancshares, Inc.",
    "symbol": "HTB"
  },
  {
    "name": "Heritage Commerce",
    "symbol": "HTBK"
  },
  {
    "name": "High-Trend International Group",
    "symbol": "HTCO"
  },
  {
    "name": "HeartCore Enterprises",
    "symbol": "HTCR"
  },
  {
    "name": "John Hancock Tax-Advantaged Dividend Income Fund",
    "symbol": "HTD"
  },
  {
    "name": "ROBO Global Healthcare Technology and Innovation ETF",
    "symbol": "HTEC"
  },
  {
    "name": "Horizon Technology Finance Corp",
    "symbol": "HTFB"
  },
  {
    "name": "Horizon Technology Finance Corp",
    "symbol": "HTFC"
  },
  {
    "name": "Hercules Capital",
    "symbol": "HTGC"
  },
  {
    "name": "Hilltop",
    "symbol": "HTH"
  },
  {
    "name": "H World Group",
    "symbol": "HTHT"
  },
  {
    "name": "Heartland",
    "symbol": "HTLD"
  },
  {
    "name": "Heartland Financial USA",
    "symbol": "HTLF"
  },
  {
    "name": "HomesToLife",
    "symbol": "HTLM"
  },
  {
    "name": "H2O AMERICA",
    "symbol": "HTO"
  },
  {
    "name": "Fusion Fuel Green PLC",
    "symbol": "HTOO"
  },
  {
    "name": "Fusion Fuel Green PLC Warrant",
    "symbol": "HTOOW"
  },
  {
    "name": "Hartford Total Return Bond ETF",
    "symbol": "HTRB"
  },
  {
    "name": "Hull Tactical US ETF",
    "symbol": "HTUS"
  },
  {
    "name": "John Hancock Tax Advantage Global Shareholder Yield Fund",
    "symbol": "HTY"
  },
  {
    "name": "Hertz Global Holdings, Inc.",
    "symbol": "HTZ"
  },
  {
    "name": "HERTZ GLOBAL HOLDINGS, INC.",
    "symbol": "HTZWW"
  },
  {
    "name": "Huake Holding Biology Co Ltd",
    "symbol": "HUAK"
  },
  {
    "name": "Hubbell",
    "symbol": "HUBB"
  },
  {
    "name": "HUB Security",
    "symbol": "HUBC"
  },
  {
    "name": "HUB CYBER SECURITY LTD C/WTS 27/02/2028 (TO PUR ORD)",
    "symbol": "HUBCW"
  },
  {
    "name": "Hub Cyber Security Equity Warrant Exp 22 August 2025",
    "symbol": "HUBCZ"
  },
  {
    "name": "Hub",
    "symbol": "HUBG"
  },
  {
    "name": "HubSpot",
    "symbol": "HUBS"
  },
  {
    "name": "Huadi International Group Co., Ltd.",
    "symbol": "HUDI"
  },
  {
    "name": "HUHUTECH International Group",
    "symbol": "HUHU"
  },
  {
    "name": "Huize Holding Ltd",
    "symbol": "HUIZ"
  },
  {
    "name": "Humana",
    "symbol": "HUM"
  },
  {
    "name": "Humacyte, Inc.",
    "symbol": "HUMA"
  },
  {
    "name": "Humacyte, Inc. Warrant 2026/08/27 11.5C",
    "symbol": "HUMAW"
  },
  {
    "name": "Roundhill Humanoid Robotics ETF",
    "symbol": "HUMN"
  },
  {
    "name": "Huntsman",
    "symbol": "HUN"
  },
  {
    "name": "TuHURA Biosciences, Inc.",
    "symbol": "HURA"
  },
  {
    "name": "Hurco",
    "symbol": "HURC"
  },
  {
    "name": "Huron Consulting",
    "symbol": "HURN"
  },
  {
    "name": "Houston American",
    "symbol": "HUSA"
  },
  {
    "name": "First Trust Horizon Managed Volatility Domestic ETF",
    "symbol": "HUSV"
  },
  {
    "name": "Hut 8 Mining Corp",
    "symbol": "HUT"
  },
  {
    "name": "Huya Inc.",
    "symbol": "HUYA"
  },
  {
    "name": "Advisorshares Hvac And Industrials ETF",
    "symbol": "HVAC"
  },
  {
    "name": "Hennessy Capital Investment Corp VII",
    "symbol": "HVII"
  },
  {
    "name": "Hennessy Capital Investment Corp VII",
    "symbol": "HVIIR"
  },
  {
    "name": "Hennessy Capital Investment Corp VII",
    "symbol": "HVIIU"
  },
  {
    "name": "Haverty Furniture",
    "symbol": "HVT"
  },
  {
    "name": "Haverty Furniture",
    "symbol": "HVT.A"
  },
  {
    "name": "Themes US Infrastructure ETF",
    "symbol": "HWAY"
  },
  {
    "name": "Hawthorn Bancshares",
    "symbol": "HWBK"
  },
  {
    "name": "Hancock Whitney Corp.",
    "symbol": "HWC"
  },
  {
    "name": "Hancock Whitney Corp.",
    "symbol": "HWCPL"
  },
  {
    "name": "Hancock Whitney Corp",
    "symbol": "HWCPZ"
  },
  {
    "name": "HW Electro",
    "symbol": "HWEP"
  },
  {
    "name": "HWH INTERNATIONAL INC",
    "symbol": "HWH"
  },
  {
    "name": "Hawkins",
    "symbol": "HWKN"
  },
  {
    "name": "Howmet Aerospace Inc.",
    "symbol": "HWM"
  },
  {
    "name": "Hotchkis & Wiley SMID Cap Diversified Value Fund",
    "symbol": "HWSM"
  },
  {
    "name": "NASDAQ Golden Dragon China Index",
    "symbol": "HXC"
  },
  {
    "name": "Haoxin Holdings Ltd",
    "symbol": "HXHX"
  },
  {
    "name": "Hexcel",
    "symbol": "HXL"
  },
  {
    "name": "Hyster-Yale Materials Handling",
    "symbol": "HY"
  },
  {
    "name": "Haymaker Acquisition Corp 4",
    "symbol": "HYAC"
  },
  {
    "name": "Haymaker Acquisition Corp. 4",
    "symbol": "HYAC.U"
  },
  {
    "name": "Haymaker Acquisition Corp 4 Warrant",
    "symbol": "HYAC.WS"
  },
  {
    "name": "iShares BB Rated Corporate Bond ETF",
    "symbol": "HYBB"
  },
  {
    "name": "NEOS Enhanced Income Credit Select ETF",
    "symbol": "HYBI"
  },
  {
    "name": "Spdr Blackstone High Income ETF",
    "symbol": "HYBL"
  },
  {
    "name": "TCW High Yield Bond ETF",
    "symbol": "HYBX"
  },
  {
    "name": "VanEck High Yield Muni ETF",
    "symbol": "HYD"
  },
  {
    "name": "iShares High Yield Systematic Bond ETF",
    "symbol": "HYDB"
  },
  {
    "name": "Global X Hydrogen ETF",
    "symbol": "HYDR"
  },
  {
    "name": "Xtrackers Low Beta High Yield Bond ETF",
    "symbol": "HYDW"
  },
  {
    "name": "VanEck Emerging Markets High Yield Bond ETF",
    "symbol": "HYEM"
  },
  {
    "name": "AB HIGH YIELD ETF",
    "symbol": "HYFI"
  },
  {
    "name": "Hydrofarm Holdings Group, Inc.",
    "symbol": "HYFM"
  },
  {
    "name": "iShares iBoxx $ High Yield Corporate Bond ETF",
    "symbol": "HYG"
  },
  {
    "name": "iShares Interest Rate Hedged High Yield Bond ETF",
    "symbol": "HYGH"
  },
  {
    "name": "ISHARES INFLATION HEDGED HIGH YIELD BOND ETF",
    "symbol": "HYGI"
  },
  {
    "name": "FlexShares High Yield Value-Scored Bond Index Fund",
    "symbol": "HYGV"
  },
  {
    "name": "iShares High Yield Corporate Bond Buywrite Strategy ETF",
    "symbol": "HYGW"
  },
  {
    "name": "ProShares High Yield-Interest Rate Hedged ETF",
    "symbol": "HYHG"
  },
  {
    "name": "Western Asset High Yield Defined Opportunity Fund",
    "symbol": "HYI"
  },
  {
    "name": "WisdomTree Alternative Income Fund",
    "symbol": "HYIN"
  },
  {
    "name": "VEST 2 YEAR INTEREST RATE HEDGE ETF",
    "symbol": "HYKE"
  },
  {
    "name": "Xtrackers USD High Yield Corporate Bond ETF",
    "symbol": "HYLB"
  },
  {
    "name": "Hyliion Holdings Corp.",
    "symbol": "HYLN"
  },
  {
    "name": "First Trust Exchange-Traded Fund IV First Trust Tactical High Yield ETF",
    "symbol": "HYLS"
  },
  {
    "name": "SPDR Nuveen ICE High Yield Municipal Bond ETF",
    "symbol": "HYMB"
  },
  {
    "name": "Hycroft Mining Holding Corporation",
    "symbol": "HYMC"
  },
  {
    "name": "Hycroft Mining Holding Corp. Warrant 2021/10/06 11.5C",
    "symbol": "HYMCL"
  },
  {
    "name": "HYCROFT MINING HOLDING CORPORATION C/WTS 29/05/2025 (TO PUR COM)",
    "symbol": "HYMCW"
  },
  {
    "name": "Hycroft Mining Holding Corporation Warrants 2022/10/22 44.82C",
    "symbol": "HYMCZ"
  },
  {
    "name": "Hyperion DeFi, Inc.",
    "symbol": "HYPD"
  },
  {
    "name": "Hyperfine",
    "symbol": "HYPR"
  },
  {
    "name": "XTRACKERS RISK MANAGED USD HIGH YIELD STRATEGY ETF",
    "symbol": "HYRM"
  },
  {
    "name": "PIMCO 0-5 Year High Yield Corporate Bond Index Exchange-Traded Fund",
    "symbol": "HYS"
  },
  {
    "name": "BONDBLOXX USD HIGH YIELD BOND SECTOR ROTATION ETF",
    "symbol": "HYSA"
  },
  {
    "name": "Columbia Short Duration High Yield Etf",
    "symbol": "HYSD"
  },
  {
    "name": "BlackRock Corporate High Yield Fund, Inc",
    "symbol": "HYT"
  },
  {
    "name": "FT Vest High Yield & Target Income ETF",
    "symbol": "HYTI"
  },
  {
    "name": "CP High Yield Trend ETF",
    "symbol": "HYTR"
  },
  {
    "name": "Xtrackers High Beta High Yield Bond ETF",
    "symbol": "HYUP"
  },
  {
    "name": "iShares ESG Advanced High Yield Corporate Bond ETF",
    "symbol": "HYXF"
  },
  {
    "name": "iShares International High Yield Bond ETF",
    "symbol": "HYXU"
  },
  {
    "name": "WisdomTree Interest Rate Hedged High Yield Bond Fund",
    "symbol": "HYZD"
  },
  {
    "name": "Horizon Global",
    "symbol": "HZN"
  },
  {
    "name": "MarineMax",
    "symbol": "HZO"
  },
  {
    "name": "IAC Inc",
    "symbol": "IAC"
  },
  {
    "name": "IAC Inc",
    "symbol": "IACVV"
  },
  {
    "name": "Voya Asia Pacific High Dividend Equity Income Fund",
    "symbol": "IAE"
  },
  {
    "name": "Aberdeen Australia Equity Fund Inc",
    "symbol": "IAF"
  },
  {
    "name": "Iamgold",
    "symbol": "IAG"
  },
  {
    "name": "iShares Core International Aggregate Bond ETF",
    "symbol": "IAGG"
  },
  {
    "name": "iShares U.S. Broker-Dealers & Securities Exchanges ETF",
    "symbol": "IAI"
  },
  {
    "name": "iShares U.S. Insurance ETF",
    "symbol": "IAK"
  },
  {
    "name": "Innovator MSCI EAFE Power Buffer ETF - April",
    "symbol": "IAPR"
  },
  {
    "name": "Integra Lifesciences",
    "symbol": "IART"
  },
  {
    "name": "Integral Ad Science Holding",
    "symbol": "IAS"
  },
  {
    "name": "iShares U.S. Regional Banks ETF",
    "symbol": "IAT"
  },
  {
    "name": "iShares Gold Trust",
    "symbol": "IAU"
  },
  {
    "name": "Innovator International Developed Power Buffer ETF",
    "symbol": "IAUG"
  },
  {
    "name": "NEOS Gold High Income ETF",
    "symbol": "IAUI"
  },
  {
    "name": "iShares Gold Trust Micro",
    "symbol": "IAUM"
  },
  {
    "name": "I-80 Gold Corp",
    "symbol": "IAUX"
  },
  {
    "name": "IB Acquisition Corp",
    "symbol": "IBAC"
  },
  {
    "name": "IB ACQUISITION CORP COM USD0.0001 (SUB/RIGHTS)",
    "symbol": "IBACR"
  },
  {
    "name": "IB Acquisition Corp",
    "symbol": "IBACU"
  },
  {
    "name": "IShares Energy Storage & Materials ETF",
    "symbol": "IBAT"
  },
  {
    "name": "iShares Biotechnology ETF",
    "symbol": "IBB"
  },
  {
    "name": "Invesco Nasdaq Biotechnology ETF",
    "symbol": "IBBQ"
  },
  {
    "name": "ISHARES IBONDS DEC 2035 TERM CORPORATE ETF",
    "symbol": "IBCA"
  },
  {
    "name": "Independent Bank Corp (Ionia MI)",
    "symbol": "IBCP"
  },
  {
    "name": "Inspire Corporate Bond ETF",
    "symbol": "IBD"
  },
  {
    "name": "iShares iBonds Dec 2021 Term Corporate ETF",
    "symbol": "IBDM"
  },
  {
    "name": "iShares iBonds Dec 2025 Term Corporate ETF",
    "symbol": "IBDQ"
  },
  {
    "name": "iShares iBonds Dec 2026 Term Corporate ETF",
    "symbol": "IBDR"
  },
  {
    "name": "iShares iBonds Dec 2027 Term Corporate ETF",
    "symbol": "IBDS"
  },
  {
    "name": "iShares iBonds Dec 2028 Term Corporate ETF",
    "symbol": "IBDT"
  },
  {
    "name": "iShares iBonds Dec 2029 Term Corporate ETF",
    "symbol": "IBDU"
  },
  {
    "name": "iShares iBonds Dec 2030 Term Corporate ETF",
    "symbol": "IBDV"
  },
  {
    "name": "iShares iBonds Dec 2031 Term Corporate ETF",
    "symbol": "IBDW"
  },
  {
    "name": "ISHARES IBONDS DEC 2032 TERM CORPORATE ETF",
    "symbol": "IBDX"
  },
  {
    "name": "ISHARES IBONDS DEC 2033 TERM CORPORATE ETF",
    "symbol": "IBDY"
  },
  {
    "name": "iShares iBonds Dec 2034 Term Corporate ETF",
    "symbol": "IBDZ"
  },
  {
    "name": "IBEX Ltd.",
    "symbol": "IBEX"
  },
  {
    "name": "Innovation Beverage Group Ltd",
    "symbol": "IBG"
  },
  {
    "name": "iShares iBonds Dec 2044 Term Treasury ETF",
    "symbol": "IBGA"
  },
  {
    "name": "iShares iBonds Dec 2045 Term Treasury ETF",
    "symbol": "IBGB"
  },
  {
    "name": "iShares iBonds Dec 2054 Term Treasury ETF",
    "symbol": "IBGK"
  },
  {
    "name": "iShares iBonds Dec 2055 Term Treasury ETF",
    "symbol": "IBGL"
  },
  {
    "name": "iShares iBonds 2025 Term High Yield and Income ETF",
    "symbol": "IBHE"
  },
  {
    "name": "iShares iBonds 2026 Term High Yield and Income ETF",
    "symbol": "IBHF"
  },
  {
    "name": "iShares iBonds 2027 Term High Yield and Income ETF",
    "symbol": "IBHG"
  },
  {
    "name": "iShares iBonds 2028 Term High Yield and Income ETF",
    "symbol": "IBHH"
  },
  {
    "name": "iShares iBonds 2029 Term High Yield and Income ETF",
    "symbol": "IBHI"
  },
  {
    "name": "Ishares Ibonds 2030 Term High Yield And Income Etf",
    "symbol": "IBHJ"
  },
  {
    "name": "iShares iBonds 2031 Term High Yield And Income ETF",
    "symbol": "IBHK"
  },
  {
    "name": "iShares iBonds 2032 Term High Yield and Income ETF",
    "symbol": "IBHL"
  },
  {
    "name": "ISHARES IBONDS OCT 2025 TERM TIPS ETF",
    "symbol": "IBIB"
  },
  {
    "name": "ISHARES IBONDS OCT 2026 TERM TIPS ETF",
    "symbol": "IBIC"
  },
  {
    "name": "ISHARES IBONDS OCT 2027 TERM TIPS ETF",
    "symbol": "IBID"
  },
  {
    "name": "ISHARES IBONDS OCT 2028 TERM TIPS ETF",
    "symbol": "IBIE"
  },
  {
    "name": "iShares iBonds Oct 2029 Term Tips ETF",
    "symbol": "IBIF"
  },
  {
    "name": "Ishares Ibonds Oct 2030 Term Tips Etf",
    "symbol": "IBIG"
  },
  {
    "name": "Ishares Ibonds Oct 2031 Term Tips Etf",
    "symbol": "IBIH"
  },
  {
    "name": "ISHARES IBONDS OCT 2032 TERM TIPS ETF",
    "symbol": "IBII"
  },
  {
    "name": "Ishares Ibonds Oct 2033 Term Tips Etf",
    "symbol": "IBIJ"
  },
  {
    "name": "iShares iBonds Oct 2034 Term Tips ETF",
    "symbol": "IBIK"
  },
  {
    "name": "ISHARES IBONDS OCT 2035 TERM TIPS ETF",
    "symbol": "IBIL"
  },
  {
    "name": "iBio",
    "symbol": "IBIO"
  },
  {
    "name": "iShares Bitcoin Trust ETF",
    "symbol": "IBIT"
  },
  {
    "name": "Interactive Brokers",
    "symbol": "IBKR"
  },
  {
    "name": "iShares Blockchain and Tech ETF",
    "symbol": "IBLC"
  },
  {
    "name": "Blue Room Acquisition Corp.",
    "symbol": "IBLUU"
  },
  {
    "name": "IBM",
    "symbol": "IBM"
  },
  {
    "name": "iShares iBonds Dec 2025 Term Muni Bond ETF",
    "symbol": "IBMN"
  },
  {
    "name": "iShares iBonds Dec 2026 Term Muni Bond ETF",
    "symbol": "IBMO"
  },
  {
    "name": "iShares iBonds Dec 2027 Term Muni Bond ETF",
    "symbol": "IBMP"
  },
  {
    "name": "iShares iBonds Dec 2028 Term Muni Bond ETF",
    "symbol": "IBMQ"
  },
  {
    "name": "ISHARES IBONDS DEC 2029 TERM MUNI BOND ETF",
    "symbol": "IBMR"
  },
  {
    "name": "iShares iBonds Dec 2030 Term Muni Bond ETF",
    "symbol": "IBMS"
  },
  {
    "name": "iShares iBonds Dec 2031 Term Muni Bond ETF",
    "symbol": "IBMT"
  },
  {
    "name": "ICICI Bank",
    "symbol": "IBN"
  },
  {
    "name": "SPDR Bloomberg International Corporate Bond ETF",
    "symbol": "IBND"
  },
  {
    "name": "Impact Biomedical, Inc.",
    "symbol": "IBO"
  },
  {
    "name": "International Bancshares",
    "symbol": "IBOC"
  },
  {
    "name": "VanEck Robotics ETF",
    "symbol": "IBOT"
  },
  {
    "name": "Installed Building",
    "symbol": "IBP"
  },
  {
    "name": "iShares Neuroscience and Healthcare ETF",
    "symbol": "IBRN"
  },
  {
    "name": "ImmunityBio, Inc.",
    "symbol": "IBRX"
  },
  {
    "name": "Ibotta Inc",
    "symbol": "IBTA"
  },
  {
    "name": "iShares iBonds Dec 2024 Term Treasury ETF",
    "symbol": "IBTE"
  },
  {
    "name": "iShares iBonds Dec 2025 Term Treasury ETF",
    "symbol": "IBTF"
  },
  {
    "name": "iShares iBonds Dec 2026 Term Treasury ETF",
    "symbol": "IBTG"
  },
  {
    "name": "iShares iBonds Dec 2027 Term Treasury ETF",
    "symbol": "IBTH"
  },
  {
    "name": "iShares iBonds Dec 2028 Term Treasury ETF",
    "symbol": "IBTI"
  },
  {
    "name": "iShares iBonds Dec 2029 Term Treasury ETF",
    "symbol": "IBTJ"
  },
  {
    "name": "iShares iBonds Dec 2030 Term Treasury ETF",
    "symbol": "IBTK"
  },
  {
    "name": "iShares iBonds Dec 2031 Term Treasury ETF",
    "symbol": "IBTL"
  },
  {
    "name": "iShares iBonds Dec 2032 Term Treasury ETF",
    "symbol": "IBTM"
  },
  {
    "name": "ISHARES IBONDS DEC 2033 TERM TREASURY ETF",
    "symbol": "IBTO"
  },
  {
    "name": "iShares iBonds Dec 2034 Term Treasury ETF",
    "symbol": "IBTP"
  },
  {
    "name": "iShares iBonds Dec 2035 Term Treasury ETF",
    "symbol": "IBTQ"
  },
  {
    "name": "Independent Bank",
    "symbol": "IBTX"
  },
  {
    "name": "Innovator International Developed 10 Buffer ETF - Quarterly",
    "symbol": "IBUF"
  },
  {
    "name": "Amplify Online Retail ETF",
    "symbol": "IBUY"
  },
  {
    "name": "InfraCap Equity Income Fund ETF",
    "symbol": "ICAP"
  },
  {
    "name": "ImmuCell",
    "symbol": "ICCC"
  },
  {
    "name": "IceCure Medical Ltd.",
    "symbol": "ICCM"
  },
  {
    "name": "Intercontinental Exchange",
    "symbol": "ICE"
  },
  {
    "name": "iShares Select U.S. REIT ETF",
    "symbol": "ICF"
  },
  {
    "name": "ICF International Inc",
    "symbol": "ICFI"
  },
  {
    "name": "Intchains Group Ltd.",
    "symbol": "ICG"
  },
  {
    "name": "Ichor Holdings Ltd.",
    "symbol": "ICHR"
  },
  {
    "name": "ICL Group",
    "symbol": "ICL"
  },
  {
    "name": "iShares Global Clean Energy ETF",
    "symbol": "ICLN"
  },
  {
    "name": "INVESCO AAA CLO FLOATING RATE NOTE ETF",
    "symbol": "ICLO"
  },
  {
    "name": "Icon PLC",
    "symbol": "ICLR"
  },
  {
    "name": "Investcorp Credit Management Bdc",
    "symbol": "ICMB"
  },
  {
    "name": "Bitwise COIN Option Income Strategy ETF",
    "symbol": "ICOI"
  },
  {
    "name": "Icon Energy Corp.",
    "symbol": "ICON"
  },
  {
    "name": "iShares Copper and Metals Mining ETF",
    "symbol": "ICOP"
  },
  {
    "name": "Pacer Developed Markets International Cash Cows 100 ETF",
    "symbol": "ICOW"
  },
  {
    "name": "iShares Ultra Short-Term Bond Active ETF",
    "symbol": "ICSH"
  },
  {
    "name": "SeaStar Medical Holding Corporation",
    "symbol": "ICU"
  },
  {
    "name": "SeaStar Medical Holding Corporation",
    "symbol": "ICUCW"
  },
  {
    "name": "ICU Medical",
    "symbol": "ICUI"
  },
  {
    "name": "iShares Convertible Bond ETF",
    "symbol": "ICVT"
  },
  {
    "name": "Idacorp",
    "symbol": "IDA"
  },
  {
    "name": "T Stamp Inc.",
    "symbol": "IDAI"
  },
  {
    "name": "ISHARES FUTURE CLOUD 5G AND TECH ETF",
    "symbol": "IDAT"
  },
  {
    "name": "InterDigital",
    "symbol": "IDCC"
  },
  {
    "name": "Voya Infrastructure Industrials and Materials Fund",
    "symbol": "IDE"
  },
  {
    "name": "INNOVATOR INTERNATIONAL DEVELOPED POWER BUFFER ETF - DECEMBER",
    "symbol": "IDEC"
  },
  {
    "name": "iShares Defense Industrials Active ETF",
    "symbol": "IDEF"
  },
  {
    "name": "iShares Core MSCI International Developed Markets ETF",
    "symbol": "IDEV"
  },
  {
    "name": "ISHARES U.S. DIGITAL INFRASTRUCTURE AND REAL ESTATE ETF",
    "symbol": "IDGT"
  },
  {
    "name": "Invesco S&P International Developed Quality ETF",
    "symbol": "IDHQ"
  },
  {
    "name": "Invesco S&P International Developed Low Volatility ETF",
    "symbol": "IDLV"
  },
  {
    "name": "Invesco S&P International Developed Momentum ETF",
    "symbol": "IDMO"
  },
  {
    "name": "Intellicheck Mobilisa",
    "symbol": "IDN"
  },
  {
    "name": "iShares Genomics Immunology and Healthcare ETF",
    "symbol": "IDNA"
  },
  {
    "name": "ALPS International Sector Dividend Dogs ETF",
    "symbol": "IDOG"
  },
  {
    "name": "Idaho Strategic Resources Inc",
    "symbol": "IDR"
  },
  {
    "name": "iShares Self-Driving EV and Tech ETF",
    "symbol": "IDRV"
  },
  {
    "name": "IDT Corp",
    "symbol": "IDT"
  },
  {
    "name": "iShares U.S. Utilities ETF",
    "symbol": "IDU"
  },
  {
    "name": "APTUS INTERNATIONAL ENHANCED YIELD ETF",
    "symbol": "IDUB"
  },
  {
    "name": "iShares International Select Dividend ETF",
    "symbol": "IDV"
  },
  {
    "name": "Amplify CWP International Enhanced Dividend Income ETF",
    "symbol": "IDVO"
  },
  {
    "name": "The Opal International Dividend Income ETF",
    "symbol": "IDVZ"
  },
  {
    "name": "VanEck Indonesia Index ETF",
    "symbol": "IDX"
  },
  {
    "name": "IDEXX Laboratories",
    "symbol": "IDXX"
  },
  {
    "name": "IDEAYA Biosciences",
    "symbol": "IDYA"
  },
  {
    "name": "Ivanhoe Electric Inc.",
    "symbol": "IE"
  },
  {
    "name": "iShares U.S. Consumer Focused ETF",
    "symbol": "IEDI"
  },
  {
    "name": "iShares 7-10 Year Treasury Bond ETF",
    "symbol": "IEF"
  },
  {
    "name": "iShares Core MSCI EAFE ETF",
    "symbol": "IEFA"
  },
  {
    "name": "iShares 3-7 Year Treasury Bond ETF",
    "symbol": "IEI"
  },
  {
    "name": "iShares Core MSCI Emerging Markets ETF",
    "symbol": "IEMG"
  },
  {
    "name": "iShares U.S. Oil & Gas Exploration & Production ETF",
    "symbol": "IEO"
  },
  {
    "name": "Icahn Enterprises LP",
    "symbol": "IEP"
  },
  {
    "name": "Lazard International Dynamic Equity ETF",
    "symbol": "IEQ"
  },
  {
    "name": "IES Holdings, Inc.",
    "symbol": "IESC"
  },
  {
    "name": "iShares U.S. Tech Independence Focused ETF",
    "symbol": "IETC"
  },
  {
    "name": "iShares Core MSCI Europe ETF",
    "symbol": "IEUR"
  },
  {
    "name": "iShares MSCI Europe Small-Cap ETF",
    "symbol": "IEUS"
  },
  {
    "name": "iShares Europe ETF",
    "symbol": "IEV"
  },
  {
    "name": "IDEX Corp",
    "symbol": "IEX"
  },
  {
    "name": "iShares U.S. Oil Equipment & Services ETF",
    "symbol": "IEZ"
  },
  {
    "name": "Infobird Co., Ltd",
    "symbol": "IFBD"
  },
  {
    "name": "Innovator International Developed Power Buffer ETF - February",
    "symbol": "IFEB"
  },
  {
    "name": "ETRACS IFED INVEST WITH THE FED TR INDEX ETN",
    "symbol": "IFED"
  },
  {
    "name": "International Flavors & Fragrances",
    "symbol": "IFF"
  },
  {
    "name": "iShares International Developed Real Estate ETF",
    "symbol": "IFGL"
  },
  {
    "name": "VictoryShares International Free Cash Flow ETF",
    "symbol": "IFLO"
  },
  {
    "name": "The India Fund Inc",
    "symbol": "IFN"
  },
  {
    "name": "iShares U.S. Infrastructure ETF",
    "symbol": "IFRA"
  },
  {
    "name": "InflaRx N.V.",
    "symbol": "IFRX"
  },
  {
    "name": "Intercorp Financial Services Inc.",
    "symbol": "IFS"
  },
  {
    "name": "First Trust Dorsey Wright International Focus 5 ETF",
    "symbol": "IFV"
  },
  {
    "name": "Principal Investment Grade Corporate Active ETF",
    "symbol": "IG"
  },
  {
    "name": "Voya Global Advantage and Premium Opportunity Fund",
    "symbol": "IGA"
  },
  {
    "name": "iShares Interest Rate Hedged Long-Term Corporate Bond ETF",
    "symbol": "IGBH"
  },
  {
    "name": "IGC Pharma",
    "symbol": "IGC"
  },
  {
    "name": "TCW Corporate Bond ETF",
    "symbol": "IGCB"
  },
  {
    "name": "Voya Global Equity Dividend and Premium Opportunity Fund",
    "symbol": "IGD"
  },
  {
    "name": "iShares North American Natural Resources ETF",
    "symbol": "IGE"
  },
  {
    "name": "iShares Investment Grade Systematic Bond ETF",
    "symbol": "IGEB"
  },
  {
    "name": "iShares Global Infrastructure ETF",
    "symbol": "IGF"
  },
  {
    "name": "ProShares Investment Grade Interest Rate Hedged",
    "symbol": "IGHG"
  },
  {
    "name": "Western Asset Investment Grade Defined Opportunity Trust Inc.",
    "symbol": "IGI"
  },
  {
    "name": "iShares 5-10 Year Investment Grade Corporate Bond ETF",
    "symbol": "IGIB"
  },
  {
    "name": "International General Insurance Holdings Ltd",
    "symbol": "IGIC"
  },
  {
    "name": "iShares 10+ Year Investment Grade Corporate Bond ETF",
    "symbol": "IGLB"
  },
  {
    "name": "FT Vest Gold Strategy Target Income ETF",
    "symbol": "IGLD"
  },
  {
    "name": "iShares Expanded Tech Sector ETF",
    "symbol": "IGM"
  },
  {
    "name": "BITWISE GME OPTION INCOME STRATEGY ETF",
    "symbol": "IGME"
  },
  {
    "name": "IGM Biosciences",
    "symbol": "IGMS"
  },
  {
    "name": "iShares International Treasury Bond ETF",
    "symbol": "IGOV"
  },
  {
    "name": "INVESCO AI AND NEXT GEN SOFTWARE ETF",
    "symbol": "IGPT"
  },
  {
    "name": "CBRE Clarion Global Real Estate Income Fund",
    "symbol": "IGR"
  },
  {
    "name": "iShares International Dividend Growth ETF",
    "symbol": "IGRO"
  },
  {
    "name": "iShares 1-5 Year Investment Grade Corporate Bond ETF",
    "symbol": "IGSB"
  },
  {
    "name": "INNOVATOR GRADIENT TACTICAL ROTATION STRATEGY ETF",
    "symbol": "IGTR"
  },
  {
    "name": "iShares Expanded Tech-Software Sector ETF",
    "symbol": "IGV"
  },
  {
    "name": "iHuman",
    "symbol": "IH"
  },
  {
    "name": "iShares Cybersecurity and Tech ETF",
    "symbol": "IHAK"
  },
  {
    "name": "Voya Emerging Markets High Dividend Equity Fund",
    "symbol": "IHD"
  },
  {
    "name": "WisdomTree International Hedged Quality Dividend Growth Fund",
    "symbol": "IHDG"
  },
  {
    "name": "iShares U.S. Pharmaceuticals ETF",
    "symbol": "IHE"
  },
  {
    "name": "iShares U.S. Healthcare Providers ETF",
    "symbol": "IHF"
  },
  {
    "name": "InterContinental Hotels Group PLC",
    "symbol": "IHG"
  },
  {
    "name": "iShares U.S. Medical Devices ETF",
    "symbol": "IHI"
  },
  {
    "name": "iHeartMedia, Inc.",
    "symbol": "IHRT"
  },
  {
    "name": "IHS Holding Ltd",
    "symbol": "IHS"
  },
  {
    "name": "InnSuites Hospitality",
    "symbol": "IHT"
  },
  {
    "name": "VanEck International High Yield Bond ETF",
    "symbol": "IHY"
  },
  {
    "name": "Invesco High Yield Bond Factor ETF",
    "symbol": "IHYF"
  },
  {
    "name": "MS India Investment Fund",
    "symbol": "IIF"
  },
  {
    "name": "Invesco Investment Grade Defensive ETF",
    "symbol": "IIGD"
  },
  {
    "name": "Information",
    "symbol": "III"
  },
  {
    "name": "Insteel",
    "symbol": "IIIN"
  },
  {
    "name": "I3 Verticals Inc.",
    "symbol": "IIIV"
  },
  {
    "name": "Invesco Insured Municipal Income Trust",
    "symbol": "IIM"
  },
  {
    "name": "Inspira Technologies Oxy B.H.N. Ltd.",
    "symbol": "IINN"
  },
  {
    "name": "Inspira Technologies Oxy BHN Ltd Warrant",
    "symbol": "IINNW"
  },
  {
    "name": "Innovative Industrial Properties Inc",
    "symbol": "IIPR"
  },
  {
    "name": "Innovator MSCI EAFE Power Buffer ETF - January",
    "symbol": "IJAN"
  },
  {
    "name": "iShares Core S&P Mid-Cap ETF",
    "symbol": "IJH"
  },
  {
    "name": "iShares S&P Mid-Cap 400 Value ETF",
    "symbol": "IJJ"
  },
  {
    "name": "iShares S&P Mid-Cap 400 Growth ETF",
    "symbol": "IJK"
  },
  {
    "name": "iShares Core S&P Small-Cap ETF",
    "symbol": "IJR"
  },
  {
    "name": "iShares S&P Small-Cap 600 Value ETF",
    "symbol": "IJS"
  },
  {
    "name": "iShares S&P Small-Cap 600 Growth ETF",
    "symbol": "IJT"
  },
  {
    "name": "Innovator MSCI EAFE Power Buffer ETF - July",
    "symbol": "IJUL"
  },
  {
    "name": "Innovator International Developed Power Buffer ETF - June",
    "symbol": "IJUN"
  },
  {
    "name": "Ikena Oncology, Inc.",
    "symbol": "IKNA"
  },
  {
    "name": "Inhibikase Therapeutics, Inc.",
    "symbol": "IKT"
  },
  {
    "name": "Intelligent Living Application Group",
    "symbol": "ILAG"
  },
  {
    "name": "iShares Morningstar U.S. Equity ETF",
    "symbol": "ILCB"
  },
  {
    "name": "iShares Morningstar Growth ETF",
    "symbol": "ILCG"
  },
  {
    "name": "iShares Morningstar Value ETF",
    "symbol": "ILCV"
  },
  {
    "name": "First Trust Innovation Leaders ETF",
    "symbol": "ILDR"
  },
  {
    "name": "iShares Latin America 40 ETF",
    "symbol": "ILF"
  },
  {
    "name": "iShares Lithium Miners and Producers ETF",
    "symbol": "ILIT"
  },
  {
    "name": "Triller Group Inc.",
    "symbol": "ILLR"
  },
  {
    "name": "TRILLER GROUP INC C/WTS 14/11/2027 (TO PUR COM)",
    "symbol": "ILLRW"
  },
  {
    "name": "Illumina",
    "symbol": "ILMN"
  },
  {
    "name": "Illumina Inc",
    "symbol": "ILMNV"
  },
  {
    "name": "AB International Low Volatility Equity ETF",
    "symbol": "ILOW"
  },
  {
    "name": "Industrial Logistics Properties Trust",
    "symbol": "ILPT"
  },
  {
    "name": "BROOKMONT CATASTROPHIC BOND ETF",
    "symbol": "ILS"
  },
  {
    "name": "iShares Core 10+ Year USD Bond ETF",
    "symbol": "ILTB"
  },
  {
    "name": "I-MAB",
    "symbol": "IMAB"
  },
  {
    "name": "IMAC Holdings, Inc. Warrant",
    "symbol": "IMACW"
  },
  {
    "name": "Innovator International Developed Power Buffer ETF - March",
    "symbol": "IMAR"
  },
  {
    "name": "Imax",
    "symbol": "IMAX"
  },
  {
    "name": "Innovator International Developed Power Buffer ETF - May",
    "symbol": "IMAY"
  },
  {
    "name": "iShares Morningstar Mid-Cap ETF",
    "symbol": "IMCB"
  },
  {
    "name": "IM Cannabis Corp",
    "symbol": "IMCC"
  },
  {
    "name": "iShares Morningstar Mid-Cap Growth ETF",
    "symbol": "IMCG"
  },
  {
    "name": "Immunocore Holdings plc",
    "symbol": "IMCR"
  },
  {
    "name": "iShares Morningstar Mid-Cap Value ETF",
    "symbol": "IMCV"
  },
  {
    "name": "Insight Molecular Diagnostics Inc.",
    "symbol": "IMDX"
  },
  {
    "name": "Invesco Managed Futures Strategy ETF",
    "symbol": "IMF"
  },
  {
    "name": "Invesco International Developed Dynamic Multifctror ETF",
    "symbol": "IMFL"
  },
  {
    "name": "CIMG Inc",
    "symbol": "IMG"
  },
  {
    "name": "Ingles Markets",
    "symbol": "IMKTA"
  },
  {
    "name": "Immutep Limited",
    "symbol": "IMMP"
  },
  {
    "name": "Immersion",
    "symbol": "IMMR"
  },
  {
    "name": "Immix Biopharma, Inc.",
    "symbol": "IMMX"
  },
  {
    "name": "Immunome Inc.",
    "symbol": "IMNM"
  },
  {
    "name": "Imunon, Inc.",
    "symbol": "IMNN"
  },
  {
    "name": "Imperial",
    "symbol": "IMO"
  },
  {
    "name": "Alpha Architect International Quantitative Momentum ETF",
    "symbol": "IMOM"
  },
  {
    "name": "ChipMOS TECHNOLOGIES",
    "symbol": "IMOS"
  },
  {
    "name": "Imperial Petroleum Inc",
    "symbol": "IMPP"
  },
  {
    "name": "Imperial Petroleum Inc",
    "symbol": "IMPPP"
  },
  {
    "name": "Bitwise MARA Option Income Strategy ETF",
    "symbol": "IMRA"
  },
  {
    "name": "Immuron Ltd",
    "symbol": "IMRN"
  },
  {
    "name": "Immuneering Corp",
    "symbol": "IMRX"
  },
  {
    "name": "Bitwise MSTR Option Income Strategy ETF",
    "symbol": "IMST"
  },
  {
    "name": "iShares Core 5-10 Year USD Bond ETF",
    "symbol": "IMTB"
  },
  {
    "name": "Integrated Media Technology Limited",
    "symbol": "IMTE"
  },
  {
    "name": "iShares MSCI Intl Momentum Factor ETF",
    "symbol": "IMTM"
  },
  {
    "name": "Immatics N.V.",
    "symbol": "IMTX"
  },
  {
    "name": "Immatics N V C/Wts 01/07/2025 (To Pur Com)",
    "symbol": "IMTXW"
  },
  {
    "name": "Immunic, Inc.",
    "symbol": "IMUX"
  },
  {
    "name": "Immunovant, Inc.",
    "symbol": "IMVT"
  },
  {
    "name": "International Money Express Inc",
    "symbol": "IMXI"
  },
  {
    "name": "IN8bio, Inc.",
    "symbol": "INAB"
  },
  {
    "name": "Indigo Acquisition Corp.",
    "symbol": "INACU"
  },
  {
    "name": "INSIGHT ACQUISITION CORP UNIT 1 CL A & 1/2 WT EXP (26/08/2026)",
    "symbol": "INAQU"
  },
  {
    "name": "First Internet",
    "symbol": "INBK"
  },
  {
    "name": "First Internet Bancorp - 6.0% Fixed-to-Floating Rate Subordinate",
    "symbol": "INBKZ"
  },
  {
    "name": "INTELLIGENT BIO SOLUTIONS INC",
    "symbol": "INBS"
  },
  {
    "name": "Inhibrx Biosciences",
    "symbol": "INBX"
  },
  {
    "name": "Inhibrx Inc",
    "symbol": "INBXV"
  },
  {
    "name": "Franklin Income Equity Focus ETF",
    "symbol": "INCE"
  },
  {
    "name": "Franklin Income Focus ETF",
    "symbol": "INCM"
  },
  {
    "name": "Columbia India Consumer ETF",
    "symbol": "INCO"
  },
  {
    "name": "Intercure Ltd",
    "symbol": "INCR"
  },
  {
    "name": "Incyte",
    "symbol": "INCY"
  },
  {
    "name": "iShares MSCI India ETF",
    "symbol": "INDA"
  },
  {
    "name": "Independent Bank",
    "symbol": "INDB"
  },
  {
    "name": "Matthews India Active ETF",
    "symbol": "INDE"
  },
  {
    "name": "Range India Financials ETF",
    "symbol": "INDF"
  },
  {
    "name": "WisdomTree India Hedged Equity Fund",
    "symbol": "INDH"
  },
  {
    "name": "Indie Semiconductor Inc.",
    "symbol": "INDI"
  },
  {
    "name": "Direxion Daily MSCI India Bull 2x Shares",
    "symbol": "INDL"
  },
  {
    "name": "Indonesia Energy Corp Ltd.",
    "symbol": "INDO"
  },
  {
    "name": "Indaptus Therapeutics, Inc.",
    "symbol": "INDP"
  },
  {
    "name": "PACER INDUSTRIAL REAL ESTATE ETF",
    "symbol": "INDS"
  },
  {
    "name": "INDIVIOR PLC",
    "symbol": "INDV"
  },
  {
    "name": "iShares India 50 ETF",
    "symbol": "INDY"
  },
  {
    "name": "INNEOVA Holdings Limited",
    "symbol": "INEO"
  },
  {
    "name": "COLUMBIA INTERNATIONAL EQUITY INCOME ETF",
    "symbol": "INEQ"
  },
  {
    "name": "Brookfield Global Listed Infrastructure Income Fund",
    "symbol": "INF"
  },
  {
    "name": "Informatica",
    "symbol": "INFA"
  },
  {
    "name": "Horizon Kinetics Inflation Beneficiaries ETF",
    "symbol": "INFL"
  },
  {
    "name": "Harbor PanAgora Dynamic Large Cap Core ETF",
    "symbol": "INFO"
  },
  {
    "name": "ClearBridge Sustainable Infrastructure ETF",
    "symbol": "INFR"
  },
  {
    "name": "InfuSystems",
    "symbol": "INFU"
  },
  {
    "name": "Infosys",
    "symbol": "INFY"
  },
  {
    "name": "ING Groep NV",
    "symbol": "ING"
  },
  {
    "name": "Ingram Micro Holding Corp.",
    "symbol": "INGM"
  },
  {
    "name": "Inogen",
    "symbol": "INGN"
  },
  {
    "name": "Ingredion",
    "symbol": "INGR"
  },
  {
    "name": "INNO Holdings Inc.",
    "symbol": "INHD"
  },
  {
    "name": "Unitren Entertainment Group Limited",
    "symbol": "INHI"
  },
  {
    "name": "SPDR SSgA Income Allocation ETF",
    "symbol": "INKM"
  },
  {
    "name": "MiNK Therapeutics, Inc.",
    "symbol": "INKT"
  },
  {
    "name": "INLIF LIMITED",
    "symbol": "INLF"
  },
  {
    "name": "Intellinetics, Inc.",
    "symbol": "INLX"
  },
  {
    "name": "InMed Pharmaceuticals Inc",
    "symbol": "INM"
  },
  {
    "name": "INmune Bio Inc",
    "symbol": "INMB"
  },
  {
    "name": "InMode Ltd.",
    "symbol": "INMD"
  },
  {
    "name": "iShares Intermediate Muni Income Active ETF",
    "symbol": "INMU"
  },
  {
    "name": "Summit Hotel Properties",
    "symbol": "INN"
  },
  {
    "name": "InnovAge Holding Corp.",
    "symbol": "INNV"
  },
  {
    "name": "Inovio Pharmaceuticals",
    "symbol": "INO"
  },
  {
    "name": "Innodata",
    "symbol": "INOD"
  },
  {
    "name": "INNOVATOR INTERNATIONAL DEVELOPED POWER BUFFER ETF - NOVEMBER",
    "symbol": "INOV"
  },
  {
    "name": "India Internet ETF",
    "symbol": "INQQ"
  },
  {
    "name": "Infinity Natural Resources",
    "symbol": "INR"
  },
  {
    "name": "iShares U.S. Industry Rotation Active ETF",
    "symbol": "INRO"
  },
  {
    "name": "Inspired Entertainment Inc",
    "symbol": "INSE"
  },
  {
    "name": "Inseego",
    "symbol": "INSG"
  },
  {
    "name": "Insmed",
    "symbol": "INSM"
  },
  {
    "name": "Inspire Medical Systems",
    "symbol": "INSP"
  },
  {
    "name": "Instructure Holdings, Inc.",
    "symbol": "INST"
  },
  {
    "name": "International Seaways Inc",
    "symbol": "INSW"
  },
  {
    "name": "Intapp, Inc.",
    "symbol": "INTA"
  },
  {
    "name": "Intel",
    "symbol": "INTC"
  },
  {
    "name": "iShares International Equity Factor ETF",
    "symbol": "INTF"
  },
  {
    "name": "Intergroup",
    "symbol": "INTG"
  },
  {
    "name": "Intelligent Group Limited",
    "symbol": "INTJ"
  },
  {
    "name": "MAIN INTERNATIONAL ETF",
    "symbol": "INTL"
  },
  {
    "name": "Invesco Intermediate Municipal ETF",
    "symbol": "INTM"
  },
  {
    "name": "Inter & Co Inc",
    "symbol": "INTR"
  },
  {
    "name": "Intensity Therapeutics, Inc.",
    "symbol": "INTS"
  },
  {
    "name": "inTest",
    "symbol": "INTT"
  },
  {
    "name": "Intuit",
    "symbol": "INTU"
  },
  {
    "name": "GraniteShares 2x Long INTC Daily ETF",
    "symbol": "INTW"
  },
  {
    "name": "Intrusion, Inc.",
    "symbol": "INTZ"
  },
  {
    "name": "Inuvo",
    "symbol": "INUV"
  },
  {
    "name": "INNVENTURE INC",
    "symbol": "INV"
  },
  {
    "name": "Innoviva",
    "symbol": "INVA"
  },
  {
    "name": "Identiv",
    "symbol": "INVE"
  },
  {
    "name": "GMO Systematic Investment Grade Credit ETF",
    "symbol": "INVG"
  },
  {
    "name": "Invitation Homes Inc.",
    "symbol": "INVH"
  },
  {
    "name": "Alger Russell Innovation ETF",
    "symbol": "INVN"
  },
  {
    "name": "Innovex International, Inc.",
    "symbol": "INVX"
  },
  {
    "name": "Innoviz Technologies Ltd.",
    "symbol": "INVZ"
  },
  {
    "name": "Innoviz Technologies Ltd. Warrant 2026/04/05 11.5C",
    "symbol": "INVZW"
  },
  {
    "name": "Inhibrx Biosciences, Inc.",
    "symbol": "INXB"
  },
  {
    "name": "IO Biotech, Inc.",
    "symbol": "IOBT"
  },
  {
    "name": "Innovator International Developed Power Buffer ETF – October",
    "symbol": "IOCT"
  },
  {
    "name": "PROSHARES S&P GLOBAL CORE BATTERY METALS ETF",
    "symbol": "ION"
  },
  {
    "name": "GraniteShares 2x Long IONQ Daily ETF",
    "symbol": "IONL"
  },
  {
    "name": "IONQ Inc.",
    "symbol": "IONQ"
  },
  {
    "name": "IONQ Inc. WTS 2026/01/31 11.5C",
    "symbol": "IONQ.WS"
  },
  {
    "name": "IONEER LTD SPON ADS EACH REP 40 ORD SHS",
    "symbol": "IONR"
  },
  {
    "name": "Ionis Pharmaceuticals",
    "symbol": "IONS"
  },
  {
    "name": "DEFIANCE DAILY TARGET 2X LONG IONQ ETF",
    "symbol": "IONX"
  },
  {
    "name": "Defiance Daily Target 2X Short IONQ ETF",
    "symbol": "IONZ"
  },
  {
    "name": "iShares Global 100 ETF",
    "symbol": "IOO"
  },
  {
    "name": "SIMPLIFY TARA INDIA OPPORTUNITIES ETF",
    "symbol": "IOPP"
  },
  {
    "name": "Income Opportunity Realty Investors",
    "symbol": "IOR"
  },
  {
    "name": "Innospec",
    "symbol": "IOSP"
  },
  {
    "name": "Samsara, Inc.",
    "symbol": "IOT"
  },
  {
    "name": "iOThree Limited",
    "symbol": "IOTR"
  },
  {
    "name": "Iovance Biotherapeutics, Inc.",
    "symbol": "IOVA"
  },
  {
    "name": "International Paper",
    "symbol": "IP"
  },
  {
    "name": "Immunoprecise Antibodies Ltd",
    "symbol": "IPA"
  },
  {
    "name": "iShares Core MSCI Pacific ETF",
    "symbol": "IPAC"
  },
  {
    "name": "Inter Parfums",
    "symbol": "IPAR"
  },
  {
    "name": "Global X Infrastructure Development ex-U.S. ETF",
    "symbol": "IPAV"
  },
  {
    "name": "Amplify Digital Payments ETF",
    "symbol": "IPAY"
  },
  {
    "name": "Indexplus Trust 6.0518% Prf 15/5/33 Usd25",
    "symbol": "IPB"
  },
  {
    "name": "Inflection Point Acquisition Corp III",
    "symbol": "IPCX"
  },
  {
    "name": "Inflection Point Acquisition Corp III",
    "symbol": "IPCXR"
  },
  {
    "name": "Inflection Point Acquisition Corp. III",
    "symbol": "IPCXU"
  },
  {
    "name": "Professional Diversity Network",
    "symbol": "IPDN"
  },
  {
    "name": "Dividend Performers ETF",
    "symbol": "IPDP"
  },
  {
    "name": "Interpublic",
    "symbol": "IPG"
  },
  {
    "name": "IPG Photonics",
    "symbol": "IPGP"
  },
  {
    "name": "Innate Pharma SA",
    "symbol": "IPHA"
  },
  {
    "name": "Intrepid Potash",
    "symbol": "IPI"
  },
  {
    "name": "Invesco International BuyBack Achievers ETF",
    "symbol": "IPKW"
  },
  {
    "name": "INTELLIGENT PROTECTION MANAGEMENT CORP",
    "symbol": "IPM"
  },
  {
    "name": "SPDR S&P International Industrial Sector ETF",
    "symbol": "IPN"
  },
  {
    "name": "Renaissance IPO ETF",
    "symbol": "IPO"
  },
  {
    "name": "Dune Acquisition Corp II",
    "symbol": "IPOD"
  },
  {
    "name": "Dune Acquisition Corp II",
    "symbol": "IPODU"
  },
  {
    "name": "DUNE ACQUISITION CORP II C/WTS 04/0 C/WTS 04/04/2030(TO PUR COM)",
    "symbol": "IPODW"
  },
  {
    "name": "Renaissance International IPO ETF",
    "symbol": "IPOS"
  },
  {
    "name": "Preferred-Plus ETF",
    "symbol": "IPPP"
  },
  {
    "name": "Century Therapeutics, Inc.",
    "symbol": "IPSC"
  },
  {
    "name": "iPower Inc.",
    "symbol": "IPW"
  },
  {
    "name": "Ideal Power",
    "symbol": "IPWR"
  },
  {
    "name": "IPERIONX LTD SPON ADS EACH REP 10 ORD SHS",
    "symbol": "IPX"
  },
  {
    "name": "iQiyi Inc.",
    "symbol": "IQ"
  },
  {
    "name": "FlexShares International Quality Dividend Index Fund",
    "symbol": "IQDF"
  },
  {
    "name": "WisdomTree International Quality Dividend Growth Fund",
    "symbol": "IQDG"
  },
  {
    "name": "FlexShares International Quality Dividend Dynamic Index Fund",
    "symbol": "IQDY"
  },
  {
    "name": "NYLI MacKay High Income ETF",
    "symbol": "IQHI"
  },
  {
    "name": "Invesco Quality Municipal Income Trust",
    "symbol": "IQI"
  },
  {
    "name": "iShares MSCI Intl Quality Factor ETF",
    "symbol": "IQLT"
  },
  {
    "name": "Franklin Intelligent Machines ETF",
    "symbol": "IQM"
  },
  {
    "name": "Inteliquent",
    "symbol": "IQNT"
  },
  {
    "name": "ProShares Nasdaq-100 High Income ETF",
    "symbol": "IQQQ"
  },
  {
    "name": "NYLI CBRE Real Assets ETF",
    "symbol": "IQRA"
  },
  {
    "name": "NYLI Candriam International Equity ETF",
    "symbol": "IQSI"
  },
  {
    "name": "NYLI Candriam U.S. Mid Cap Equity ETF",
    "symbol": "IQSM"
  },
  {
    "name": "iQSTEL Inc.",
    "symbol": "IQST"
  },
  {
    "name": "NYLI Candriam U.S. Large Cap Equity ETF",
    "symbol": "IQSU"
  },
  {
    "name": "Invesco Global Equity Net Zero ETF",
    "symbol": "IQSZ"
  },
  {
    "name": "IQVIA",
    "symbol": "IQV"
  },
  {
    "name": "Ingersoll Rand Inc.",
    "symbol": "IR"
  },
  {
    "name": "iRobot",
    "symbol": "IRBT"
  },
  {
    "name": "OPUS GENETICS INC",
    "symbol": "IRD"
  },
  {
    "name": "Iridium",
    "symbol": "IRDM"
  },
  {
    "name": "IREN Ltd",
    "symbol": "IREN"
  },
  {
    "name": "iREIT MarketVector Quality REIT Index ETF",
    "symbol": "IRET"
  },
  {
    "name": "IRON HORSE ACQUISITIONS",
    "symbol": "IRHOU"
  },
  {
    "name": "IRIDEX Corp",
    "symbol": "IRIX"
  },
  {
    "name": "Iron Mountain",
    "symbol": "IRM"
  },
  {
    "name": "iRadimed",
    "symbol": "IRMD"
  },
  {
    "name": "Invesco Rochester High Yield Municipal ETF",
    "symbol": "IROC"
  },
  {
    "name": "Iron Horse Acquisition Corp",
    "symbol": "IROH"
  },
  {
    "name": "IRON HORSE ACQUISITIONS CORP COM USD0.0001 (S/R)",
    "symbol": "IROHR"
  },
  {
    "name": "IRON HORSE ACQUISITIONS CORP.",
    "symbol": "IROHU"
  },
  {
    "name": "IRON HORSE ACQUISITIONS CORP C/WTS (TO PUR COM)",
    "symbol": "IROHW"
  },
  {
    "name": "Disc Medicine",
    "symbol": "IRON"
  },
  {
    "name": "IF Bancorp Inc",
    "symbol": "IROQ"
  },
  {
    "name": "Integrated Rail and Resources Acquisition Corp. C/WTS (TO PUR COM)",
    "symbol": "IRRX.WS"
  },
  {
    "name": "IRSA Inversiones y Representaciones SA",
    "symbol": "IRS"
  },
  {
    "name": "IRSA Inversiones y Representaciones SA Warrant",
    "symbol": "IRS.WS"
  },
  {
    "name": "Independence",
    "symbol": "IRT"
  },
  {
    "name": "Irhythm Technologies Inc.",
    "symbol": "IRTC"
  },
  {
    "name": "ISHARES LIFEPATH RETIREMENT ETF",
    "symbol": "IRTR"
  },
  {
    "name": "Global X Interest Rate Volatility & Inflation Hedge ETF",
    "symbol": "IRVH"
  },
  {
    "name": "Ironwood Pharmaceuticals",
    "symbol": "IRWD"
  },
  {
    "name": "IronSource Ltd",
    "symbol": "IS"
  },
  {
    "name": "Isabella Bank Corp.",
    "symbol": "ISBA"
  },
  {
    "name": "iShares Morningstar Small-Cap ETF",
    "symbol": "ISCB"
  },
  {
    "name": "iShares International Small Cap Equity Factor ETF",
    "symbol": "ISCF"
  },
  {
    "name": "iShares Morningstar Small-Cap Growth ETF",
    "symbol": "ISCG"
  },
  {
    "name": "iShares Morningstar Small-Cap Value ETF",
    "symbol": "ISCV"
  },
  {
    "name": "Prudential Short Duration High Yield Fund",
    "symbol": "ISD"
  },
  {
    "name": "INNOVATOR INTERNATIONAL DEVELOPED POWER BUFFER ETF - SEPTEMBER",
    "symbol": "ISEP"
  },
  {
    "name": "iShares 1-3 Year International Treasury Bond ETF",
    "symbol": "ISHG"
  },
  {
    "name": "First Trust S-Network E-Commerce ETF",
    "symbol": "ISHP"
  },
  {
    "name": "Isleworth Healthcare Acquisition Corp.",
    "symbol": "ISLEU"
  },
  {
    "name": "Isleworth Healthcare Acquisition Corp. Warrant 2027/08/02 11.5C",
    "symbol": "ISLEW"
  },
  {
    "name": "Inspire Small/Mid Cap ETF",
    "symbol": "ISMD"
  },
  {
    "name": "iShares Managed Futures Active ETF",
    "symbol": "ISMF"
  },
  {
    "name": "IsoEnergy Ltd.",
    "symbol": "ISOU"
  },
  {
    "name": "iSpecimen Inc.",
    "symbol": "ISPC"
  },
  {
    "name": "Inspirato Incorporated",
    "symbol": "ISPO"
  },
  {
    "name": "Inspirato Incorporated Warrant",
    "symbol": "ISPOW"
  },
  {
    "name": "Ispire Technology Inc.",
    "symbol": "ISPR"
  },
  {
    "name": "PROSHARES S&P 500 HIGH INCOME ETF",
    "symbol": "ISPY"
  },
  {
    "name": "VanEck Israel ETF",
    "symbol": "ISRA"
  },
  {
    "name": "Intuitive Surgical",
    "symbol": "ISRG"
  },
  {
    "name": "ISRAEL ACQUISITIONS CORP UNIT 1 CL A SHS & 1 WT EXP",
    "symbol": "ISRL"
  },
  {
    "name": "ISRAEL ACQUISITIONS CORP UNIT 1 CL A SHS & 1 WT EXP",
    "symbol": "ISRLU"
  },
  {
    "name": "Israel Acquisitions Equties Warrants Exp 12 Dec 2027",
    "symbol": "ISRLW"
  },
  {
    "name": "Innovative Solutions and Support",
    "symbol": "ISSC"
  },
  {
    "name": "iShares Core 1-5 Year USD Bond ETF",
    "symbol": "ISTB"
  },
  {
    "name": "Investar",
    "symbol": "ISTR"
  },
  {
    "name": "iShares International Developed Small Cap Value Factor ETF",
    "symbol": "ISVL"
  },
  {
    "name": "Amplify BlackSwan ISWN ETF",
    "symbol": "ISWN"
  },
  {
    "name": "Gartner",
    "symbol": "IT"
  },
  {
    "name": "iShares U.S. Aerospace & Defense ETF",
    "symbol": "ITA"
  },
  {
    "name": "Sparkline Intangible Value ETF",
    "symbol": "ITAN"
  },
  {
    "name": "iShares U.S. Home Construction ETF",
    "symbol": "ITB"
  },
  {
    "name": "ISHARES LIFEPATH TARGET DATE 2030 ETF",
    "symbol": "ITDB"
  },
  {
    "name": "ISHARES LIFEPATH TARGET DATE 2035 ETF",
    "symbol": "ITDC"
  },
  {
    "name": "ISHARES LIFEPATH TARGET DATE 2040 ETF",
    "symbol": "ITDD"
  },
  {
    "name": "ISHARES LIFEPATH TARGET DATE 2045 ETF",
    "symbol": "ITDE"
  },
  {
    "name": "ISHARES LIFEPATH TARGET DATE 2050 ETF",
    "symbol": "ITDF"
  },
  {
    "name": "ISHARES LIFEPATH TARGET DATE 2055 ETF",
    "symbol": "ITDG"
  },
  {
    "name": "ISHARES LIFEPATH TARGET DATE 2060 ETF",
    "symbol": "ITDH"
  },
  {
    "name": "ISHARES LIFEPATH TARGET DATE 2065 ETF",
    "symbol": "ITDI"
  },
  {
    "name": "Ishares Lifepath Target Date 2070 Etf",
    "symbol": "ITDJ"
  },
  {
    "name": "Amplify BlueStar Israel Technology ETF",
    "symbol": "ITEQ"
  },
  {
    "name": "Integer",
    "symbol": "ITGR"
  },
  {
    "name": "Investors Title",
    "symbol": "ITIC"
  },
  {
    "name": "VanEck Intermediate Muni ETF",
    "symbol": "ITM"
  },
  {
    "name": "iTeos Therapeutics",
    "symbol": "ITOS"
  },
  {
    "name": "iShares Core S&P Total U.S. Stock Market ETF",
    "symbol": "ITOT"
  },
  {
    "name": "IT Tech Packaging Inc",
    "symbol": "ITP"
  },
  {
    "name": "Integra Resources Corp",
    "symbol": "ITRG"
  },
  {
    "name": "Itron",
    "symbol": "ITRI"
  },
  {
    "name": "Iterum Therapeutics Plc",
    "symbol": "ITRM"
  },
  {
    "name": "Ituran Location and Control",
    "symbol": "ITRN"
  },
  {
    "name": "ITT Inc.",
    "symbol": "ITT"
  },
  {
    "name": "Itau Unibanco Holding SA",
    "symbol": "ITUB"
  },
  {
    "name": "Illinois Tool",
    "symbol": "ITW"
  },
  {
    "name": "ProShares Russell 2000 High Income ETF",
    "symbol": "ITWO"
  },
  {
    "name": "Invesco RAFI Strategic US ETF",
    "symbol": "IUS"
  },
  {
    "name": "iShares Core Total USD Bond Market ETF",
    "symbol": "IUSB"
  },
  {
    "name": "iShares Core S&P U.S. Growth ETF",
    "symbol": "IUSG"
  },
  {
    "name": "iShares Core S&P U.S. Value ETF",
    "symbol": "IUSV"
  },
  {
    "name": "Inventiva S.A.",
    "symbol": "IVA"
  },
  {
    "name": "Alpha Architect International Quantitative Value ETF",
    "symbol": "IVAL"
  },
  {
    "name": "Investcorp India Acquisition Equity Warrant Exp 01 June 2028",
    "symbol": "IVCAW"
  },
  {
    "name": "Iveda Solutions, Inc.",
    "symbol": "IVDA"
  },
  {
    "name": "Iveda Solutions Equity Warrant Exp 1st Apr 2027 Warrant",
    "symbol": "IVDAW"
  },
  {
    "name": "iShares S&P 500 Value ETF",
    "symbol": "IVE"
  },
  {
    "name": "iShares Emergent Food and AgTech Multisector ETF",
    "symbol": "IVEG"
  },
  {
    "name": "DAN IVES WEDBUSH AI REVOLUTION ETF",
    "symbol": "IVES"
  },
  {
    "name": "INVO Fertility, Inc",
    "symbol": "IVF"
  },
  {
    "name": "iShares MSCI Intl Value Factor ETF",
    "symbol": "IVLU"
  },
  {
    "name": "Vanguard S&P Mid-Cap 400 Growth ETF",
    "symbol": "IVOG"
  },
  {
    "name": "Quadratic Interest Rate Volatility and Inflation Hedge ETF",
    "symbol": "IVOL"
  },
  {
    "name": "Vanguard S&P Mid-Cap 400 ETF",
    "symbol": "IVOO"
  },
  {
    "name": "Vanguard S&P Mid-Cap 400 Value ETF",
    "symbol": "IVOV"
  },
  {
    "name": "Inspire Veterinary Partners, Inc.",
    "symbol": "IVP"
  },
  {
    "name": "Invesco Mortgage Capital",
    "symbol": "IVR"
  },
  {
    "name": "Invesco Real Assets ESG ETF",
    "symbol": "IVRA"
  },
  {
    "name": "ISHARES FUTURE METAVERSE TECH AND COMMUNICATIONS ETF",
    "symbol": "IVRS"
  },
  {
    "name": "Inventrust Properties Corp.",
    "symbol": "IVT"
  },
  {
    "name": "iShares Core S&P 500 ETF",
    "symbol": "IVV"
  },
  {
    "name": "ISHARES LARGE CAP DEEP BUFFER ETF",
    "symbol": "IVVB"
  },
  {
    "name": "Invivyd, Inc.",
    "symbol": "IVVD"
  },
  {
    "name": "iShares Large Cap Moderate Buffer ETF",
    "symbol": "IVVM"
  },
  {
    "name": "iShares S&P 500 BuyWrite ETF",
    "symbol": "IVVW"
  },
  {
    "name": "iShares S&P 500 Growth ETF",
    "symbol": "IVW"
  },
  {
    "name": "Invesco",
    "symbol": "IVZ"
  },
  {
    "name": "iShares Russell 1000 ETF",
    "symbol": "IWB"
  },
  {
    "name": "iShares Micro-Cap ETF",
    "symbol": "IWC"
  },
  {
    "name": "iShares Russell 1000 Value ETF",
    "symbol": "IWD"
  },
  {
    "name": "ETRACS 2x Leveraged US Value Factor TR ETN",
    "symbol": "IWDL"
  },
  {
    "name": "iShares Russell 1000 Growth ETF",
    "symbol": "IWF"
  },
  {
    "name": "NYLI Winslow Focused Large Cap Growth ETF",
    "symbol": "IWFG"
  },
  {
    "name": "ETRACS 2x Leveraged US Growth Factor TR ETN",
    "symbol": "IWFL"
  },
  {
    "name": "iShares Russell Top 200 ETF",
    "symbol": "IWL"
  },
  {
    "name": "NYLI Winslow Large Cap Growth ETF",
    "symbol": "IWLG"
  },
  {
    "name": "iShares Russell 2000 ETF",
    "symbol": "IWM"
  },
  {
    "name": "NEOS Russell 2000 High Income ETF",
    "symbol": "IWMI"
  },
  {
    "name": "ETRACS 2x Leveraged US Size Factor TR ETN",
    "symbol": "IWML"
  },
  {
    "name": "iShares Russell 2000 BuyWrite ETF",
    "symbol": "IWMW"
  },
  {
    "name": "Defiance R2000 Enhanced Options & 0DTE Income ETF",
    "symbol": "IWMY"
  },
  {
    "name": "iShares Russell 2000 Value ETF",
    "symbol": "IWN"
  },
  {
    "name": "iShares Russell 2000 Growth ETF",
    "symbol": "IWO"
  },
  {
    "name": "iShares Russell Mid-Cap Growth ETF",
    "symbol": "IWP"
  },
  {
    "name": "iShares Russell Mid-Cap ETF",
    "symbol": "IWR"
  },
  {
    "name": "iShares Russell Mid-Cap Value ETF",
    "symbol": "IWS"
  },
  {
    "name": "iShares MSCI Water Management Multisector ETF",
    "symbol": "IWTR"
  },
  {
    "name": "iShares Russell 3000 ETF",
    "symbol": "IWV"
  },
  {
    "name": "iShares Russell Top 200 Value ETF",
    "symbol": "IWX"
  },
  {
    "name": "iShares Russell Top 200 Growth ETF",
    "symbol": "IWY"
  },
  {
    "name": "Orix Corp",
    "symbol": "IX"
  },
  {
    "name": "IX Acquisition Equity Warrant Exp 31st July 2028 Warrant",
    "symbol": "IXAQW"
  },
  {
    "name": "iShares Global Energy ETF",
    "symbol": "IXC"
  },
  {
    "name": "iShares Global Financials ETF",
    "symbol": "IXG"
  },
  {
    "name": "INCANNEX HEALTHCARE LTD",
    "symbol": "IXHL"
  },
  {
    "name": "iShares Global Healthcare ETF",
    "symbol": "IXJ"
  },
  {
    "name": "iShares Global Tech ETF",
    "symbol": "IXN"
  },
  {
    "name": "iShares Global Comm Services ETF",
    "symbol": "IXP"
  },
  {
    "name": "iShares Core MSCI Total International Stock ETF",
    "symbol": "IXUS"
  },
  {
    "name": "iShares U.S. Consumer Discretionary ETF",
    "symbol": "IYC"
  },
  {
    "name": "iShares U.S. Energy ETF",
    "symbol": "IYE"
  },
  {
    "name": "iShares U.S. Financials ETF",
    "symbol": "IYF"
  },
  {
    "name": "iShares U.S. Financial Services ETF",
    "symbol": "IYG"
  },
  {
    "name": "iShares U.S. Healthcare ETF",
    "symbol": "IYH"
  },
  {
    "name": "iShares U.S. Industrials ETF",
    "symbol": "IYJ"
  },
  {
    "name": "iShares U.S. Consumer Staples ETF",
    "symbol": "IYK"
  },
  {
    "name": "iShares Morningstar Multi-Asset Income ETF",
    "symbol": "IYLD"
  },
  {
    "name": "iShares U.S. Basic Materials ETF",
    "symbol": "IYM"
  },
  {
    "name": "iShares U.S. Real Estate ETF",
    "symbol": "IYR"
  },
  {
    "name": "Neos Etf Trust-Neos Real Estate High Income Etf",
    "symbol": "IYRI"
  },
  {
    "name": "iShares U.S. Transportation ETF",
    "symbol": "IYT"
  },
  {
    "name": "iShares U.S. Technology ETF",
    "symbol": "IYW"
  },
  {
    "name": "iShares Dow Jones U.S. ETF",
    "symbol": "IYY"
  },
  {
    "name": "iShares U.S. Telecommunications ETF",
    "symbol": "IYZ"
  },
  {
    "name": "IZEA Inc",
    "symbol": "IZEA"
  },
  {
    "name": "ICZOOM Group Inc.",
    "symbol": "IZM"
  },
  {
    "name": "ARK Israel Innovative Technology ETF",
    "symbol": "IZRL"
  },
  {
    "name": "Jacobs Engineering",
    "symbol": "J"
  },
  {
    "name": "Janus Henderson AAA CLO ETF",
    "symbol": "JAAA"
  },
  {
    "name": "JHI ABS ETF JABS",
    "symbol": "JABS"
  },
  {
    "name": "Jack In The Box",
    "symbol": "JACK"
  },
  {
    "name": "Jackson Acquisition Co II",
    "symbol": "JACS"
  },
  {
    "name": "JACKSON ACQUISITION COMPANY II ORD USD0.0001 (S/R)",
    "symbol": "JACS.RT"
  },
  {
    "name": "Jackson Acquisition II",
    "symbol": "JACS.U"
  },
  {
    "name": "JPMorgan Active Developing Markets Equity ETF",
    "symbol": "JADE"
  },
  {
    "name": "Jaguar Animal Health",
    "symbol": "JAGX"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 6 Mo Jan/Jul",
    "symbol": "JAJL"
  },
  {
    "name": "Jakks Pacific",
    "symbol": "JAKK"
  },
  {
    "name": "Jamf Holding Corp.",
    "symbol": "JAMF"
  },
  {
    "name": "Innovator Premium Income 20 Barrier ETF - January",
    "symbol": "JANH"
  },
  {
    "name": "Innovator Premium Income 30 Barrier ETF - January",
    "symbol": "JANJ"
  },
  {
    "name": "FT Vest US Equity Max Buffer ETF - January",
    "symbol": "JANM"
  },
  {
    "name": "PGIM S&P 500 Buffer 12 ETF - January",
    "symbol": "JANP"
  },
  {
    "name": "AllianzIM U.S. Large Cap Buffer10 Jan ETF",
    "symbol": "JANT"
  },
  {
    "name": "AllianzIM U.S. Equity Buffer15 Uncapped Jan ETF",
    "symbol": "JANU"
  },
  {
    "name": "AllianzIM U.S. Large Cap Buffer20 Jan ETF",
    "symbol": "JANW"
  },
  {
    "name": "Janux Therapeutics, Inc.",
    "symbol": "JANX"
  },
  {
    "name": "TrueShares Structured Outcome (January) ETF",
    "symbol": "JANZ"
  },
  {
    "name": "Horizon Kinetics Japan Owner Operator Etf",
    "symbol": "JAPN"
  },
  {
    "name": "JPMORGAN ACTIVE VALUE ETF",
    "symbol": "JAVA"
  },
  {
    "name": "Jazz Pharmaceuticals PLC",
    "symbol": "JAZZ"
  },
  {
    "name": "Janus Henderson B-BBB CLO ETF",
    "symbol": "JBBB"
  },
  {
    "name": "JBDI Holdings Limited",
    "symbol": "JBDI"
  },
  {
    "name": "JBG SMITH Properties",
    "symbol": "JBGS"
  },
  {
    "name": "JB Hunt Transport",
    "symbol": "JBHT"
  },
  {
    "name": "Janus International Group",
    "symbol": "JBI"
  },
  {
    "name": "Jade Biosciences",
    "symbol": "JBIO"
  },
  {
    "name": "Corporate Backed Trust Certificates",
    "symbol": "JBK"
  },
  {
    "name": "Jabil Circuit",
    "symbol": "JBL"
  },
  {
    "name": "JetBlue Airways",
    "symbol": "JBLU"
  },
  {
    "name": "JPMorgan Active Bond ETF",
    "symbol": "JBND"
  },
  {
    "name": "JBS NV",
    "symbol": "JBS"
  },
  {
    "name": "John B Sanfilippo & Son",
    "symbol": "JBSS"
  },
  {
    "name": "JBT Marel Corporation",
    "symbol": "JBTM"
  },
  {
    "name": "Jefferson Capital",
    "symbol": "JCAP"
  },
  {
    "name": "Nuveen Core Equity Alpha Fund",
    "symbol": "JCE"
  },
  {
    "name": "JPMORGAN ACTIVE CHINA ETF",
    "symbol": "JCHI"
  },
  {
    "name": "Johnson Controls",
    "symbol": "JCI"
  },
  {
    "name": "JPMorgan Core Plus Bond ETF",
    "symbol": "JCPB"
  },
  {
    "name": "JPMorgan Inflation Managed Bond ETF",
    "symbol": "JCPI"
  },
  {
    "name": "JE Cleantech Holdings Limited",
    "symbol": "JCSE"
  },
  {
    "name": "Jewett-Cameron Trading Company Ltd.",
    "symbol": "JCTC"
  },
  {
    "name": "JPMorgan Carbon Transition U.S. Equity ETF",
    "symbol": "JCTR"
  },
  {
    "name": "JD.com",
    "symbol": "JD"
  },
  {
    "name": "JPMorgan Dividend Leaders ETF",
    "symbol": "JDIV"
  },
  {
    "name": "JPMORGAN HEALTHCARE LEADERS ETF",
    "symbol": "JDOC"
  },
  {
    "name": "Direxion Daily Junior Gold Miners Index Bear 2X Shares",
    "symbol": "JDST"
  },
  {
    "name": "JOHN HANCOCK DISCIPLINED VALUE INTERNATIONAL SELECT ETF",
    "symbol": "JDVI"
  },
  {
    "name": "Jiade Limited",
    "symbol": "JDZG"
  },
  {
    "name": "Jefferies Financial Group Inc.",
    "symbol": "JEF"
  },
  {
    "name": "JELD-WEN Holding Inc.",
    "symbol": "JELD"
  },
  {
    "name": "707 Cayman Holding Limited",
    "symbol": "JEM"
  },
  {
    "name": "JPMorgan ActiveBuilders Emerging Markets Equity ETF",
    "symbol": "JEMA"
  },
  {
    "name": "Emerging Markets Debt Hard Currency ETF",
    "symbol": "JEMB"
  },
  {
    "name": "Jena Acquisition Corp II",
    "symbol": "JENA"
  },
  {
    "name": "JENA ACQUISITION CORP II COM USD0.0001 CL A (S/RT) 31/03/2030",
    "symbol": "JENA.RT"
  },
  {
    "name": "Jena Acquisition Corp Ii",
    "symbol": "JENA.U"
  },
  {
    "name": "Jena Acquisition Corp. II",
    "symbol": "JENAU"
  },
  {
    "name": "JPMorgan Equity Premium Income ETF",
    "symbol": "JEPI"
  },
  {
    "name": "JPMorgan Nasdaq Equity Premium Income ETF",
    "symbol": "JEPQ"
  },
  {
    "name": "Aberdeen Japan Equity Fund, Inc.",
    "symbol": "JEQ"
  },
  {
    "name": "MAX Airlines -3X Inverse Leveraged ETN",
    "symbol": "JETD"
  },
  {
    "name": "U.S. Global Jets ETF",
    "symbol": "JETS"
  },
  {
    "name": "MAX Airlines 3X Leveraged ETN",
    "symbol": "JETU"
  },
  {
    "name": "JFB Construction Holdings",
    "symbol": "JFB"
  },
  {
    "name": "Jeffs Brands",
    "symbol": "JFBR"
  },
  {
    "name": "Jeffs Brands Warrant",
    "symbol": "JFBRW"
  },
  {
    "name": "Jiayin Group Inc.",
    "symbol": "JFIN"
  },
  {
    "name": "JPMorgan Flexible Income ETF",
    "symbol": "JFLI"
  },
  {
    "name": "Nuveen Floating Rate Income Fund",
    "symbol": "JFR"
  },
  {
    "name": "9F Inc.",
    "symbol": "JFU"
  },
  {
    "name": "Aurora Mobile Ltd",
    "symbol": "JG"
  },
  {
    "name": "Nuveen Global High Income Fund",
    "symbol": "JGH"
  },
  {
    "name": "JPMorgan Global Select Equity ETF",
    "symbol": "JGLO"
  },
  {
    "name": "Jpmorgan Active Growth ETF",
    "symbol": "JGRO"
  },
  {
    "name": "JENSEN QUALITY GROWTH ETF",
    "symbol": "JGRW"
  },
  {
    "name": "JOHN HANCOCK FUNDAMENTAL ALL CAP CORE ETF",
    "symbol": "JHAC"
  },
  {
    "name": "John Hancock Corporate Bond ETF",
    "symbol": "JHCB"
  },
  {
    "name": "John Hancock Core Plus Bond Etf",
    "symbol": "JHCP"
  },
  {
    "name": "John Hancock Core Bond ETF",
    "symbol": "JHCR"
  },
  {
    "name": "JOHN HANCOCK U.S. HIGH DIVIDEND ETF",
    "symbol": "JHDV"
  },
  {
    "name": "John Hancock Multifactor Emerging Markets ETF",
    "symbol": "JHEM"
  },
  {
    "name": "Janus Henderson Group plc",
    "symbol": "JHG"
  },
  {
    "name": "John Hancock High Yield ETF",
    "symbol": "JHHY"
  },
  {
    "name": "John Hancock Investors Trust",
    "symbol": "JHI"
  },
  {
    "name": "JOHN HANCOCK INTERNATIONAL HIGH DIVIDEND ETF",
    "symbol": "JHID"
  },
  {
    "name": "John Hancock Mortgage-Backed Securities ETF",
    "symbol": "JHMB"
  },
  {
    "name": "John Hancock Multifactor Developed International ETF",
    "symbol": "JHMD"
  },
  {
    "name": "John Hancock Multifactor Large Cap ETF",
    "symbol": "JHML"
  },
  {
    "name": "John Hancock Multifactor Mid Cap ETF",
    "symbol": "JHMM"
  },
  {
    "name": "John Hancock Dynamic Municipal Bond ETF",
    "symbol": "JHMU"
  },
  {
    "name": "John Hancock Preferred Income ETF",
    "symbol": "JHPI"
  },
  {
    "name": "John Hancock Income Securities Trust",
    "symbol": "JHS"
  },
  {
    "name": "John Hancock Multifactor Small Cap ETF",
    "symbol": "JHSC"
  },
  {
    "name": "James Hardie Industries PLC",
    "symbol": "JHX"
  },
  {
    "name": "Daojia Limited",
    "symbol": "JIA"
  },
  {
    "name": "JPMorgan International Growth ETF",
    "symbol": "JIG"
  },
  {
    "name": "Janus Henderson Income ETF",
    "symbol": "JIII"
  },
  {
    "name": "J.Jill Inc.",
    "symbol": "JILL"
  },
  {
    "name": "JPMORGAN INTERNATIONAL RESEARCH ENHANCED EQUITY ETF",
    "symbol": "JIRE"
  },
  {
    "name": "JPMorgan International Value ETF",
    "symbol": "JIVE"
  },
  {
    "name": "J&J Snack",
    "symbol": "JJSF"
  },
  {
    "name": "Jack Henry & Associates",
    "symbol": "JKHY"
  },
  {
    "name": "JinkoSolar",
    "symbol": "JKS"
  },
  {
    "name": "J-Long Group Ltd",
    "symbol": "JL"
  },
  {
    "name": "Julong Holding Ltd",
    "symbol": "JLHL"
  },
  {
    "name": "Jones Lang LaSalle",
    "symbol": "JLL"
  },
  {
    "name": "Janus Henderson Corporate Bond ETF",
    "symbol": "JLQD"
  },
  {
    "name": "Nuveen Mortgage Opportunity Term",
    "symbol": "JLS"
  },
  {
    "name": "Janus Henderson Mortgage-Backed Securities ETF",
    "symbol": "JMBS"
  },
  {
    "name": "JPMORGAN MARKET EXPANSION ENHANCED EQUITY ETF",
    "symbol": "JMEE"
  },
  {
    "name": "JPMorgan High Yield Municipal ETF",
    "symbol": "JMHI"
  },
  {
    "name": "Jumia Technologies AG",
    "symbol": "JMIA"
  },
  {
    "name": "Janus Henderson Mid Cap Growth Alpha ETF",
    "symbol": "JMID"
  },
  {
    "name": "Nuveen Multi-Market Income Fund",
    "symbol": "JMM"
  },
  {
    "name": "JPMorgan U.S. Momentum Factor ETF",
    "symbol": "JMOM"
  },
  {
    "name": "John Marshall Bancorp Inc",
    "symbol": "JMSB"
  },
  {
    "name": "JPMorgan Sustainable Municipal Income ETF",
    "symbol": "JMSI"
  },
  {
    "name": "JPMorgan Ultra-Short Municipal ETF",
    "symbol": "JMST"
  },
  {
    "name": "JPMorgan Mortgage-Backed Securities ETF",
    "symbol": "JMTG"
  },
  {
    "name": "JPMorgan Municipal ETF",
    "symbol": "JMUB"
  },
  {
    "name": "AllianzIM U.S. Equity Buffer15 Uncapped June ETF",
    "symbol": "JNEU"
  },
  {
    "name": "Johnson & Johnson",
    "symbol": "JNJ"
  },
  {
    "name": "SPDR Bloomberg High Yield Bond ETF",
    "symbol": "JNK"
  },
  {
    "name": "Direxion Daily Junior Gold Miners Index Bull 2X Shares",
    "symbol": "JNUG"
  },
  {
    "name": "GEE Group",
    "symbol": "JOB"
  },
  {
    "name": "Joby Aviation, Inc.",
    "symbol": "JOBY"
  },
  {
    "name": "Joby Aviation, Inc. Warrant Warrant 2025/09/16 11.5C",
    "symbol": "JOBY.WS"
  },
  {
    "name": "St. Joe",
    "symbol": "JOE"
  },
  {
    "name": "Virtus Terranova U.S. Quality Momentum ETF",
    "symbol": "JOET"
  },
  {
    "name": "Japan Smaller Capitalization Fund",
    "symbol": "JOF"
  },
  {
    "name": "ATAC Credit Rotation ETF",
    "symbol": "JOJO"
  },
  {
    "name": "Johnson Outdoors",
    "symbol": "JOUT"
  },
  {
    "name": "JOYY Inc.",
    "symbol": "JOYY"
  },
  {
    "name": "Matthews Japan Active ETF",
    "symbol": "JPAN"
  },
  {
    "name": "Nuveen Preferred Income Opportunities Fund",
    "symbol": "JPC"
  },
  {
    "name": "JPMorgan Equity Focus ETF",
    "symbol": "JPEF"
  },
  {
    "name": "JPMorgan Diversified Return Emerging Markets Equity ETF",
    "symbol": "JPEM"
  },
  {
    "name": "JPMorgan Active High Yield ETF",
    "symbol": "JPHY"
  },
  {
    "name": "Nuveen Preferred & Income Term Fund",
    "symbol": "JPI"
  },
  {
    "name": "JPMorgan International Bond Opportunities ETF",
    "symbol": "JPIB"
  },
  {
    "name": "JPMorgan Income ETF",
    "symbol": "JPIE"
  },
  {
    "name": "JPMorgan Diversified Return International Equity ETF",
    "symbol": "JPIN"
  },
  {
    "name": "JPMorgan Limited Duration Bond ETF",
    "symbol": "JPLD"
  },
  {
    "name": "JPMorgan Chase",
    "symbol": "JPM"
  },
  {
    "name": "JPMorgan USD Emerging Markets Sovereign Bond ETF",
    "symbol": "JPMB"
  },
  {
    "name": "JPMorgan Diversified Return U.S. Mid Cap Equity ETF",
    "symbol": "JPME"
  },
  {
    "name": "YieldMax JPM Option Income Strategy ETF",
    "symbol": "JPMO"
  },
  {
    "name": "JPMorgan Realty Income ETF",
    "symbol": "JPRE"
  },
  {
    "name": "JPMorgan Diversified Return U.S. Small Cap Equity ETF",
    "symbol": "JPSE"
  },
  {
    "name": "JPMorgan Ultra-Short Income ETF",
    "symbol": "JPST"
  },
  {
    "name": "JPMORGAN ACTIVE SMALL CAP VALUE ETF",
    "symbol": "JPSV"
  },
  {
    "name": "JPMorgan Diversified Return U.S. Equity ETF",
    "symbol": "JPUS"
  },
  {
    "name": "Defiance Daily Target 2X Long JPM ETF",
    "symbol": "JPX"
  },
  {
    "name": "iShares JPX-Nikkei 400 ETF",
    "symbol": "JPXN"
  },
  {
    "name": "Lazard Japanese Equity ETF",
    "symbol": "JPY"
  },
  {
    "name": "Nuveen Credit Strategies Income Fund",
    "symbol": "JQC"
  },
  {
    "name": "JPMorgan U.S. Quality Factor ETF",
    "symbol": "JQUA"
  },
  {
    "name": "Janus Henderson U.S. Real Estate ETF",
    "symbol": "JRE"
  },
  {
    "name": "Nuveen Real Asset Income and Growth Fund",
    "symbol": "JRI"
  },
  {
    "name": "Nuveen Real Estate Income Fund",
    "symbol": "JRS"
  },
  {
    "name": "Jerash Holdings (US), Inc.",
    "symbol": "JRSH"
  },
  {
    "name": "James River",
    "symbol": "JRVR"
  },
  {
    "name": "JPMorgan Short Duration Core Plus ETF",
    "symbol": "JSCP"
  },
  {
    "name": "JANUS HENDERSON SECURITIZED INCOME ETF",
    "symbol": "JSI"
  },
  {
    "name": "Navient Corp 6% Snr Nts 15/12/43 Usd25",
    "symbol": "JSM"
  },
  {
    "name": "Small/Mid Cap Growth Alpha ETF",
    "symbol": "JSMD"
  },
  {
    "name": "Small Cap Growth Alpha ETF",
    "symbol": "JSML"
  },
  {
    "name": "Jasper Therapeutics",
    "symbol": "JSPR"
  },
  {
    "name": "JASPER THERAPEUTICS INC C/WTS 24/09/2026 (TO PUR COM)",
    "symbol": "JSPRW"
  },
  {
    "name": "Adasina Social Justice All Cap Global ETF",
    "symbol": "JSTC"
  },
  {
    "name": "Jet.AI Inc.",
    "symbol": "JTAI"
  },
  {
    "name": "JTAIW JETAI INC C/WTS 26/07/28(TO PUR COM)",
    "symbol": "JTAIW"
  },
  {
    "name": "JETAI INC C/WTS 26/07/28 (TO PUR COM)",
    "symbol": "JTAIZ"
  },
  {
    "name": "JPMorgan U.S. Tech Leaders ETF",
    "symbol": "JTEK"
  },
  {
    "name": "Aptus Enhanced Yield ETF",
    "symbol": "JUCY"
  },
  {
    "name": "Premium Income 20 Barrier ETF",
    "symbol": "JULH"
  },
  {
    "name": "Premium Income 30 Barrier ETF",
    "symbol": "JULJ"
  },
  {
    "name": "FT Vest U.S. Equity Max Buffer ETF - July",
    "symbol": "JULM"
  },
  {
    "name": "PGIM S&P 500 Buffer 12 ETF - July",
    "symbol": "JULP"
  },
  {
    "name": "AllianzIM U.S. Large Cap Buffer10 Jul ETF",
    "symbol": "JULT"
  },
  {
    "name": "AllianzIM U.S. Equity Buffer15 Uncapped Jul ETF",
    "symbol": "JULU"
  },
  {
    "name": "ALLIANZIM U.S. LARGE CAP BUFFER20 JUL ETF",
    "symbol": "JULW"
  },
  {
    "name": "Trueshares Structured Outcome (July) ETF",
    "symbol": "JULZ"
  },
  {
    "name": "FT Vest U.S. Equity Max Buffer ETF - June",
    "symbol": "JUNM"
  },
  {
    "name": "PGIM S&P 500 Buffer 12 ETF - June",
    "symbol": "JUNP"
  },
  {
    "name": "Jupiter Neurosciences",
    "symbol": "JUNS"
  },
  {
    "name": "AllianzIM U.S. Large Cap Buffer10 Jun ETF",
    "symbol": "JUNT"
  },
  {
    "name": "AllianzIM U.S. Large Cap Buffer20 Jun ETF",
    "symbol": "JUNW"
  },
  {
    "name": "TrueShares Structured Outcome (June) ETF",
    "symbol": "JUNZ"
  },
  {
    "name": "Jupiter Wellness, Inc. Warrants 2025/06/17 8.5C",
    "symbol": "JUPWW"
  },
  {
    "name": "JPMORGAN U.S. RESEARCH ENHANCED LARGE CAP ETF",
    "symbol": "JUSA"
  },
  {
    "name": "Goldman Sachs JUST U.S. Large Cap Equity ETF",
    "symbol": "JUST"
  },
  {
    "name": "Coffee",
    "symbol": "JVA"
  },
  {
    "name": "JPMorgan U.S. Value Factor ETF",
    "symbol": "JVAL"
  },
  {
    "name": "JVSPAC ACQUISITION CORP COM NPV (SUB/ RIGHTS 26/11/26)",
    "symbol": "JVSAR"
  },
  {
    "name": "JVSPAC Acquisition Corp.",
    "symbol": "JVSAU"
  },
  {
    "name": "Jowell Global Ltd.",
    "symbol": "JWEL"
  },
  {
    "name": "Jaws Mustang Acquisition Corporation Warrant",
    "symbol": "JWSM.WS"
  },
  {
    "name": "JX Luxventure Limited",
    "symbol": "JXG"
  },
  {
    "name": "iShares Global Utilities ETF",
    "symbol": "JXI"
  },
  {
    "name": "Jackson Financial Inc",
    "symbol": "JXN"
  },
  {
    "name": "Jackson Financial Inc",
    "symbol": "JXN-A"
  },
  {
    "name": "Janus Henderson Transformational Growth ETF",
    "symbol": "JXX"
  },
  {
    "name": "Jyong Biotech Ltd.",
    "symbol": "JYB"
  },
  {
    "name": "Jayud Global Logistics Ltd.",
    "symbol": "JYD"
  },
  {
    "name": "Joint",
    "symbol": "JYNT"
  },
  {
    "name": "Jianzhi Education Technology Group Company Ltd.",
    "symbol": "JZ"
  },
  {
    "name": "Jiuzi Holdings Inc.",
    "symbol": "JZXN"
  },
  {
    "name": "Kellanova",
    "symbol": "K"
  },
  {
    "name": "Kadant",
    "symbol": "KAI"
  },
  {
    "name": "KALA BIO",
    "symbol": "KALA"
  },
  {
    "name": "Kaiser Aluminum",
    "symbol": "KALU"
  },
  {
    "name": "Kalvista Pharmaceuticals Inc",
    "symbol": "KALV"
  },
  {
    "name": "Kaman",
    "symbol": "KAMN"
  },
  {
    "name": "Kairos Pharma, Ltd.",
    "symbol": "KAPA"
  },
  {
    "name": "Innovator U.S. Small Cap Power Buffer ETF - April",
    "symbol": "KAPR"
  },
  {
    "name": "OPENLANE",
    "symbol": "KAR"
  },
  {
    "name": "Karooooo Ltd.",
    "symbol": "KARO"
  },
  {
    "name": "KraneShares Electric Vehicles and Future Mobility Index ETF",
    "symbol": "KARS"
  },
  {
    "name": "Innovator U.S. Small Cap Power Buffer ETF - August",
    "symbol": "KAUG"
  },
  {
    "name": "Kaival Brands Innovations Group, Inc.",
    "symbol": "KAVL"
  },
  {
    "name": "KB Financial Group Inc",
    "symbol": "KB"
  },
  {
    "name": "KraneShares Bosera MSCI China A 50 Connect Index ETF",
    "symbol": "KBA"
  },
  {
    "name": "KRANESHARES 2X LONG BABA DAILY ETF",
    "symbol": "KBAB"
  },
  {
    "name": "Kayne Anderson BDC, Inc.",
    "symbol": "KBDC"
  },
  {
    "name": "SPDR S&P Bank ETF",
    "symbol": "KBE"
  },
  {
    "name": "KB Home",
    "symbol": "KBH"
  },
  {
    "name": "KBR Inc",
    "symbol": "KBR"
  },
  {
    "name": "Chenghe Acquisition",
    "symbol": "KBSX"
  },
  {
    "name": "KraneShares 90% KWEB Defined Outcome Through January 2026 ETF",
    "symbol": "KBUF"
  },
  {
    "name": "Invesco KBW Bank ETF",
    "symbol": "KBWB"
  },
  {
    "name": "Invesco KBW High Dividend Yield Financial ETF",
    "symbol": "KBWD"
  },
  {
    "name": "Invesco KBW Property & Casualty Insurance ETF",
    "symbol": "KBWP"
  },
  {
    "name": "Invesco KBW Regional Banking ETF",
    "symbol": "KBWR"
  },
  {
    "name": "Invesco KBW Premium Yield Equity REIT ETF",
    "symbol": "KBWY"
  },
  {
    "name": "Kingsoft Cloud Holdings Ltd",
    "symbol": "KC"
  },
  {
    "name": "KraneShares China Alpha Index ETF",
    "symbol": "KCAI"
  },
  {
    "name": "KRANESHARES CALIFORNIA CARBON ALLOWANCE ETF",
    "symbol": "KCCA"
  },
  {
    "name": "SPDR S&P Capital Markets ETF",
    "symbol": "KCE"
  },
  {
    "name": "Kochav Defense Acquisition Corp",
    "symbol": "KCHV"
  },
  {
    "name": "Kochav Defense Acquisition Corp",
    "symbol": "KCHVR"
  },
  {
    "name": "Kochav Defense Acquisition Corp.",
    "symbol": "KCHVU"
  },
  {
    "name": "KraneShares Sustainable Ultra Short Duration Index ETF",
    "symbol": "KCSH"
  },
  {
    "name": "Kyndryl",
    "symbol": "KD"
  },
  {
    "name": "Innovator U.S. Small Cap Power Buffer ETF - December",
    "symbol": "KDEC"
  },
  {
    "name": "PLUS Korea Defense Industry Index ETF",
    "symbol": "KDEF"
  },
  {
    "name": "KINDLY MD INC C/WTS 31/05/2029 (TO PUR COM)",
    "symbol": "KDLYW"
  },
  {
    "name": "Chinook Therapeutics, Inc.",
    "symbol": "KDNY"
  },
  {
    "name": "Keurig Dr Pepper Inc",
    "symbol": "KDP"
  },
  {
    "name": "Kingsbarn Tactical Bond ETF",
    "symbol": "KDRN"
  },
  {
    "name": "Kimball Electronics",
    "symbol": "KE"
  },
  {
    "name": "Keating Active ETF",
    "symbol": "KEAT"
  },
  {
    "name": "Kelly",
    "symbol": "KELYA"
  },
  {
    "name": "Kelly",
    "symbol": "KELYB"
  },
  {
    "name": "KraneShares Emerging Markets Consumer Technology ETF",
    "symbol": "KEMQ"
  },
  {
    "name": "KraneShares MSCI Emerging Markets ex China Index ETF",
    "symbol": "KEMX"
  },
  {
    "name": "Kenon",
    "symbol": "KEN"
  },
  {
    "name": "Korea Electric Power",
    "symbol": "KEP"
  },
  {
    "name": "Kewaunee Scientific",
    "symbol": "KEQU"
  },
  {
    "name": "KRANESHARES EUROPEAN CARBON ALLOWANCE ETF",
    "symbol": "KEUA"
  },
  {
    "name": "Kirby",
    "symbol": "KEX"
  },
  {
    "name": "KeyCorp",
    "symbol": "KEY"
  },
  {
    "name": "Keysight",
    "symbol": "KEYS"
  },
  {
    "name": "Korea Fund Inc",
    "symbol": "KF"
  },
  {
    "name": "Innovator US Small Cap Power Buffer ETF - February",
    "symbol": "KFEB"
  },
  {
    "name": "Kentucky First Federal",
    "symbol": "KFFB"
  },
  {
    "name": "K&F Growth Acquisition Corp II",
    "symbol": "KFII"
  },
  {
    "name": "K&F Growth Acquisition Corp II",
    "symbol": "KFIIR"
  },
  {
    "name": "K&F Growth Acquisition Corp II",
    "symbol": "KFIIU"
  },
  {
    "name": "Kforce",
    "symbol": "KFRC"
  },
  {
    "name": "Kingsway",
    "symbol": "KFS"
  },
  {
    "name": "Korn Ferry",
    "symbol": "KFY"
  },
  {
    "name": "Kestrel",
    "symbol": "KG"
  },
  {
    "name": "Kinross",
    "symbol": "KGC"
  },
  {
    "name": "Kolibri Global Energy Inc.",
    "symbol": "KGEI"
  },
  {
    "name": "Kurv Gold Enhanced Income ETF",
    "symbol": "KGLD"
  },
  {
    "name": "KraneShares MSCI China Clean Technology Index ETF",
    "symbol": "KGRN"
  },
  {
    "name": "Kodiak Gas Services, Inc,",
    "symbol": "KGS"
  },
  {
    "name": "The Kraft Heinz Company",
    "symbol": "KHC"
  },
  {
    "name": "Kensington Hedged Premium Income ETF",
    "symbol": "KHPI"
  },
  {
    "name": "KraneShares Asia Pacific High Income Bond ETF",
    "symbol": "KHYB"
  },
  {
    "name": "Orthopediatrics Corp",
    "symbol": "KIDS"
  },
  {
    "name": "Classover Holdings Inc",
    "symbol": "KIDZ"
  },
  {
    "name": "Battery Future Acquisition Corp.",
    "symbol": "KIDZW"
  },
  {
    "name": "SPDR S&P Insurance ETF",
    "symbol": "KIE"
  },
  {
    "name": "Kimco",
    "symbol": "KIM"
  },
  {
    "name": "KIMCO REALTY CORP DEP SHS REPSTG PFD CONV CL N 7.25%",
    "symbol": "KIM.PRN"
  },
  {
    "name": "Kingstone",
    "symbol": "KINS"
  },
  {
    "name": "KKR Income Opportunities Fund",
    "symbol": "KIO"
  },
  {
    "name": "Kirkland's",
    "symbol": "KIRK"
  },
  {
    "name": "Nauticus Robotics, Inc.",
    "symbol": "KITT"
  },
  {
    "name": "Nauticus Robotics, Inc.",
    "symbol": "KITTW"
  },
  {
    "name": "Innovator U.S. Small Cap Power Buffer ETF - January",
    "symbol": "KJAN"
  },
  {
    "name": "Innovator U.S. Small Cap Power Buffer ETF - July",
    "symbol": "KJUL"
  },
  {
    "name": "Innovator U.S. Small Cap Power Buffer ETF - June",
    "symbol": "KJUN"
  },
  {
    "name": "KKR & Co LP",
    "symbol": "KKR"
  },
  {
    "name": "KKR & CO INC 6.25% MAND CONV PREF SHARES SER D",
    "symbol": "KKR.PRD"
  },
  {
    "name": "KKR Group Finance Co. IX LLC.",
    "symbol": "KKRS"
  },
  {
    "name": "KKR & CO INC 6.875% NOTES DUE 01/06/2065 USD25",
    "symbol": "KKRT"
  },
  {
    "name": "KLA-Tencor",
    "symbol": "KLAC"
  },
  {
    "name": "KinderCare Learning Companies, Inc. (Revived IPO)",
    "symbol": "KLC"
  },
  {
    "name": "WK Kellogg Co.",
    "symbol": "KLG"
  },
  {
    "name": "Kulicke & Soffa",
    "symbol": "KLIC"
  },
  {
    "name": "KraneShares China Internet and Covered Call Strategy ETF",
    "symbol": "KLIP"
  },
  {
    "name": "Invesco MSCI North America Climate ETF",
    "symbol": "KLMN"
  },
  {
    "name": "Invesco MSCI Global Climate 500 ETF",
    "symbol": "KLMT"
  },
  {
    "name": "Direxion Daily Global Clean Energy Bull 2X Shares",
    "symbol": "KLNE"
  },
  {
    "name": "Kaleyra Inc",
    "symbol": "KLR"
  },
  {
    "name": "Kalaris Therapeutics Inc.",
    "symbol": "KLRS"
  },
  {
    "name": "Klotho Neurosciences, Inc.",
    "symbol": "KLTO"
  },
  {
    "name": "VEEA INC C/WTS 21/06/2029",
    "symbol": "KLTOW"
  },
  {
    "name": "Kaltura, Inc.",
    "symbol": "KLTR"
  },
  {
    "name": "KLX Energy Services Holdings Inc",
    "symbol": "KLXE"
  },
  {
    "name": "Kraneshares Global Luxury Index ETF",
    "symbol": "KLXY"
  },
  {
    "name": "Innovator US Small Cap Power Buffer ETF - March",
    "symbol": "KMAR"
  },
  {
    "name": "Innovator U.S. Small Cap Power Buffer ETF - May",
    "symbol": "KMAY"
  },
  {
    "name": "Kimberly-Clark",
    "symbol": "KMB"
  },
  {
    "name": "Key Mining Corp.",
    "symbol": "KMCM"
  },
  {
    "name": "Kamada",
    "symbol": "KMDA"
  },
  {
    "name": "KMG Chemicals",
    "symbol": "KMG"
  },
  {
    "name": "Kinder Morgan",
    "symbol": "KMI"
  },
  {
    "name": "Virtus KAR Mid-Cap ETF",
    "symbol": "KMID"
  },
  {
    "name": "KraneShares 2x Long MELI Daily ETF",
    "symbol": "KMLI"
  },
  {
    "name": "KraneShares Mount Lucas Managed Futures Index Strategy ETF",
    "symbol": "KMLM"
  },
  {
    "name": "Kemper Corp",
    "symbol": "KMPB"
  },
  {
    "name": "Kemper",
    "symbol": "KMPR"
  },
  {
    "name": "K-Tech Solutions Company Limited",
    "symbol": "KMRK"
  },
  {
    "name": "Kennametal",
    "symbol": "KMT"
  },
  {
    "name": "Kestra Medical Technologies Inc",
    "symbol": "KMTS"
  },
  {
    "name": "CarMax",
    "symbol": "KMX"
  },
  {
    "name": "Knowles",
    "symbol": "KN"
  },
  {
    "name": "INVESCO NEXT GEN CONNECTIVITY ETF",
    "symbol": "KNCT"
  },
  {
    "name": "Kandi",
    "symbol": "KNDI"
  },
  {
    "name": "Knife River Corp",
    "symbol": "KNF"
  },
  {
    "name": "FT Vest S&P 500 Dividend Aristocrats Target Income ETF",
    "symbol": "KNG"
  },
  {
    "name": "First Trust S&P 500 Diversified Dividend Aristocrats ETF",
    "symbol": "KNGZ"
  },
  {
    "name": "Knoll",
    "symbol": "KNL"
  },
  {
    "name": "AXS Knowledge Leaders ETF",
    "symbol": "KNO"
  },
  {
    "name": "KNOT Offshore Partners LP",
    "symbol": "KNOP"
  },
  {
    "name": "Innovator U.S. Small Cap Power Buffer ETF - November",
    "symbol": "KNOV"
  },
  {
    "name": "Fundamentals First ETF",
    "symbol": "KNOW"
  },
  {
    "name": "Simplify Kayne Anderson Energy and Infrastructure Credit ETF",
    "symbol": "KNRG"
  },
  {
    "name": "Knorex Ltd.",
    "symbol": "KNRX"
  },
  {
    "name": "Kiniksa Pharmaceuticals Ltd.",
    "symbol": "KNSA"
  },
  {
    "name": "Kinsale Capital",
    "symbol": "KNSL"
  },
  {
    "name": "Kinetik Holdings Inc.",
    "symbol": "KNTK"
  },
  {
    "name": "Know Labs, Inc.",
    "symbol": "KNW"
  },
  {
    "name": "Knight Transportation",
    "symbol": "KNX"
  },
  {
    "name": "Coca-Cola",
    "symbol": "KO"
  },
  {
    "name": "Innovator U.S. Small Cap Power Buffer ETF - October",
    "symbol": "KOCT"
  },
  {
    "name": "Kodiak Sciences Inc.",
    "symbol": "KOD"
  },
  {
    "name": "Eastman Kodak",
    "symbol": "KODK"
  },
  {
    "name": "Coca-Cola Femsa SAB de CV",
    "symbol": "KOF"
  },
  {
    "name": "KraneShares Global Humanoid and Embodied Intelligence Index ETF",
    "symbol": "KOID"
  },
  {
    "name": "Xtrackers MSCI Kokusai Equity ETF",
    "symbol": "KOKU"
  },
  {
    "name": "ProShares UltraShort Bloomberg Natural Gas",
    "symbol": "KOLD"
  },
  {
    "name": "SPDR S&P Kensho New Economies Composite ETF",
    "symbol": "KOMP"
  },
  {
    "name": "Formidable Fortress ETF",
    "symbol": "KONG"
  },
  {
    "name": "NORTH SHORE EQUITY ROTATION ETF",
    "symbol": "KOOL"
  },
  {
    "name": "Koppers",
    "symbol": "KOP"
  },
  {
    "name": "Kopin",
    "symbol": "KOPN"
  },
  {
    "name": "KORE Wireless Group, Inc.",
    "symbol": "KORE"
  },
  {
    "name": "American Century Diversified Corporate Bond ETF",
    "symbol": "KORP"
  },
  {
    "name": "Direxion Daily MSCI South Korea Bull 3x Shares",
    "symbol": "KORU"
  },
  {
    "name": "Kosmos",
    "symbol": "KOS"
  },
  {
    "name": "Koss",
    "symbol": "KOSS"
  },
  {
    "name": "Kochav Defense Acquisition Corp.",
    "symbol": "KOXXU"
  },
  {
    "name": "KRANESHARES 2X LONG PDD DAILY ETF",
    "symbol": "KPDD"
  },
  {
    "name": "Katapult Holdings, Inc.",
    "symbol": "KPLT"
  },
  {
    "name": "Katapult Holdings, Inc.",
    "symbol": "KPLTW"
  },
  {
    "name": "KraneShares 100% KWEB Defined Outcome Through January 2026 ETF",
    "symbol": "KPRO"
  },
  {
    "name": "Kiora Pharmaceuticals",
    "symbol": "KPRX"
  },
  {
    "name": "Karyopharm Therapeutics",
    "symbol": "KPTI"
  },
  {
    "name": "Kurv Technology Titans Select ETF",
    "symbol": "KQQQ"
  },
  {
    "name": "Kroger",
    "symbol": "KR"
  },
  {
    "name": "Kraton Performance Polymers",
    "symbol": "KRA"
  },
  {
    "name": "KRAT",
    "symbol": "KRAT"
  },
  {
    "name": "KraneShares Global Carbon Strategy ETF",
    "symbol": "KRBN"
  },
  {
    "name": "Kilroy",
    "symbol": "KRC"
  },
  {
    "name": "SPDR S&P Regional Banking ETF",
    "symbol": "KRE"
  },
  {
    "name": "KKR Real Estate Finance Trust Inc.",
    "symbol": "KREF"
  },
  {
    "name": "Kite",
    "symbol": "KRG"
  },
  {
    "name": "36Kr Holdings",
    "symbol": "KRKR"
  },
  {
    "name": "Global X Conscious Companies ETF",
    "symbol": "KRMA"
  },
  {
    "name": "Repro Med Systems, Inc.",
    "symbol": "KRMD"
  },
  {
    "name": "Karman Holdings (TCFIII SPACECO HOLDINGS LLC)",
    "symbol": "KRMN"
  },
  {
    "name": "Kernel Group Holdings Inc",
    "symbol": "KRNL"
  },
  {
    "name": "Kernel Group Holdings, Inc. Warrant",
    "symbol": "KRNLW"
  },
  {
    "name": "Kornit Digital",
    "symbol": "KRNT"
  },
  {
    "name": "Kearny",
    "symbol": "KRNY"
  },
  {
    "name": "Kronos",
    "symbol": "KRO"
  },
  {
    "name": "Global X AgTech & Food Innovation ETF",
    "symbol": "KROP"
  },
  {
    "name": "Keros Therapeutics, Inc.",
    "symbol": "KROS"
  },
  {
    "name": "Kimbell Royalty Partners LP",
    "symbol": "KRP"
  },
  {
    "name": "Korro Bio, Inc.",
    "symbol": "KRRO"
  },
  {
    "name": "Karat Packaging Inc.",
    "symbol": "KRT"
  },
  {
    "name": "Kura Sushi USA, Inc.",
    "symbol": "KRUS"
  },
  {
    "name": "Unusual Whales Subversive Republican Trading ETF",
    "symbol": "KRUZ"
  },
  {
    "name": "KBW Regional Banking Index",
    "symbol": "KRX"
  },
  {
    "name": "Krystal Biotech Inc.",
    "symbol": "KRYS"
  },
  {
    "name": "iShares MSCI Saudi Arabia ETF",
    "symbol": "KSA"
  },
  {
    "name": "Knightscope Inc.",
    "symbol": "KSCP"
  },
  {
    "name": "Innovator U.S. Small Cap Power Buffer ETF - September",
    "symbol": "KSEP"
  },
  {
    "name": "Kaspi.KZ",
    "symbol": "KSPI"
  },
  {
    "name": "KraneShares Hedgeye Hedged Equity Index ETF",
    "symbol": "KSPY"
  },
  {
    "name": "Kohl's",
    "symbol": "KSS"
  },
  {
    "name": "KraneShares SSE STAR Market 50 Index ETF",
    "symbol": "KSTR"
  },
  {
    "name": "KT Corp",
    "symbol": "KT"
  },
  {
    "name": "Kontoor Brands, Inc.",
    "symbol": "KTB"
  },
  {
    "name": "Key Tronic",
    "symbol": "KTCC"
  },
  {
    "name": "KraneShares Hang Seng TECH Index ETF",
    "symbol": "KTEC"
  },
  {
    "name": "Deutsche Municipal Income Trust",
    "symbol": "KTF"
  },
  {
    "name": "Corts Trust Peco Energy Capital Trust III",
    "symbol": "KTH"
  },
  {
    "name": "Credit Enhanced Corts Trust 8.2050% Pref Perpetual Usd25",
    "symbol": "KTN"
  },
  {
    "name": "Kratos Defense & Security Solutions",
    "symbol": "KTOS"
  },
  {
    "name": "Pasithea Therapeutics Corp.",
    "symbol": "KTTA"
  },
  {
    "name": "Pasithea Therapeutics Corp Warrant",
    "symbol": "KTTAW"
  },
  {
    "name": "Kuke Music Holding Limited",
    "symbol": "KUKE"
  },
  {
    "name": "KULR Technology Group, Inc.",
    "symbol": "KULR"
  },
  {
    "name": "Kura Oncology",
    "symbol": "KURA"
  },
  {
    "name": "KraneShares MSCI All China Health Care Index ETF",
    "symbol": "KURE"
  },
  {
    "name": "Alkuri Global Acquisition Corp.",
    "symbol": "KURIU"
  },
  {
    "name": "KEEN VISION ACQUISITION CORPORATION",
    "symbol": "KVAC"
  },
  {
    "name": "Keen Vision Acquisition Corp.",
    "symbol": "KVACU"
  },
  {
    "name": "KEEN VISION ACQUISITION CORPORATION C/WTS 15/03/2028 (TO PUR ORD)",
    "symbol": "KVACW"
  },
  {
    "name": "KVH Industries Inc",
    "symbol": "KVHI"
  },
  {
    "name": "KraneShares Value Line Dynamic Dividend Equity Index ETF",
    "symbol": "KVLE"
  },
  {
    "name": "Kenvue Inc",
    "symbol": "KVUE"
  },
  {
    "name": "Klaviyo, Inc.",
    "symbol": "KVYO"
  },
  {
    "name": "Kennedy-Wilson",
    "symbol": "KW"
  },
  {
    "name": "KraneShares CSI China Internet ETF",
    "symbol": "KWEB"
  },
  {
    "name": "K Wave Media Ltd",
    "symbol": "KWM"
  },
  {
    "name": "K WAVE MEDIA LTD C/WTS 14/05/2030(TO PUR COM)",
    "symbol": "KWMWW"
  },
  {
    "name": "Quaker Chemical",
    "symbol": "KWR"
  },
  {
    "name": "iShares MSCI KUWAIT ETF",
    "symbol": "KWT"
  },
  {
    "name": "iShares Global Consumer Staples ETF",
    "symbol": "KXI"
  },
  {
    "name": "Kaixin Auto Group",
    "symbol": "KXIN"
  },
  {
    "name": "Keyarch Acquisition Corp",
    "symbol": "KYCHR"
  },
  {
    "name": "Kymera Therapeutics, Inc.",
    "symbol": "KYMR"
  },
  {
    "name": "Kayne Anderson MLP Investment Company",
    "symbol": "KYN"
  },
  {
    "name": "Kyverna Therapeutics",
    "symbol": "KYTX"
  },
  {
    "name": "Kazia Therapeutics Limited",
    "symbol": "KZIA"
  },
  {
    "name": "Kezar Life Sciences Inc.",
    "symbol": "KZR"
  },
  {
    "name": "Loews",
    "symbol": "L"
  },
  {
    "name": "Standard BioTools Inc.",
    "symbol": "LAB"
  },
  {
    "name": "Direxion Daily S&P Biotech Bear 3x Shares",
    "symbol": "LABD"
  },
  {
    "name": "Landos Biopharma, Inc.",
    "symbol": "LABP"
  },
  {
    "name": "Direxion Daily S&P Biotech Bull 3x Shares",
    "symbol": "LABU"
  },
  {
    "name": "Lithium Americas Corp.",
    "symbol": "LAC"
  },
  {
    "name": "Lithia Motors",
    "symbol": "LAD"
  },
  {
    "name": "Ladder Capital",
    "symbol": "LADR"
  },
  {
    "name": "SEALSQ Corp",
    "symbol": "LAES"
  },
  {
    "name": "Lakeland",
    "symbol": "LAKE"
  },
  {
    "name": "FIRST TRUST MULTI-STRATEGY ALTERNATIVE ETF",
    "symbol": "LALT"
  },
  {
    "name": "Lamar Advertising",
    "symbol": "LAMR"
  },
  {
    "name": "Gladstone Land",
    "symbol": "LAND"
  },
  {
    "name": "Gladstone Land Corp",
    "symbol": "LANDM"
  },
  {
    "name": "Gladstone Land Corp",
    "symbol": "LANDO"
  },
  {
    "name": "Gladstone Land",
    "symbol": "LANDP"
  },
  {
    "name": "Lanvin Group Holdings Ltd",
    "symbol": "LANV"
  },
  {
    "name": "Lanvin Group Holdings Limited C/WTS (TO PUR COM)",
    "symbol": "LANV.WS"
  },
  {
    "name": "Innovator Premium Income 15 Buffer ETF - April",
    "symbol": "LAPR"
  },
  {
    "name": "LITHIUM ARGENTINA AG",
    "symbol": "LAR"
  },
  {
    "name": "Landmark",
    "symbol": "LARK"
  },
  {
    "name": "Laser Photonics Corp.",
    "symbol": "LASE"
  },
  {
    "name": "nLIGHT",
    "symbol": "LASR"
  },
  {
    "name": "Laureate Education Inc.",
    "symbol": "LAUR"
  },
  {
    "name": "CS Disco, Inc.",
    "symbol": "LAW"
  },
  {
    "name": "ROBOT CONSULTING CO LTD SPON ADS EACH REP ORD",
    "symbol": "LAWR"
  },
  {
    "name": "STKd 100% NVDA & 100% AMD ETF",
    "symbol": "LAYS"
  },
  {
    "name": "Lazard",
    "symbol": "LAZ"
  },
  {
    "name": "Luminar Technologies, Inc.",
    "symbol": "LAZR"
  },
  {
    "name": "Luminar Technologies, Inc. Warrant 2024/03/25 11.5C",
    "symbol": "LAZRW"
  },
  {
    "name": "LandBridge Co. LLC",
    "symbol": "LB"
  },
  {
    "name": "Lakeland",
    "symbol": "LBAI"
  },
  {
    "name": "Leatherback Long/Short Alternative Yield ETF",
    "symbol": "LBAY"
  },
  {
    "name": "Lakeshore Acquisition Group II Corp.",
    "symbol": "LBBB"
  },
  {
    "name": "Lakeshore Acquisition Group II Corp. Warrant",
    "symbol": "LBBBR"
  },
  {
    "name": "Lakeshore Acquisition II Equity Warrants Exp 18th Nov 2026 Warrant",
    "symbol": "LBBBW"
  },
  {
    "name": "Luther Burbank Corp",
    "symbol": "LBC"
  },
  {
    "name": "Liberty Broadband Corp",
    "symbol": "LBDAV"
  },
  {
    "name": "Liberty Broadband Corp",
    "symbol": "LBDKV"
  },
  {
    "name": "Li Bang International Corporation Inc.",
    "symbol": "LBGJ"
  },
  {
    "name": "WHITEWOLF PUBLICLY LISTED PRIVATE EQUITY ETF",
    "symbol": "LBO"
  },
  {
    "name": "4D Pharma PLC",
    "symbol": "LBPS"
  },
  {
    "name": "Liberty Broadband",
    "symbol": "LBRDA"
  },
  {
    "name": "Liberty Broadband",
    "symbol": "LBRDK"
  },
  {
    "name": "Liberty Broadband Corp",
    "symbol": "LBRDP"
  },
  {
    "name": "Libera Gaming Operations, Inc",
    "symbol": "LBRJ"
  },
  {
    "name": "Liberty Oilfield Services Inc.",
    "symbol": "LBRT"
  },
  {
    "name": "Liberty Global PLC",
    "symbol": "LBTYA"
  },
  {
    "name": "Liberty Global PLC",
    "symbol": "LBTYB"
  },
  {
    "name": "Liberty Global PLC",
    "symbol": "LBTYK"
  },
  {
    "name": "Liberty Global Ltd",
    "symbol": "LBYAV"
  },
  {
    "name": "Liberty Global Ltd",
    "symbol": "LBYKV"
  },
  {
    "name": "LendingClub",
    "symbol": "LC"
  },
  {
    "name": "Landcadia Holdings IV Inc",
    "symbol": "LCA"
  },
  {
    "name": "Landcadia Holdings IV, Inc.",
    "symbol": "LCAHU"
  },
  {
    "name": "Landcadia Holdings IV, Inc. Warrant",
    "symbol": "LCAHW"
  },
  {
    "name": "Principal Capital Appreciation Select ETF",
    "symbol": "LCAP"
  },
  {
    "name": "LAKESHORE ACQUISITION III CORP",
    "symbol": "LCCC"
  },
  {
    "name": "Lakeshore Acquisition III Corp",
    "symbol": "LCCCR"
  },
  {
    "name": "Lakeshore Acquisition III Corp.",
    "symbol": "LCCCU"
  },
  {
    "name": "GraniteShares 2x Long LCID Daily ETF",
    "symbol": "LCDL"
  },
  {
    "name": "JPMorgan Fundamental Data Science Large Core ETF",
    "symbol": "LCDS"
  },
  {
    "name": "Touchstone US Large Cap Focused ETF",
    "symbol": "LCF"
  },
  {
    "name": "LOCAFY LIMITED",
    "symbol": "LCFY"
  },
  {
    "name": "Locafy Equity Warrant Exp 23rd Mar 2027",
    "symbol": "LCFYW"
  },
  {
    "name": "Sterling Capital Focus Equity ETF",
    "symbol": "LCG"
  },
  {
    "name": "Lucid Group Inc",
    "symbol": "LCID"
  },
  {
    "name": "LCI Industries",
    "symbol": "LCII"
  },
  {
    "name": "Logan Capital Broad Innovative Growth ETF",
    "symbol": "LCLG"
  },
  {
    "name": "LCNB Corp",
    "symbol": "LCNB"
  },
  {
    "name": "Pacer S&P 500 Quality FCF Aristocrats ETF",
    "symbol": "LCOW"
  },
  {
    "name": "Leuthold Core ETF",
    "symbol": "LCR"
  },
  {
    "name": "BlackRock World ex U.S. Carbon Transition Readiness ETF",
    "symbol": "LCTD"
  },
  {
    "name": "BlackRock U.S. Carbon Transition Readiness ETF",
    "symbol": "LCTU"
  },
  {
    "name": "Lineage Cell Therapeutics Inc",
    "symbol": "LCTX"
  },
  {
    "name": "Lifetime",
    "symbol": "LCUT"
  },
  {
    "name": "LifeX 2035 Term Income ETF",
    "symbol": "LDDR"
  },
  {
    "name": "iShares ESG MSCI EM Leaders ETF",
    "symbol": "LDEM"
  },
  {
    "name": "LifeX 2040 Term Income ETF",
    "symbol": "LDER"
  },
  {
    "name": "loanDepot, Inc.",
    "symbol": "LDI"
  },
  {
    "name": "Leidos",
    "symbol": "LDOS"
  },
  {
    "name": "Cohen & Steers Limited Duration Preferred and Income Fund, Inc",
    "symbol": "LDP"
  },
  {
    "name": "iShares iBonds 1-5 Year Corporate Ladder ETF",
    "symbol": "LDRC"
  },
  {
    "name": "iShares iBonds 1-5 Year High Yield and Income Ladder ETF",
    "symbol": "LDRH"
  },
  {
    "name": "iShares iBonds 1-5 Year Tips Ladder ETF",
    "symbol": "LDRI"
  },
  {
    "name": "LifeX 2045 Term Income ETF",
    "symbol": "LDRR"
  },
  {
    "name": "iShares iBonds 1-5 Year Treasury Ladder ETF",
    "symbol": "LDRT"
  },
  {
    "name": "SGI Enhanced Market Leaders ETF",
    "symbol": "LDRX"
  },
  {
    "name": "First Trust Low Duration Strategic Focus ETF",
    "symbol": "LDSF"
  },
  {
    "name": "PIMCO Low Duration Exchange-Traded Fund",
    "symbol": "LDUR"
  },
  {
    "name": "Lendway",
    "symbol": "LDWY"
  },
  {
    "name": "Lands' End",
    "symbol": "LE"
  },
  {
    "name": "Lear",
    "symbol": "LEA"
  },
  {
    "name": "Siren DIVCON Leaders Dividend ETF",
    "symbol": "LEAD"
  },
  {
    "name": "Lafayette Energy Corp.",
    "symbol": "LEC"
  },
  {
    "name": "Lincoln",
    "symbol": "LECO"
  },
  {
    "name": "SemiLEDs",
    "symbol": "LEDS"
  },
  {
    "name": "Lee Enterprises",
    "symbol": "LEE"
  },
  {
    "name": "Leggett & Platt",
    "symbol": "LEG"
  },
  {
    "name": "Legacy Housing Corp",
    "symbol": "LEGH"
  },
  {
    "name": "Legend Biotech",
    "symbol": "LEGN"
  },
  {
    "name": "ALGOMA STL GROUP INC",
    "symbol": "LEGOU"
  },
  {
    "name": "First Trust Indxx Innovative Transaction & Process ETF",
    "symbol": "LEGR"
  },
  {
    "name": "Legato Merger Corp III",
    "symbol": "LEGT"
  },
  {
    "name": "Legato Merger Corp. III",
    "symbol": "LEGT.U"
  },
  {
    "name": "LEGATO MERGER CORP III WTS (TO SUB FOR ORD)",
    "symbol": "LEGT.WS"
  },
  {
    "name": "iShares J.P. Morgan EM Local Currency Bond ETF",
    "symbol": "LEMB"
  },
  {
    "name": "Lennar",
    "symbol": "LEN"
  },
  {
    "name": "Lennar",
    "symbol": "LEN.B"
  },
  {
    "name": "SARMAYA THEMATIC ETF",
    "symbol": "LENS"
  },
  {
    "name": "Therapeutics",
    "symbol": "LENZ"
  },
  {
    "name": "Dreyfus Strategic Municipals Inc.",
    "symbol": "LEO"
  },
  {
    "name": "Leslie's, Inc.",
    "symbol": "LESL"
  },
  {
    "name": "Centrus",
    "symbol": "LEU"
  },
  {
    "name": "The Lion Electric Company Warrant",
    "symbol": "LEV.WS"
  },
  {
    "name": "Levi Strauss & Co",
    "symbol": "LEVI"
  },
  {
    "name": "Alexis Practical Tactical ETF",
    "symbol": "LEXI"
  },
  {
    "name": "Lexaria Bioscience Corp",
    "symbol": "LEXX"
  },
  {
    "name": "Lexaria Bioscience Corp",
    "symbol": "LEXXW"
  },
  {
    "name": "LifeX 2048 Longevity Income ETF",
    "symbol": "LFAE"
  },
  {
    "name": "LifeX 2049 Longevity Income ETF",
    "symbol": "LFAF"
  },
  {
    "name": "LifeX 2050 Longevity Income ETF",
    "symbol": "LFAI"
  },
  {
    "name": "LifeX 2051 Longevity Income ETF",
    "symbol": "LFAJ"
  },
  {
    "name": "LifeX 2052 Longevity Income ETF",
    "symbol": "LFAK"
  },
  {
    "name": "LifeX 2053 Longevity Income ETF",
    "symbol": "LFAL"
  },
  {
    "name": "LifeX 2054 Longevity Income ETF",
    "symbol": "LFAN"
  },
  {
    "name": "LifeX 2055 Longevity Income ETF",
    "symbol": "LFAO"
  },
  {
    "name": "LifeX 2056 Longevity Income ETF",
    "symbol": "LFAQ"
  },
  {
    "name": "LifeX 2057 Longevity Income ETF",
    "symbol": "LFAR"
  },
  {
    "name": "LifeX 2058 Longevity Income ETF",
    "symbol": "LFAU"
  },
  {
    "name": "LifeX 2059 Longevity Income ETF",
    "symbol": "LFAV"
  },
  {
    "name": "LifeX 2060 Longevity Income ETF",
    "symbol": "LFAW"
  },
  {
    "name": "LifeX 2061 Longevity Income ETF",
    "symbol": "LFAX"
  },
  {
    "name": "LifeX 2062 Longevity Income ETF",
    "symbol": "LFAZ"
  },
  {
    "name": "LifeX 2063 Longevity Income ETF",
    "symbol": "LFBB"
  },
  {
    "name": "LifeX 2064 Longevity Income ETF",
    "symbol": "LFBD"
  },
  {
    "name": "LifeX 2065 Longevity Income ETF",
    "symbol": "LFBE"
  },
  {
    "name": "LIFECORE BIOMEDICAL INC",
    "symbol": "LFCR"
  },
  {
    "name": "LifeX Durable Income ETF",
    "symbol": "LFDR"
  },
  {
    "name": "VanEck Long/Flat Trend ETF",
    "symbol": "LFEQ"
  },
  {
    "name": "YIELDMAX CRYPTO INDUSTRY & TECH PORTFOLIO OPTION INCOME ETF",
    "symbol": "LFGY"
  },
  {
    "name": "LifeMD Inc.",
    "symbol": "LFMD"
  },
  {
    "name": "LifeMD Inc.",
    "symbol": "LFMDP"
  },
  {
    "name": "F/m Emerald Life Sciences Innovation ETF",
    "symbol": "LFSC"
  },
  {
    "name": "LifeStance Health Group, Inc.",
    "symbol": "LFST"
  },
  {
    "name": "Lument Finance Trust, Inc.",
    "symbol": "LFT"
  },
  {
    "name": "Littelfuse",
    "symbol": "LFUS"
  },
  {
    "name": "Lifevantage",
    "symbol": "LFVN"
  },
  {
    "name": "Lifeward Ltd",
    "symbol": "LFWD"
  },
  {
    "name": "Linkage Global Inc.",
    "symbol": "LGCB"
  },
  {
    "name": "THEMES US CASH FLOW CHAMPIONS ETF",
    "symbol": "LGCF"
  },
  {
    "name": "Lucas GC",
    "symbol": "LGCL"
  },
  {
    "name": "Legacy Education Inc.",
    "symbol": "LGCY"
  },
  {
    "name": "INTECH S&P LARGE CAP DIVERSIFIED ALPHA ETF",
    "symbol": "LGDX"
  },
  {
    "name": "HCM Defender 500 Index ETF",
    "symbol": "LGH"
  },
  {
    "name": "Lion Group Holding Ltd.",
    "symbol": "LGHL"
  },
  {
    "name": "LION GROUP HOLDING LTD C/WTS 16/06/2025 (TO PUR ADS)",
    "symbol": "LGHLW"
  },
  {
    "name": "LANGAR GLOBAL HEALTHTECH ETF",
    "symbol": "LGHT"
  },
  {
    "name": "Lazard Global Total Return and Income Fund Inc",
    "symbol": "LGI"
  },
  {
    "name": "LGI Homes",
    "symbol": "LGIH"
  },
  {
    "name": "LGL Group Inc",
    "symbol": "LGL"
  },
  {
    "name": "LGL GROUP INC C/WTS 16/11/2025 (TO PUR COM)",
    "symbol": "LGL.WS"
  },
  {
    "name": "SPDR SSGA US Large Cap Low Volatility Index ETF",
    "symbol": "LGLV"
  },
  {
    "name": "Ligand Pharmaceuticals",
    "symbol": "LGND"
  },
  {
    "name": "Largo Resources Ltd",
    "symbol": "LGO"
  },
  {
    "name": "First Trust Long Duration Opportunities ETF",
    "symbol": "LGOV"
  },
  {
    "name": "LogProStyle Inc.",
    "symbol": "LGPS"
  },
  {
    "name": "ALPS Level Four Large Cap Growth Active ETF",
    "symbol": "LGRO"
  },
  {
    "name": "LOGILITY SUPPLY CHAIN SOLUTIONS INC",
    "symbol": "LGTY"
  },
  {
    "name": "Longview Acquisition Corp II",
    "symbol": "LGV"
  },
  {
    "name": "LAMF Global Ventures I Corp",
    "symbol": "LGVC"
  },
  {
    "name": "LAMF Global Ventures Corp. I",
    "symbol": "LGVCU"
  },
  {
    "name": "LAMF Global Ventures I Equity Warrant Exp 5th Nov 2026 Warrant",
    "symbol": "LGVCW"
  },
  {
    "name": "Longeveron Inc",
    "symbol": "LGVN"
  },
  {
    "name": "Labcorp Holdings Inc",
    "symbol": "LH"
  },
  {
    "name": "Linkhome Holdings Inc.",
    "symbol": "LHAI"
  },
  {
    "name": "Lianhe Sowell International Group Ltd",
    "symbol": "LHSW"
  },
  {
    "name": "L3Harris Technologies, Inc.",
    "symbol": "LHX"
  },
  {
    "name": "Li Auto",
    "symbol": "LI"
  },
  {
    "name": "LifeX 2048 Inflation Protected Longevity Income ETF",
    "symbol": "LIAB"
  },
  {
    "name": "LifeX 2049 Inflation Protected Longevity Income ETF",
    "symbol": "LIAC"
  },
  {
    "name": "LifeX 2050 Inflation Protected Longevity Income ETF",
    "symbol": "LIAE"
  },
  {
    "name": "LifeX 2051 Inflation-Protected Longevity Income ETF",
    "symbol": "LIAF"
  },
  {
    "name": "LifeX 2052 Inflation-Protected Longevity Income ETF",
    "symbol": "LIAG"
  },
  {
    "name": "LifeX 2053 Inflation-Protected Longevity Income ETF",
    "symbol": "LIAJ"
  },
  {
    "name": "LifeX 2054 Inflation-Protected Longevity Income ETF",
    "symbol": "LIAK"
  },
  {
    "name": "LifeX 2055 Inflation-Protected Longevity Income ETF",
    "symbol": "LIAM"
  },
  {
    "name": "LifeX 2056 Inflation-Protected Longevity Income ETF",
    "symbol": "LIAO"
  },
  {
    "name": "LifeX 2057 Inflation-Protected Longevity Income ETF",
    "symbol": "LIAP"
  },
  {
    "name": "LifeX 2058 Inflation-Protected Longevity Income ETF",
    "symbol": "LIAQ"
  },
  {
    "name": "LifeX 2059 Inflation-Protected Longevity Income ETF",
    "symbol": "LIAT"
  },
  {
    "name": "LifeX 2060 Inflation-Protected Longevity Income ETF",
    "symbol": "LIAU"
  },
  {
    "name": "LifeX 2061 Inflation-Protected Longevity Income ETF",
    "symbol": "LIAV"
  },
  {
    "name": "LifeX 2062 Inflation-Protected Longevity Income ETF",
    "symbol": "LIAW"
  },
  {
    "name": "LifeX 2063 Inflation-Protected Longevity Income ETF",
    "symbol": "LIAX"
  },
  {
    "name": "LifeX 2064 Inflation-Protected Longevity Income ETF",
    "symbol": "LIAY"
  },
  {
    "name": "LifeX 2065 Inflation-Protected Longevity Income ETF",
    "symbol": "LIBD"
  },
  {
    "name": "Liberty Resources Acquisition Corp",
    "symbol": "LIBY"
  },
  {
    "name": "Liberty Resources Acquisition Corp.",
    "symbol": "LIBYU"
  },
  {
    "name": "Liberty Resources Acquisition Corp. Warrant",
    "symbol": "LIBYW"
  },
  {
    "name": "Lichen China Ltd",
    "symbol": "LICN"
  },
  {
    "name": "AEye, Inc.",
    "symbol": "LIDR"
  },
  {
    "name": "AEye, Inc. Warrant",
    "symbol": "LIDRW"
  },
  {
    "name": "CHICAGO ATLANTIC BDC INC",
    "symbol": "LIEN"
  },
  {
    "name": "Life360 Inc",
    "symbol": "LIF"
  },
  {
    "name": "Lennox",
    "symbol": "LII"
  },
  {
    "name": "Liberty Latin America Ltd. Class A",
    "symbol": "LILA"
  },
  {
    "name": "Liberty Latin America Ltd. Class C",
    "symbol": "LILAK"
  },
  {
    "name": "Lilium N.V. WTS 2026/09/14 11.5C",
    "symbol": "LILMW"
  },
  {
    "name": "Themes Lithium & Battery Metal Miners ETF",
    "symbol": "LIMI"
  },
  {
    "name": "Liminatus Pharma LLC",
    "symbol": "LIMN"
  },
  {
    "name": "LIMINATUS PHARMA INC C/WTS 30/04/2030 (TO PUR COM)",
    "symbol": "LIMNW"
  },
  {
    "name": "Linde PLC",
    "symbol": "LIN"
  },
  {
    "name": "Lincoln Educational",
    "symbol": "LINC"
  },
  {
    "name": "Lindblad Expeditions",
    "symbol": "LIND"
  },
  {
    "name": "Lineage",
    "symbol": "LINE"
  },
  {
    "name": "INTERLINK ELECTRONICS",
    "symbol": "LINK"
  },
  {
    "name": "LIONSGATE STUDIOS CORP",
    "symbol": "LION"
  },
  {
    "name": "LiqTech",
    "symbol": "LIQT"
  },
  {
    "name": "Global X Lithium & Battery Tech ETF",
    "symbol": "LIT"
  },
  {
    "name": "LightInTheBox",
    "symbol": "LITB"
  },
  {
    "name": "Lumentum",
    "symbol": "LITE"
  },
  {
    "name": "Simplify Piper Sandler US Small-Cap PLUS Income ETF",
    "symbol": "LITL"
  },
  {
    "name": "Snow Lake Resources Ltd.",
    "symbol": "LITM"
  },
  {
    "name": "SPROTT LITHIUM MINERS ETF",
    "symbol": "LITP"
  },
  {
    "name": "Live Ventures",
    "symbol": "LIVE"
  },
  {
    "name": "LivaNova PLC",
    "symbol": "LIVN"
  },
  {
    "name": "Intelligent Livermore ETF",
    "symbol": "LIVR"
  },
  {
    "name": "Lixte Biotechnology Holdings Inc.",
    "symbol": "LIXT"
  },
  {
    "name": "Lixte Biotechnology Holdings Inc. Warrant",
    "symbol": "LIXTW"
  },
  {
    "name": "Innovator Premium Income 15 Buffer ETF - January",
    "symbol": "LJAN"
  },
  {
    "name": "Innovator Premium Income 15 Buffer ETF - July",
    "symbol": "LJUL"
  },
  {
    "name": "Lakeland",
    "symbol": "LKFN"
  },
  {
    "name": "FlexShares Credit-Scored US Long Corporate Bond Index Fund",
    "symbol": "LKOR"
  },
  {
    "name": "LKQ Corp",
    "symbol": "LKQ"
  },
  {
    "name": "Terran Orbital Corp",
    "symbol": "LLAP"
  },
  {
    "name": "Terran Orbital Corp Warrant",
    "symbol": "LLAP.WS"
  },
  {
    "name": "Global X Long-Term Treasury Ladder ETF",
    "symbol": "LLDR"
  },
  {
    "name": "Eli Lilly",
    "symbol": "LLY"
  },
  {
    "name": "LIBERTY MEDIA CORPORATION",
    "symbol": "LLYVA"
  },
  {
    "name": "LIBERTY MEDIA CORPORATION",
    "symbol": "LLYVK"
  },
  {
    "name": "Defiance Daily Target 2X Long LLY ETF",
    "symbol": "LLYX"
  },
  {
    "name": "LeMaitre Vascular",
    "symbol": "LMAT"
  },
  {
    "name": "Limbach Holdings Inc",
    "symbol": "LMB"
  },
  {
    "name": "Direxion Daily Crypto Industry Bull 2X Shares",
    "symbol": "LMBO"
  },
  {
    "name": "First Trust Low Duration Opportunities ETF",
    "symbol": "LMBS"
  },
  {
    "name": "LumiraDx Ltd WTS 2026/09/28 11.5C",
    "symbol": "LMDXW"
  },
  {
    "name": "LM Funding America",
    "symbol": "LMFA"
  },
  {
    "name": "Lemonade, Inc.",
    "symbol": "LMND"
  },
  {
    "name": "Lemonade Inc Warrant",
    "symbol": "LMND.WS"
  },
  {
    "name": "Limoneira",
    "symbol": "LMNR"
  },
  {
    "name": "Lockheed Martin",
    "symbol": "LMT"
  },
  {
    "name": "iShares Long-Term National Muni Bond ETF",
    "symbol": "LMUB"
  },
  {
    "name": "Lincoln National",
    "symbol": "LNC"
  },
  {
    "name": "LINCOLN NATIONAL CORP 9.00% DEP 1/1000TH INT NON CUM PREF D",
    "symbol": "LNC-D"
  },
  {
    "name": "Brasilagro - Cia Bras de Prop Agricolas",
    "symbol": "LND"
  },
  {
    "name": "Cheniere",
    "symbol": "LNG"
  },
  {
    "name": "LINKBANCORP, Inc.",
    "symbol": "LNKB"
  },
  {
    "name": "Linkers Industries limited",
    "symbol": "LNKS"
  },
  {
    "name": "Lindsay",
    "symbol": "LNN"
  },
  {
    "name": "LENSAR Inc",
    "symbol": "LNSR"
  },
  {
    "name": "Alliant",
    "symbol": "LNT"
  },
  {
    "name": "Lantheus",
    "symbol": "LNTH"
  },
  {
    "name": "Light & Wonder",
    "symbol": "LNW"
  },
  {
    "name": "LanzaTech Global",
    "symbol": "LNZA"
  },
  {
    "name": "LanzaTech Global Warrant",
    "symbol": "LNZAW"
  },
  {
    "name": "Longevity Acquisition Corp.",
    "symbol": "LOAC"
  },
  {
    "name": "Longevity Acquisition Corp Right",
    "symbol": "LOACR"
  },
  {
    "name": "Manhattan Bridge Capital",
    "symbol": "LOAN"
  },
  {
    "name": "Loar Holdings Inc",
    "symbol": "LOAR"
  },
  {
    "name": "Live Oak Bancshares",
    "symbol": "LOB"
  },
  {
    "name": "LOBO EV Technologies LTD.",
    "symbol": "LOBO"
  },
  {
    "name": "LifeLock",
    "symbol": "LOCK"
  },
  {
    "name": "Local Bounti",
    "symbol": "LOCL"
  },
  {
    "name": "El Pollo Loco",
    "symbol": "LOCO"
  },
  {
    "name": "INNOVATOR PREMIUM INCOME 15 BUFFER ETF - OCTOBER",
    "symbol": "LOCT"
  },
  {
    "name": "Comstock Mining",
    "symbol": "LODE"
  },
  {
    "name": "AAM SLC Low Duration Income ETF",
    "symbol": "LODI"
  },
  {
    "name": "Logitech International SA",
    "symbol": "LOGI"
  },
  {
    "name": "Alpha Brands Consumption Leaders ETF",
    "symbol": "LOGO"
  },
  {
    "name": "LOHA CO. LTD",
    "symbol": "LOHA"
  },
  {
    "name": "Live Oak Acquisition Corp II Warrant",
    "symbol": "LOKB.WS"
  },
  {
    "name": "Live Oak Acquisition Corp V",
    "symbol": "LOKV"
  },
  {
    "name": "Live Oak Acquisition Corp V",
    "symbol": "LOKVU"
  },
  {
    "name": "LIVE OAK ACQUISITION CORP V C/WTS 20/02/2030 (TO PUR COM)",
    "symbol": "LOKVW"
  },
  {
    "name": "Loma Negra Compania Industrial Argentina S.A.",
    "symbol": "LOMA"
  },
  {
    "name": "PIMCO Senior Loan Active Exchange-Traded Fund",
    "symbol": "LONZ"
  },
  {
    "name": "Loop Industries Inc",
    "symbol": "LOOP"
  },
  {
    "name": "Grand Canyon Education",
    "symbol": "LOPE"
  },
  {
    "name": "Gabelli Love Our Planet & People ETF",
    "symbol": "LOPP"
  },
  {
    "name": "Lotus Technology",
    "symbol": "LOT"
  },
  {
    "name": "LOTUS TECHNOLOGY INC C/WTS 21/02/2029 (TO PUR COM)",
    "symbol": "LOTWW"
  },
  {
    "name": "Innovator Deepwater Frontier Tech ETF",
    "symbol": "LOUP"
  },
  {
    "name": "Lovesac Co.",
    "symbol": "LOVE"
  },
  {
    "name": "Lowe's",
    "symbol": "LOW"
  },
  {
    "name": "AB US LOW VOLATILITY EQUITY ETF",
    "symbol": "LOWV"
  },
  {
    "name": "Logistic Properties",
    "symbol": "LPA"
  },
  {
    "name": "Launch One Acquisition Corp",
    "symbol": "LPAA"
  },
  {
    "name": "LAUNCH ONE ACQUISITION CORP UNIT (1 CL A ORD SHS & 1/2 RED WT)",
    "symbol": "LPAAU"
  },
  {
    "name": "LAUNCH ONE ACQUISITION CORP C/ WTS 13/06/2031 (TO PUR ORD)",
    "symbol": "LPAAW"
  },
  {
    "name": "Launch One Acquisition Corp.",
    "symbol": "LPAUU"
  },
  {
    "name": "LAUNCH TWO ACQUISITION CORP",
    "symbol": "LPBB"
  },
  {
    "name": "LAUNCH TWO ACQUISITION CORP UNITS(1 CL A ORD SHS & 1/2 WT)",
    "symbol": "LPBBU"
  },
  {
    "name": "LAUNCH TWO ACQUISITION CORP C/WTS 09/10/2029 (TO PUR COM)",
    "symbol": "LPBBW"
  },
  {
    "name": "Lipocine",
    "symbol": "LPCN"
  },
  {
    "name": "Dorian LPG",
    "symbol": "LPG"
  },
  {
    "name": "LG Display",
    "symbol": "LPL"
  },
  {
    "name": "LPL Financial Holdings Inc",
    "symbol": "LPLA"
  },
  {
    "name": "LONG POND REAL ESTATE SELECT ETF",
    "symbol": "LPRE"
  },
  {
    "name": "Open Lending Corporation",
    "symbol": "LPRO"
  },
  {
    "name": "LivePerson",
    "symbol": "LPSN"
  },
  {
    "name": "LightPath",
    "symbol": "LPTH"
  },
  {
    "name": "Leap Therapeutics Inc",
    "symbol": "LPTX"
  },
  {
    "name": "Louisiana-Pacific",
    "symbol": "LPX"
  },
  {
    "name": "LG QRAFT AI-POWERED U.S. LARGE CAP CORE ETF",
    "symbol": "LQAI"
  },
  {
    "name": "iShares iBoxx $ Investment Grade Corporate Bond ETF",
    "symbol": "LQD"
  },
  {
    "name": "Liquidia Technologies Inc",
    "symbol": "LQDA"
  },
  {
    "name": "iShares BBB Rated Corporate Bond ETF",
    "symbol": "LQDB"
  },
  {
    "name": "iShares Interest Rate Hedged Corporate Bond ETF",
    "symbol": "LQDH"
  },
  {
    "name": "iShares Inflation Hedged Corporate Bond ETF",
    "symbol": "LQDI"
  },
  {
    "name": "Liquidity Service",
    "symbol": "LQDT"
  },
  {
    "name": "iShares Investment Grade Corporate Bond Buywrite Strategy ETF",
    "symbol": "LQDW"
  },
  {
    "name": "SPDR MarketAxess Investment Grade 400 Corporate Bond ETF",
    "symbol": "LQIG"
  },
  {
    "name": "PEO AlphaQuest Thematic PE ETF",
    "symbol": "LQPE"
  },
  {
    "name": "FT Vest Investment Grade & Target Income ETF",
    "symbol": "LQTI"
  },
  {
    "name": "Lam Research",
    "symbol": "LRCX"
  },
  {
    "name": "Lead Real Estate Co., Ltd.",
    "symbol": "LRE"
  },
  {
    "name": "AB US Large Cap Strategic Equities ETF",
    "symbol": "LRGC"
  },
  {
    "name": "ClearBridge Large Cap Growth ESG ETF",
    "symbol": "LRGE"
  },
  {
    "name": "iShares U.S. Equity Factor ETF",
    "symbol": "LRGF"
  },
  {
    "name": "Macquarie Focused Large Growth ETF",
    "symbol": "LRGG"
  },
  {
    "name": "La Rosa Holdings Corp",
    "symbol": "LRHC"
  },
  {
    "name": "Larimar Therapeutics, Inc.",
    "symbol": "LRMR"
  },
  {
    "name": "Stride",
    "symbol": "LRN"
  },
  {
    "name": "NYLI U.S. Large Cap R&D Leaders ETF",
    "symbol": "LRND"
  },
  {
    "name": "TrueShares Technology, AI & Deep Learning ETF",
    "symbol": "LRNZ"
  },
  {
    "name": "Lirum Therapeutics, Inc.",
    "symbol": "LRTX"
  },
  {
    "name": "LeaderShares AlphaFactor US Core Equity ETF",
    "symbol": "LSAF"
  },
  {
    "name": "LESAKA TECHNOLOGIES INC",
    "symbol": "LSAK"
  },
  {
    "name": "LeaderShares AlphaFactor Tactical Focused ETF",
    "symbol": "LSAT"
  },
  {
    "name": "LakeShore Biopharma Co., Ltd.",
    "symbol": "LSB"
  },
  {
    "name": "Lake Shore",
    "symbol": "LSBK"
  },
  {
    "name": "LAKESHORE BIOPHARMA CO LTD C/WTS 15/03/2028 (TO PUR ORD)",
    "symbol": "LSBPW"
  },
  {
    "name": "Lattice Semiconductor",
    "symbol": "LSCC"
  },
  {
    "name": "Leishen Energy Holding Co., Ltd.",
    "symbol": "LSE"
  },
  {
    "name": "Landsea Homes Corporation Warrant",
    "symbol": "LSEAW"
  },
  {
    "name": "Harbor Long-Short Equity ETF",
    "symbol": "LSEQ"
  },
  {
    "name": "Laird Superfood, Inc.",
    "symbol": "LSF"
  },
  {
    "name": "Natixis Loomis Sayles Focused Growth ETF",
    "symbol": "LSGR"
  },
  {
    "name": "Lakeside Holding Limited",
    "symbol": "LSH"
  },
  {
    "name": "Lightspeed POS Inc",
    "symbol": "LSPD"
  },
  {
    "name": "LEUTHOLD SELECT INDUSTRIES ETF",
    "symbol": "LST"
  },
  {
    "name": "LISATA THERAPEUTICS INC",
    "symbol": "LSTA"
  },
  {
    "name": "Landstar",
    "symbol": "LSTR"
  },
  {
    "name": "LSV DISCIPLINED VALUE ETF",
    "symbol": "LSVD"
  },
  {
    "name": "Liberty Media Series A",
    "symbol": "LSXMA"
  },
  {
    "name": "Liberty Media Series B",
    "symbol": "LSXMB"
  },
  {
    "name": "Liberty Media Series C",
    "symbol": "LSXMK"
  },
  {
    "name": "Lightbridge",
    "symbol": "LTBR"
  },
  {
    "name": "LTC Properties",
    "symbol": "LTC"
  },
  {
    "name": "Life Time Group Holdings, Inc.",
    "symbol": "LTH"
  },
  {
    "name": "Livent Corp.",
    "symbol": "LTHM"
  },
  {
    "name": "PROSHARES ULTRA COMMUNICATION SERVICES",
    "symbol": "LTL"
  },
  {
    "name": "LATAM Airlines Group SA",
    "symbol": "LTM"
  },
  {
    "name": "PIMCO 15+ Year U.S. TIPS Index Exchange-Traded Fund",
    "symbol": "LTPZ"
  },
  {
    "name": "Lantern Pharma Inc.",
    "symbol": "LTRN"
  },
  {
    "name": "Lantronix",
    "symbol": "LTRX"
  },
  {
    "name": "LOTTERY COM INC C/WTS (TO PUR COM) 15/10/2026",
    "symbol": "LTRYW"
  },
  {
    "name": "FT Vest 20+ Year Treasury & Target Income ETF",
    "symbol": "LTTI"
  },
  {
    "name": "Lufax",
    "symbol": "LU"
  },
  {
    "name": "LUCID DIAGNOSTICS INC.",
    "symbol": "LUCD"
  },
  {
    "name": "Lucky Strike Entertainment Corporation",
    "symbol": "LUCK"
  },
  {
    "name": "Innovative Eyewear, Inc.",
    "symbol": "LUCY"
  },
  {
    "name": "Innovative Eyewear Series A Equity Warrants Exp 31st Dec 2023 Warrant",
    "symbol": "LUCYW"
  },
  {
    "name": "Luda Technology Group",
    "symbol": "LUD"
  },
  {
    "name": "Lululemon Athletica",
    "symbol": "LULU"
  },
  {
    "name": "Lumen Technologies",
    "symbol": "LUMN"
  },
  {
    "name": "Pulmonx Corp",
    "symbol": "LUNG"
  },
  {
    "name": "Intuitive Machines",
    "symbol": "LUNR"
  },
  {
    "name": "INTUITIVE MACHINES INC C/WTS 13/02/2028(TO PUR COM)",
    "symbol": "LUNRW"
  },
  {
    "name": "Southwest Airlines",
    "symbol": "LUV"
  },
  {
    "name": "TEMA LUXURY ETF",
    "symbol": "LUX"
  },
  {
    "name": "Luxexperience BV",
    "symbol": "LUXE"
  },
  {
    "name": "JPMorgan Fundamental Data Science Large Value ETF",
    "symbol": "LVDS"
  },
  {
    "name": "Franklin U.S. Low Volatility High Dividend Index ETF",
    "symbol": "LVHD"
  },
  {
    "name": "Franklin International Low Volatility High Dividend Index ETF",
    "symbol": "LVHI"
  },
  {
    "name": "Lulu's Fashion Lounge Holdings, Inc",
    "symbol": "LVLU"
  },
  {
    "name": "LiveOne Inc",
    "symbol": "LVO"
  },
  {
    "name": "Lavoro Limited",
    "symbol": "LVRO"
  },
  {
    "name": "Lavoro Limited C/WTS 27/02/2028 (TO PUR ORD)",
    "symbol": "LVROW"
  },
  {
    "name": "Las Vegas Sands",
    "symbol": "LVS"
  },
  {
    "name": "LAVA Therapeutics N.V.",
    "symbol": "LVTX"
  },
  {
    "name": "LiveWire",
    "symbol": "LVWR"
  },
  {
    "name": "LiveWire Warrant",
    "symbol": "LVWR.WS"
  },
  {
    "name": "Lamb Weston Holdings, Inc.",
    "symbol": "LW"
  },
  {
    "name": "Locust Walk Acquisition Corp.",
    "symbol": "LWACU"
  },
  {
    "name": "Lifeway",
    "symbol": "LWAY"
  },
  {
    "name": "Lightwave Logic, Inc.",
    "symbol": "LWLG"
  },
  {
    "name": "LexinFintech Holdings Ltd.",
    "symbol": "LX"
  },
  {
    "name": "Lixiang Education Holding",
    "symbol": "LXEH"
  },
  {
    "name": "Lexeo Therapeutics",
    "symbol": "LXEO"
  },
  {
    "name": "Luxfer Holdings PLC",
    "symbol": "LXFR"
  },
  {
    "name": "LXP Industrial Trust",
    "symbol": "LXP"
  },
  {
    "name": "Lexicon Pharmaceuticals",
    "symbol": "LXRX"
  },
  {
    "name": "LSB Industries Inc",
    "symbol": "LXU"
  },
  {
    "name": "LyondellBasell Industries NV",
    "symbol": "LYB"
  },
  {
    "name": "Lyell Immunopharma, Inc.",
    "symbol": "LYEL"
  },
  {
    "name": "Lyft, Inc.",
    "symbol": "LYFT"
  },
  {
    "name": "Lloyds Banking Group PLC",
    "symbol": "LYG"
  },
  {
    "name": "Cambria Large Cap Shareholder Yield ETF",
    "symbol": "LYLD"
  },
  {
    "name": "Lyra Therapeutics",
    "symbol": "LYRA"
  },
  {
    "name": "LSI Industries Inc",
    "symbol": "LYTS"
  },
  {
    "name": "Live Nation Entertainment",
    "symbol": "LYV"
  },
  {
    "name": "LegalZoom.com, Inc",
    "symbol": "LZ"
  },
  {
    "name": "La-Z-Boy",
    "symbol": "LZB"
  },
  {
    "name": "Lifezone Holdings Ltd",
    "symbol": "LZM"
  },
  {
    "name": "LIFEZONE METALS LIMITED C/WTS 07/05/2028(TO PUR COM)",
    "symbol": "LZM.WS"
  },
  {
    "name": "LZ Technology Holdings Limited",
    "symbol": "LZMH"
  },
  {
    "name": "Macy's",
    "symbol": "M"
  },
  {
    "name": "MasterCard",
    "symbol": "MA"
  },
  {
    "name": "Mid-America Apartment Communities",
    "symbol": "MAA"
  },
  {
    "name": "Maase Inc.",
    "symbol": "MAAS"
  },
  {
    "name": "Macerich",
    "symbol": "MAC"
  },
  {
    "name": "Moringa Acquisition Corp",
    "symbol": "MACAU"
  },
  {
    "name": "MELAR ACQUISITION CORP. I",
    "symbol": "MACI"
  },
  {
    "name": "Melar Acquisition Corp. I",
    "symbol": "MACIU"
  },
  {
    "name": "MELAR ACQUISITION CORP. I",
    "symbol": "MACIW"
  },
  {
    "name": "Merrimack Pharmaceuticals",
    "symbol": "MACK"
  },
  {
    "name": "iShares U.S. Manufacturing ETF",
    "symbol": "MADE"
  },
  {
    "name": "MAG Silver",
    "symbol": "MAG"
  },
  {
    "name": "Point Bridge America First ETF",
    "symbol": "MAGA"
  },
  {
    "name": "MADISON AGGREGATE BOND ETF",
    "symbol": "MAGG"
  },
  {
    "name": "Magnitude International Ltd",
    "symbol": "MAGH"
  },
  {
    "name": "MAGNERA",
    "symbol": "MAGN"
  },
  {
    "name": "ROUNDHILL DAILY INVERSE MAGNIFICENT SEVEN ETF",
    "symbol": "MAGQ"
  },
  {
    "name": "Roundhill Magnificent Seven ETF",
    "symbol": "MAGS"
  },
  {
    "name": "ROUNDHILL DAILY 2X LONG MAGNIFICENT SEVEN ETF",
    "symbol": "MAGX"
  },
  {
    "name": "Roundhill Magnificent Seven Covered Call ETF",
    "symbol": "MAGY"
  },
  {
    "name": "MAIA Biotechnology Inc.",
    "symbol": "MAIA"
  },
  {
    "name": "Main Street Capital",
    "symbol": "MAIN"
  },
  {
    "name": "ProShares S&P Kensho Smart Factories ETF",
    "symbol": "MAKX"
  },
  {
    "name": "Mama's Creations Inc.",
    "symbol": "MAMA"
  },
  {
    "name": "Monarch Ambassador Income ETF",
    "symbol": "MAMB"
  },
  {
    "name": "MaxsMaking",
    "symbol": "MAMK"
  },
  {
    "name": "Massimo Group",
    "symbol": "MAMO"
  },
  {
    "name": "ManpowerGroup",
    "symbol": "MAN"
  },
  {
    "name": "Manhattan Associates",
    "symbol": "MANH"
  },
  {
    "name": "Manchester United PLC",
    "symbol": "MANU"
  },
  {
    "name": "Harbor Multi Asset Explorers ETF",
    "symbol": "MAPP"
  },
  {
    "name": "WM Technology, Inc.",
    "symbol": "MAPS"
  },
  {
    "name": "WM Technology, Inc. Warrant",
    "symbol": "MAPSW"
  },
  {
    "name": "Marriott",
    "symbol": "MAR"
  },
  {
    "name": "MARA Holdings",
    "symbol": "MARA"
  },
  {
    "name": "First Trust Merger Arbitrage ETF",
    "symbol": "MARB"
  },
  {
    "name": "FT Vest U.S. Equity Max Buffer ETF - March",
    "symbol": "MARM"
  },
  {
    "name": "YieldMax MARA Option Income Strategy ETF",
    "symbol": "MARO"
  },
  {
    "name": "Marine",
    "symbol": "MARPS"
  },
  {
    "name": "ALLIANZIM U.S. LARGE CAP BUFFER10 MAR ETF",
    "symbol": "MART"
  },
  {
    "name": "ALLIANZIM U.S. EQUITY BUFFER15 UNCAPPED MAR ETF",
    "symbol": "MARU"
  },
  {
    "name": "ALLIANZIM U.S. LARGE CAP BUFFER20 MAR ETF",
    "symbol": "MARW"
  },
  {
    "name": "Mars Acquisition Corp",
    "symbol": "MARXR"
  },
  {
    "name": "TrueShares Structured Outcome (March) ETF",
    "symbol": "MARZ"
  },
  {
    "name": "Masco",
    "symbol": "MAS"
  },
  {
    "name": "Masimo",
    "symbol": "MASI"
  },
  {
    "name": "3 E Network Technology Group Limited",
    "symbol": "MASK"
  },
  {
    "name": "908 Devices Inc.",
    "symbol": "MASS"
  },
  {
    "name": "Mattel",
    "symbol": "MAT"
  },
  {
    "name": "Metalpha Technology Holding Limited",
    "symbol": "MATH"
  },
  {
    "name": "Mativ Holdings, Inc.",
    "symbol": "MATV"
  },
  {
    "name": "Matthews",
    "symbol": "MATW"
  },
  {
    "name": "Matson",
    "symbol": "MATX"
  },
  {
    "name": "Pioneer Municipal High Income Advantage Trust",
    "symbol": "MAV"
  },
  {
    "name": "MATRIX ADVISORS VALUE ETF",
    "symbol": "MAVF"
  },
  {
    "name": "MediaAlpha, Inc.",
    "symbol": "MAX"
  },
  {
    "name": "Simplify Bitcoin Strategy PLUS Income ETF",
    "symbol": "MAXI"
  },
  {
    "name": "iShares Large Cap Max Buffer Jun ETF",
    "symbol": "MAXJ"
  },
  {
    "name": "Maxeon Solar Technologies Ltd",
    "symbol": "MAXN"
  },
  {
    "name": "MAYWOOD ACQUISITION CORP",
    "symbol": "MAYA"
  },
  {
    "name": "MAYWOOD ACQUISITION CORP COM USD0.0001 CL A (SUB/RIGHST)",
    "symbol": "MAYAR"
  },
  {
    "name": "Maywood Acquisition Corp.",
    "symbol": "MAYAU"
  },
  {
    "name": "FT Vest US Equity Max Buffer ETF - May",
    "symbol": "MAYM"
  },
  {
    "name": "PGIM S&P 500 Buffer 12 ETF - May",
    "symbol": "MAYP"
  },
  {
    "name": "J. W. Mays",
    "symbol": "MAYS"
  },
  {
    "name": "ALLIANZIM U.S. LARGE CAP BUFFER10 MAY ETF",
    "symbol": "MAYT"
  },
  {
    "name": "AllianzIM U.S. Equity Buffer15 Uncapped May ETF",
    "symbol": "MAYU"
  },
  {
    "name": "AllianzIM U.S. Large Cap Buffer20 May ETF",
    "symbol": "MAYW"
  },
  {
    "name": "TrueShares Structured Outcome (May) ETF",
    "symbol": "MAYZ"
  },
  {
    "name": "Maze Therapeutics",
    "symbol": "MAZE"
  },
  {
    "name": "MasterBeef Group",
    "symbol": "MB"
  },
  {
    "name": "M3-Brigade Acquisition V Corp",
    "symbol": "MBAV"
  },
  {
    "name": "M3-Brigade Acquisition V Corp.",
    "symbol": "MBAV.U"
  },
  {
    "name": "M3-Brigade Acquisition V Corp.",
    "symbol": "MBAVU"
  },
  {
    "name": "M3-BRIGADE ACQUISITION V CORP C/WTS (TO PUR COM)",
    "symbol": "MBAVW"
  },
  {
    "name": "iShares MBS ETF",
    "symbol": "MBB"
  },
  {
    "name": "VanEck Moodys Analytics BBB Corporate Bond ETF",
    "symbol": "MBBB"
  },
  {
    "name": "Marathon Bancorp Inc.",
    "symbol": "MBBC"
  },
  {
    "name": "MasterBrand, Inc.",
    "symbol": "MBC"
  },
  {
    "name": "Monarch Blue Chips Core Index ETF",
    "symbol": "MBCC"
  },
  {
    "name": "Middlefield Banc",
    "symbol": "MBCN"
  },
  {
    "name": "MBIA Inc",
    "symbol": "MBI"
  },
  {
    "name": "Merchants Bancorp",
    "symbol": "MBIN"
  },
  {
    "name": "Merchants Bancorp",
    "symbol": "MBINL"
  },
  {
    "name": "MERCHANTS BANCORP 8.25% DEP SHS REPSTG 1/40TH PERP PFD D",
    "symbol": "MBINM"
  },
  {
    "name": "Merchants Bancorp",
    "symbol": "MBINN"
  },
  {
    "name": "Merchants Bancorp",
    "symbol": "MBINO"
  },
  {
    "name": "Merchants Bancorp",
    "symbol": "MBINP"
  },
  {
    "name": "Mustang Bio, Inc",
    "symbol": "MBIO"
  },
  {
    "name": "Mobileye Global Inc.",
    "symbol": "MBLY"
  },
  {
    "name": "SPDR Nuveen Municipal Bond ETF",
    "symbol": "MBND"
  },
  {
    "name": "SPDR Nuveen Municipal Bond ESG ETF",
    "symbol": "MBNE"
  },
  {
    "name": "MEDALLION BK UTAH NON-CUMULATIVE PERPETUAL PFD SER G",
    "symbol": "MBNKO"
  },
  {
    "name": "Microbot Medical Inc",
    "symbol": "MBOT"
  },
  {
    "name": "Freedom Day Dividend ETF",
    "symbol": "MBOX"
  },
  {
    "name": "Moleculin Biotech",
    "symbol": "MBRX"
  },
  {
    "name": "ANGEL OAK MORTGAGE-BACKED SECURITIES ETF",
    "symbol": "MBS"
  },
  {
    "name": "FlexShares Disciplined Duration MBS Index Fund",
    "symbol": "MBSD"
  },
  {
    "name": "REGAN FLOATING RATE MBS ETF",
    "symbol": "MBSF"
  },
  {
    "name": "REGAN FIXED RATE MBS ETF",
    "symbol": "MBSX"
  },
  {
    "name": "Nocturne Acquisition Corp",
    "symbol": "MBTC"
  },
  {
    "name": "Malibu Boats",
    "symbol": "MBUU"
  },
  {
    "name": "Mercantile Bank",
    "symbol": "MBWM"
  },
  {
    "name": "MBX Biosciences",
    "symbol": "MBX"
  },
  {
    "name": "Moelis",
    "symbol": "MC"
  },
  {
    "name": "Mountain & I Acquisition Co Corp",
    "symbol": "MCAA"
  },
  {
    "name": "Mountain & I Acquisition Co Corp",
    "symbol": "MCAAU"
  },
  {
    "name": "Mountain & I Acquisition Co Corp Warrant",
    "symbol": "MCAAW"
  },
  {
    "name": "Mountain Crest Acquisition Corp",
    "symbol": "MCACR"
  },
  {
    "name": "Mountain Crest Acquisition",
    "symbol": "MCACU"
  },
  {
    "name": "Mountain Crest Acquisition Warrant",
    "symbol": "MCACW"
  },
  {
    "name": "Mountain Crest Acquisition Corp. II Rights",
    "symbol": "MCADR"
  },
  {
    "name": "Mountain Crest Acquisition Corp IV",
    "symbol": "MCAF"
  },
  {
    "name": "Mountain Crest Acquisition IV Corp, Warrant",
    "symbol": "MCAFR"
  },
  {
    "name": "Metropolitan Bank Holding Corp.",
    "symbol": "MCB"
  },
  {
    "name": "MetroCity Bankshares Inc",
    "symbol": "MCBS"
  },
  {
    "name": "McDonald's",
    "symbol": "MCD"
  },
  {
    "name": "JPMorgan Fundamental Data Science Mid Core ETF",
    "symbol": "MCDS"
  },
  {
    "name": "MasterCraft Boat",
    "symbol": "MCFT"
  },
  {
    "name": "MATTHEWS CHINA ACTIVE ETF",
    "symbol": "MCH"
  },
  {
    "name": "iShares MSCI China ETF",
    "symbol": "MCHI"
  },
  {
    "name": "Microchip Technology",
    "symbol": "MCHP"
  },
  {
    "name": "MICROCHIP TECHNOLOGY DEP SHS REPSTG 1/20TH PFD CONV SER A",
    "symbol": "MCHPP"
  },
  {
    "name": "MATTHEWS CHINA DISCOVERY ACTIVE ETF",
    "symbol": "MCHS"
  },
  {
    "name": "Marchex",
    "symbol": "MCHX"
  },
  {
    "name": "Babson Capital Corporate Investors",
    "symbol": "MCI"
  },
  {
    "name": "McKesson",
    "symbol": "MCK"
  },
  {
    "name": "Madison Covered Call and Equity Strategy Fund",
    "symbol": "MCN"
  },
  {
    "name": "Moody's",
    "symbol": "MCO"
  },
  {
    "name": "MFS Charter Income",
    "symbol": "MCR"
  },
  {
    "name": "Seres Therapeutics",
    "symbol": "MCRB"
  },
  {
    "name": "Monarch Casino & Resort",
    "symbol": "MCRI"
  },
  {
    "name": "Micropolis Holding Company",
    "symbol": "MCRP"
  },
  {
    "name": "Marcus",
    "symbol": "MCS"
  },
  {
    "name": "Martin Currie Sustainable International Equity ETF",
    "symbol": "MCSE"
  },
  {
    "name": "CTRL Group Ltd",
    "symbol": "MCTR"
  },
  {
    "name": "Mill City Ventures III, Ltd.",
    "symbol": "MCVT"
  },
  {
    "name": "Mister Car Wash, Inc.",
    "symbol": "MCW"
  },
  {
    "name": "Mercury General",
    "symbol": "MCY"
  },
  {
    "name": "Pediatrix Medical",
    "symbol": "MD"
  },
  {
    "name": "Spectral AI Inc.",
    "symbol": "MDAI"
  },
  {
    "name": "SPECTRAL AI INC C/WTS (TO PUR COM)",
    "symbol": "MDAIW"
  },
  {
    "name": "MongoDB Inc.",
    "symbol": "MDB"
  },
  {
    "name": "MDB Capital Holdings LLC-A",
    "symbol": "MDBH"
  },
  {
    "name": "VictoryShares THB Mid Cap ESG ETF",
    "symbol": "MDCP"
  },
  {
    "name": "Medicus Pharma Ltd.",
    "symbol": "MDCX"
  },
  {
    "name": "MEDICUS PHARMA LTD C/WTS (TO PUR COM)",
    "symbol": "MDCXW"
  },
  {
    "name": "First Trust Indxx Medical Devices ETF",
    "symbol": "MDEV"
  },
  {
    "name": "Madrigal Pharmaceuticals",
    "symbol": "MDGL"
  },
  {
    "name": "Mediaco Holding Inc.",
    "symbol": "MDIA"
  },
  {
    "name": "First Trust Multi-Asset Diversified Income Index Fund",
    "symbol": "MDIV"
  },
  {
    "name": "Medallia, Inc.",
    "symbol": "MDLA"
  },
  {
    "name": "MORGAN DEMPSEY LARGE CAP VALUE ETF",
    "symbol": "MDLV"
  },
  {
    "name": "Mondelez",
    "symbol": "MDLZ"
  },
  {
    "name": "Monarch Dividend Plus Index ETF",
    "symbol": "MDPL"
  },
  {
    "name": "Medalist Diversified REIT, Inc.",
    "symbol": "MDRR"
  },
  {
    "name": "Westwood Salient Enhanced Midstream Income ETF",
    "symbol": "MDST"
  },
  {
    "name": "Medtronic PLC",
    "symbol": "MDT"
  },
  {
    "name": "MDU Resources",
    "symbol": "MDU"
  },
  {
    "name": "Modiv Inc.",
    "symbol": "MDV"
  },
  {
    "name": "MediWound",
    "symbol": "MDWD"
  },
  {
    "name": "MiMedx Group, Inc.",
    "symbol": "MDXG"
  },
  {
    "name": "MDxHealth, Inc.",
    "symbol": "MDXH"
  },
  {
    "name": "SPDR S&P MidCap 400 ETF Trust",
    "symbol": "MDY"
  },
  {
    "name": "SPDR S&P 400 Mid Cap Growth ETF",
    "symbol": "MDYG"
  },
  {
    "name": "SPDR S&P 400 Mid Cap Value ETF",
    "symbol": "MDYV"
  },
  {
    "name": "iShares Short Maturity Municipal Bond Active ETF",
    "symbol": "MEAR"
  },
  {
    "name": "Mayville Engineering Company Inc.",
    "symbol": "MEC"
  },
  {
    "name": "Medifast",
    "symbol": "MED"
  },
  {
    "name": "HARBOR HEALTH CARE ETF",
    "symbol": "MEDI"
  },
  {
    "name": "Medpace",
    "symbol": "MEDP"
  },
  {
    "name": "HORIZON KINETICS MEDICAL ETF",
    "symbol": "MEDX"
  },
  {
    "name": "Montrose Environmental Group",
    "symbol": "MEG"
  },
  {
    "name": "MainStay CBRE Global Infrastructure Megatrends Fund",
    "symbol": "MEGI"
  },
  {
    "name": "Magic Empire Global Ltd",
    "symbol": "MEGL"
  },
  {
    "name": "Methode Electronics",
    "symbol": "MEI"
  },
  {
    "name": "MEI Pharma",
    "symbol": "MEIP"
  },
  {
    "name": "MercadoLibre",
    "symbol": "MELI"
  },
  {
    "name": "Matthews Emerging Markets Equity Active ETF",
    "symbol": "MEM"
  },
  {
    "name": "MATTHEWS EMERGING MARKETS DISCOVERY ACTIVE ETF",
    "symbol": "MEMS"
  },
  {
    "name": "Matthews Emerging Markets EX China Active Etf",
    "symbol": "MEMX"
  },
  {
    "name": "Jyong Biotech",
    "symbol": "MENS"
  },
  {
    "name": "Methanex",
    "symbol": "MEOH"
  },
  {
    "name": "Midcoast Energy Partners LP",
    "symbol": "MEP"
  },
  {
    "name": "Mercer",
    "symbol": "MERC"
  },
  {
    "name": "Mesa Air Group, Inc.",
    "symbol": "MESA"
  },
  {
    "name": "Mesoblast",
    "symbol": "MESO"
  },
  {
    "name": "MetLife",
    "symbol": "MET"
  },
  {
    "name": "Meta Platforms, Inc.",
    "symbol": "META"
  },
  {
    "name": "Ramaco Resources Inc.",
    "symbol": "METC"
  },
  {
    "name": "Ramaco Resources, Inc.",
    "symbol": "METCB"
  },
  {
    "name": "Ramaco Resources Inc Senior Notes",
    "symbol": "METCI"
  },
  {
    "name": "Ramaco Resources Inc.",
    "symbol": "METCL"
  },
  {
    "name": "RAMACO RESOURCES INC 8.375% SENIR FXD NT DUE 30/11/2029 USD25",
    "symbol": "METCZ"
  },
  {
    "name": "Direxion Daily META Bear 1X Shares",
    "symbol": "METD"
  },
  {
    "name": "Direxion Daily Meta Bull 2x Shares",
    "symbol": "METU"
  },
  {
    "name": "Roundhill Ball Metaverse ETF",
    "symbol": "METV"
  },
  {
    "name": "Roundhill META WeeklyPay ETF",
    "symbol": "METW"
  },
  {
    "name": "METEN HOLDING GROUP LTD C/WTS 31/03/2025(TO PUR COM)",
    "symbol": "METXW"
  },
  {
    "name": "Direxion Daily MSCI Mexico Bull 3X Shares",
    "symbol": "MEXX"
  },
  {
    "name": "MFA Financial Inc",
    "symbol": "MFA"
  },
  {
    "name": "MFA FINANCIAL INC 6.50% SER C FIX TO FLOAT CUM PFD USD25",
    "symbol": "MFA-C"
  },
  {
    "name": "MFA FINANCIAL INC 8.875% NTS 15/02/29 USD25",
    "symbol": "MFAN"
  },
  {
    "name": "MFA FINANCIAL INC 9.000% NTS DUE 15/08/29",
    "symbol": "MFAO"
  },
  {
    "name": "General Enterprise Ventures",
    "symbol": "MFB"
  },
  {
    "name": "Manulife",
    "symbol": "MFC"
  },
  {
    "name": "PIMCO RAFI Dynamic Multi-Factor International Equity ETF",
    "symbol": "MFDX"
  },
  {
    "name": "PIMCO RAFI Dynamic Multi-Factor Emerging Markets Equity ETF",
    "symbol": "MFEM"
  },
  {
    "name": "Mizuho",
    "symbol": "MFG"
  },
  {
    "name": "Mercurity Fintech Holding Inc",
    "symbol": "MFH"
  },
  {
    "name": "mF International Ltd",
    "symbol": "MFI"
  },
  {
    "name": "MidCap Financial Investment Corp",
    "symbol": "MFIC"
  },
  {
    "name": "MIDCAP FINANCIAL INVESTMENT CORP 8% NTS 15/12/28 USD1000",
    "symbol": "MFICL"
  },
  {
    "name": "Medallion",
    "symbol": "MFIN"
  },
  {
    "name": "First Trust Flexible Municipal High Income ETF",
    "symbol": "MFLX"
  },
  {
    "name": "MFS Municipal Income Trust",
    "symbol": "MFM"
  },
  {
    "name": "MFS Active Core Plus Bond Etf",
    "symbol": "MFSB"
  },
  {
    "name": "MFS Active Growth ETF",
    "symbol": "MFSG"
  },
  {
    "name": "MFS Active International Etf",
    "symbol": "MFSI"
  },
  {
    "name": "MFS Active Intermediate Muni Bond Etf",
    "symbol": "MFSM"
  },
  {
    "name": "MFS Active Value Etf",
    "symbol": "MFSV"
  },
  {
    "name": "Mindful Conservative ETF",
    "symbol": "MFUL"
  },
  {
    "name": "PIMCO RAFI Dynamic Multi-Factor U.S. Equity ETF",
    "symbol": "MFUS"
  },
  {
    "name": "Cambria Chesapeake Pure Trend ETF",
    "symbol": "MFUT"
  },
  {
    "name": "Mistras Group Inc",
    "symbol": "MG"
  },
  {
    "name": "Magna",
    "symbol": "MGA"
  },
  {
    "name": "Vanguard Mega Cap ETF",
    "symbol": "MGC"
  },
  {
    "name": "MGE Energy Inc",
    "symbol": "MGEE"
  },
  {
    "name": "MFS Government Markets Income Trust",
    "symbol": "MGF"
  },
  {
    "name": "Magic Software Enterprises",
    "symbol": "MGIC"
  },
  {
    "name": "Millennium Group International Holdings Limited",
    "symbol": "MGIH"
  },
  {
    "name": "Vanguard Mega Cap Growth ETF",
    "symbol": "MGK"
  },
  {
    "name": "The Marygold Companies, Inc.",
    "symbol": "MGLD"
  },
  {
    "name": "MGM Resorts International",
    "symbol": "MGM"
  },
  {
    "name": "Ballast Small/Mid Cap ETF",
    "symbol": "MGMT"
  },
  {
    "name": "Megan Holdings Ltd.",
    "symbol": "MGN"
  },
  {
    "name": "Magnite, Inc.",
    "symbol": "MGNI"
  },
  {
    "name": "AMERICAN BEACON GLG NATURAL RESOURCES ETF",
    "symbol": "MGNR"
  },
  {
    "name": "Macrogenics",
    "symbol": "MGNX"
  },
  {
    "name": "MGO Global Inc.",
    "symbol": "MGOL"
  },
  {
    "name": "FIRST TRUST INTERMEDIATE GOVERNMENT OPPORTUNITIES ETF",
    "symbol": "MGOV"
  },
  {
    "name": "MGP Ingredients",
    "symbol": "MGPI"
  },
  {
    "name": "Affiliated Managers Group Inc",
    "symbol": "MGR"
  },
  {
    "name": "Affiliated Managers Group Inc",
    "symbol": "MGRB"
  },
  {
    "name": "McGrath RentCorp",
    "symbol": "MGRC"
  },
  {
    "name": "Affiliated Managers Group Inc",
    "symbol": "MGRD"
  },
  {
    "name": "AFFILIATED MANAGERS GROUP",
    "symbol": "MGRE"
  },
  {
    "name": "AFFILIATED MANAGERS GROUP 6.75% SENIOR NOTES DUE 30/03/2064",
    "symbol": "MGRE.PR"
  },
  {
    "name": "Monogram Orthopaedics Inc",
    "symbol": "MGRM"
  },
  {
    "name": "VanEck Morningstar Wide Moat Growth ETF",
    "symbol": "MGRO"
  },
  {
    "name": "Mega Fortune Company Limited",
    "symbol": "MGRT"
  },
  {
    "name": "Mangoceuticals, Inc.",
    "symbol": "MGRX"
  },
  {
    "name": "Meiragtx Holdings Plc",
    "symbol": "MGTX"
  },
  {
    "name": "Vanguard Mega Cap Value ETF",
    "symbol": "MGV"
  },
  {
    "name": "Metagenomi Technologies, LLC",
    "symbol": "MGX"
  },
  {
    "name": "Magnolia Oil & Gas Corp",
    "symbol": "MGY"
  },
  {
    "name": "Magyar",
    "symbol": "MGYR"
  },
  {
    "name": "McGraw Hill",
    "symbol": "MH"
  },
  {
    "name": "BlackRock MuniHoldings Fund Inc",
    "symbol": "MHD"
  },
  {
    "name": "Western Asset Municipal High Income Fund Inc",
    "symbol": "MHF"
  },
  {
    "name": "Mastech",
    "symbol": "MHH"
  },
  {
    "name": "Pioneer Municipal High Income Trust",
    "symbol": "MHI"
  },
  {
    "name": "Mohawk",
    "symbol": "MHK"
  },
  {
    "name": "Maiden Holdings, Ltd.",
    "symbol": "MHLA"
  },
  {
    "name": "BlackRock MuniHoldings New York Quality Fund, Inc.",
    "symbol": "MHN"
  },
  {
    "name": "Maiden Holdings North America Ltd",
    "symbol": "MHNC"
  },
  {
    "name": "M/I Homes",
    "symbol": "MHO"
  },
  {
    "name": "Meihua International Medical Technologies",
    "symbol": "MHUA"
  },
  {
    "name": "NFT Limited",
    "symbol": "MI"
  },
  {
    "name": "American Century Mid Cap Growth Impact ETF",
    "symbol": "MID"
  },
  {
    "name": "Middleby",
    "symbol": "MIDD"
  },
  {
    "name": "Xtrackers S&P MidCap 400 ESG ETF",
    "symbol": "MIDE"
  },
  {
    "name": "Direxion Daily Mid Cap Bull 3X Shares",
    "symbol": "MIDU"
  },
  {
    "name": "VanEck Moodys Analytics IG Corporate Bond ETF",
    "symbol": "MIG"
  },
  {
    "name": "Mawson Infrastructure Group Inc.",
    "symbol": "MIGI"
  },
  {
    "name": "Metromile, Inc. Warrant 2026/02/09 11.5C",
    "symbol": "MILEW"
  },
  {
    "name": "Pacer US Cash Cows Bond ETF",
    "symbol": "MILK"
  },
  {
    "name": "Global X Millennial Consumer ETF",
    "symbol": "MILN"
  },
  {
    "name": "Mint Incorporation Limited",
    "symbol": "MIMI"
  },
  {
    "name": "MFS Intermediate Income Trust",
    "symbol": "MIN"
  },
  {
    "name": "MIND Technology",
    "symbol": "MIND"
  },
  {
    "name": "Mind Technology Inc",
    "symbol": "MINDP"
  },
  {
    "name": "FiEE Inc",
    "symbol": "MINM"
  },
  {
    "name": "Mairs & Power Minnesota Municipal Bond ETF",
    "symbol": "MINN"
  },
  {
    "name": "PIMCO Municipal Income Opportunities Active Exchange-Traded Fund",
    "symbol": "MINO"
  },
  {
    "name": "PIMCO Enhanced Short Maturity Exchange-Traded Fund",
    "symbol": "MINT"
  },
  {
    "name": "Matthews Asia Innovators Active ETF",
    "symbol": "MINV"
  },
  {
    "name": "Pioneer Municipal High Income Opportunities Fund Inc",
    "symbol": "MIO"
  },
  {
    "name": "Mirion",
    "symbol": "MIR"
  },
  {
    "name": "GS Acquisition Holdings Corp.",
    "symbol": "MIR.WS"
  },
  {
    "name": "Mira Pharma",
    "symbol": "MIRA"
  },
  {
    "name": "Mirum Pharmaceuticals, Inc.",
    "symbol": "MIRM"
  },
  {
    "name": "First Trust Indxx Aerospace & Defense ETF",
    "symbol": "MISL"
  },
  {
    "name": "Milestone Pharmaceuticals Inc.",
    "symbol": "MIST"
  },
  {
    "name": "Coliseum Acquisition Corp.",
    "symbol": "MITAU"
  },
  {
    "name": "Coliseum Acquisition Corp. Warrant",
    "symbol": "MITAW"
  },
  {
    "name": "Mitek",
    "symbol": "MITK"
  },
  {
    "name": "AG MORTGAGE INVESTMENT TRUST INC 9.500% SENIOR NOTES DUE 15/02/2029",
    "symbol": "MITN"
  },
  {
    "name": "AG MORTGAGE INVESTMENT TRUST INC 9.500% SENIOR NOTES DUE 15/05/2029",
    "symbol": "MITP"
  },
  {
    "name": "Moving iMage Technologies Inc.",
    "symbol": "MITQ"
  },
  {
    "name": "AG Mortgage Investment",
    "symbol": "MITT"
  },
  {
    "name": "BlackRock MuniYield Michigan Quality Fund, Inc.",
    "symbol": "MIY"
  },
  {
    "name": "Amplify Alternative Harvest ETF",
    "symbol": "MJ"
  },
  {
    "name": "Majestic Ideal Holdings LTD",
    "symbol": "MJID"
  },
  {
    "name": "MKAM ETF",
    "symbol": "MKAM"
  },
  {
    "name": "McCormick",
    "symbol": "MKC"
  },
  {
    "name": "McCormick",
    "symbol": "MKC.V"
  },
  {
    "name": "MKDWELL Tech Inc.",
    "symbol": "MKDW"
  },
  {
    "name": "MKDWELL Tech Inc.",
    "symbol": "MKDWW"
  },
  {
    "name": "Markforged Holding Corporation",
    "symbol": "MKFG"
  },
  {
    "name": "Markforged Holding Corporation Warrant",
    "symbol": "MKFG.WS"
  },
  {
    "name": "Markel",
    "symbol": "MKL"
  },
  {
    "name": "Matthews Korea Active ETF",
    "symbol": "MKOR"
  },
  {
    "name": "MKS Instruments",
    "symbol": "MKSI"
  },
  {
    "name": "MarketWise Inc.",
    "symbol": "MKTW"
  },
  {
    "name": "MarketAxess",
    "symbol": "MKTX"
  },
  {
    "name": "Mackenzie Realty Capital, Inc.",
    "symbol": "MKZR"
  },
  {
    "name": "Mesa Laboratories",
    "symbol": "MLAB"
  },
  {
    "name": "Malacca Straits Acquisition Co Ltd",
    "symbol": "MLAC"
  },
  {
    "name": "MOUNTAIN LAKE ACQUISITION CORP COM USD0.0001 CL A (SUB/RIGHTS) 15/11/28",
    "symbol": "MLACR"
  },
  {
    "name": "Malacca Straits Acquisition Co Ltd Units",
    "symbol": "MLACU"
  },
  {
    "name": "Melco Crown Entertainment",
    "symbol": "MLCO"
  },
  {
    "name": "Global X Intermediate-Term Treasury Ladder ETF",
    "symbol": "MLDR"
  },
  {
    "name": "MOOLEC SCIENCE SA",
    "symbol": "MLEC"
  },
  {
    "name": "MOOLEC SCIENCE SA C/WTS (TO PUR ORD)",
    "symbol": "MLECW"
  },
  {
    "name": "MicroAlgo, Inc.",
    "symbol": "MLGO"
  },
  {
    "name": "Mueller",
    "symbol": "MLI"
  },
  {
    "name": "MillerKnoll",
    "symbol": "MLKN"
  },
  {
    "name": "Martin Marietta Materials",
    "symbol": "MLM"
  },
  {
    "name": "VanEck Long Muni ETF",
    "symbol": "MLN"
  },
  {
    "name": "MeridianLink, Inc. (ex-Project Angel Parent, LLC)",
    "symbol": "MLNK"
  },
  {
    "name": "Maui Land & Pineapple",
    "symbol": "MLP"
  },
  {
    "name": "Global X MLP ETF",
    "symbol": "MLPA"
  },
  {
    "name": "ETRACS Alerian MLP Infrastructure Index ETN Series B",
    "symbol": "MLPB"
  },
  {
    "name": "Global X MLP & Energy Infrastructure Covered Call ETF",
    "symbol": "MLPD"
  },
  {
    "name": "ETRACS Quarterly Pay 1.5X Leveraged Alerian MLP Index ETN",
    "symbol": "MLPR"
  },
  {
    "name": "Global X MLP & Energy Infrastructure ETF",
    "symbol": "MLPX"
  },
  {
    "name": "Miller",
    "symbol": "MLR"
  },
  {
    "name": "Milestone Scientific",
    "symbol": "MLSS"
  },
  {
    "name": "MoonLake Immunotherapeutics",
    "symbol": "MLTX"
  },
  {
    "name": "Mineralys Therapeutics, Inc.",
    "symbol": "MLYS"
  },
  {
    "name": "Mixed Martial",
    "symbol": "MMA"
  },
  {
    "name": "iShares Large Cap Max Buffer Mar ETF",
    "symbol": "MMAX"
  },
  {
    "name": "Marsh & McLennan",
    "symbol": "MMC"
  },
  {
    "name": "IQ MacKay California Municipal Intermediate ETF",
    "symbol": "MMCA"
  },
  {
    "name": "Mainstay DefinedTerm Municipal Opportunities Fund",
    "symbol": "MMD"
  },
  {
    "name": "Marcus & Millichap",
    "symbol": "MMI"
  },
  {
    "name": "NYLI MacKay Municipal Insured ETF",
    "symbol": "MMIN"
  },
  {
    "name": "NYLI MacKay Shields Municipal Intermediate ETF",
    "symbol": "MMIT"
  },
  {
    "name": "Texas Capital Government Money Market ETF",
    "symbol": "MMKT"
  },
  {
    "name": "First Trust Multi-Manager Large Growth ETF",
    "symbol": "MMLG"
  },
  {
    "name": "Martin Midstream Partners LP",
    "symbol": "MMLP"
  },
  {
    "name": "3M",
    "symbol": "MMM"
  },
  {
    "name": "Maximus",
    "symbol": "MMS"
  },
  {
    "name": "First Trust Multi-Manager Small Cap Opportunities ETF",
    "symbol": "MMSC"
  },
  {
    "name": "NYLI Mackay Muni Short Duration ETF",
    "symbol": "MMSD"
  },
  {
    "name": "Merit Medical",
    "symbol": "MMSI"
  },
  {
    "name": "MFS Multi-Market Income Fund",
    "symbol": "MMT"
  },
  {
    "name": "SPDR S&P 1500 Momentum Tilt ETF",
    "symbol": "MMTM"
  },
  {
    "name": "WESTERN ASSET FUNDS INC",
    "symbol": "MMU"
  },
  {
    "name": "MultiMetaVerse Holdings Limited Warrant",
    "symbol": "MMVWW"
  },
  {
    "name": "MakeMyTrip",
    "symbol": "MMYT"
  },
  {
    "name": "NYLI Merger Arbitrage ETF",
    "symbol": "MNA"
  },
  {
    "name": "ALPS Intermediate Municipal Bond ETF",
    "symbol": "MNBD"
  },
  {
    "name": "Mind CTI Ltd",
    "symbol": "MNDO"
  },
  {
    "name": "Mobile-health Network Solutions",
    "symbol": "MNDR"
  },
  {
    "name": "Monday.com Ltd.",
    "symbol": "MNDY"
  },
  {
    "name": "MannKind",
    "symbol": "MNKD"
  },
  {
    "name": "Mind Medicine (MindMed) Inc.",
    "symbol": "MNMD"
  },
  {
    "name": "MediciNova",
    "symbol": "MNOV"
  },
  {
    "name": "Monopar Therapeutics",
    "symbol": "MNPR"
  },
  {
    "name": "Mach Natural Resources L.P.",
    "symbol": "MNR"
  },
  {
    "name": "Monro Muffler Brake",
    "symbol": "MNRO"
  },
  {
    "name": "Grayscale Bitcoin Miners ETF",
    "symbol": "MNRS"
  },
  {
    "name": "MainStreet Bancshares, Inc.",
    "symbol": "MNSB"
  },
  {
    "name": "MainStreet Bancshares Inc",
    "symbol": "MNSBP"
  },
  {
    "name": "MINISO Group Holding Limited",
    "symbol": "MNSO"
  },
  {
    "name": "Monster Beverage",
    "symbol": "MNST"
  },
  {
    "name": "Montauk Renewables, Inc.",
    "symbol": "MNTK"
  },
  {
    "name": "Tema Neuroscience and Mental Health ETF",
    "symbol": "MNTL"
  },
  {
    "name": "MNTN, Inc.",
    "symbol": "MNTN"
  },
  {
    "name": "Everest Consolidator Acquisition Corp Warrant",
    "symbol": "MNTN.WS"
  },
  {
    "name": "Momentus Inc.",
    "symbol": "MNTS"
  },
  {
    "name": "Momentus Inc. Warrant 2026/08/12 11.5C",
    "symbol": "MNTSW"
  },
  {
    "name": "MoneyHero",
    "symbol": "MNY"
  },
  {
    "name": "BRIDGETOWN HLDGS LTD C/WTS 30/09/2027 (TO PUR COM)",
    "symbol": "MNYWW"
  },
  {
    "name": "Altria",
    "symbol": "MO"
  },
  {
    "name": "VanEck Morningstar Wide Moat ETF",
    "symbol": "MOAT"
  },
  {
    "name": "Mobilicom Limited",
    "symbol": "MOB"
  },
  {
    "name": "Mobilicom Limited Warrant",
    "symbol": "MOBBW"
  },
  {
    "name": "Mobix Labs Inc.",
    "symbol": "MOBX"
  },
  {
    "name": "MOBIX LABS INC C/WTS (TO PUR COM)",
    "symbol": "MOBXW"
  },
  {
    "name": "Modine Manufacturing",
    "symbol": "MOD"
  },
  {
    "name": "Modular Medical, Inc.",
    "symbol": "MODD"
  },
  {
    "name": "Callaway Golf",
    "symbol": "MODG"
  },
  {
    "name": "VictoryShares WestEnd US Sector ETF",
    "symbol": "MODL"
  },
  {
    "name": "Model N",
    "symbol": "MODN"
  },
  {
    "name": "ModivCare Inc.",
    "symbol": "MODV"
  },
  {
    "name": "MidWestOne",
    "symbol": "MOFG"
  },
  {
    "name": "Moog",
    "symbol": "MOG.A"
  },
  {
    "name": "Moog",
    "symbol": "MOG.B"
  },
  {
    "name": "Mogo Finance Technology Inc.",
    "symbol": "MOGO"
  },
  {
    "name": "MOGU Inc.",
    "symbol": "MOGU"
  },
  {
    "name": "Molina Healthcare",
    "symbol": "MOH"
  },
  {
    "name": "Molecular Partners AG",
    "symbol": "MOLN"
  },
  {
    "name": "Hello Group Inc",
    "symbol": "MOMO"
  },
  {
    "name": "VanEck Agribusiness ETF",
    "symbol": "MOO"
  },
  {
    "name": "RELATIVE SENTIMENT TACTICAL ALLOCATION ETF",
    "symbol": "MOOD"
  },
  {
    "name": "Moove Lubricants Holdings",
    "symbol": "MOOV"
  },
  {
    "name": "Morphosys AG",
    "symbol": "MOR"
  },
  {
    "name": "Morningstar",
    "symbol": "MORN"
  },
  {
    "name": "VanEck Mortgage REIT Income ETF",
    "symbol": "MORT"
  },
  {
    "name": "Mosaic",
    "symbol": "MOS"
  },
  {
    "name": "VanEck Morningstar ESG Moat ETF",
    "symbol": "MOTE"
  },
  {
    "name": "VanEck Morningstar Global Wide Moat ETF",
    "symbol": "MOTG"
  },
  {
    "name": "VanEck Morningstar International Moat ETF",
    "symbol": "MOTI"
  },
  {
    "name": "Motion Acquisition Corp.",
    "symbol": "MOTNU"
  },
  {
    "name": "SmartETFs Smart Transportation & Technology ETF",
    "symbol": "MOTO"
  },
  {
    "name": "Movado",
    "symbol": "MOV"
  },
  {
    "name": "Movano Inc.",
    "symbol": "MOVE"
  },
  {
    "name": "MP Materials Corp.",
    "symbol": "MP"
  },
  {
    "name": "BlackRock MuniYield Pennsylvania Quality Fund",
    "symbol": "MPA"
  },
  {
    "name": "Motorcar Parts of America",
    "symbol": "MPAA"
  },
  {
    "name": "Mid Penn",
    "symbol": "MPB"
  },
  {
    "name": "Marathon Petroleum",
    "symbol": "MPC"
  },
  {
    "name": "MPLX LP",
    "symbol": "MPLX"
  },
  {
    "name": "MONOPOLY ETF",
    "symbol": "MPLY"
  },
  {
    "name": "Monarch ProCap Index ETF",
    "symbol": "MPRO"
  },
  {
    "name": "M-tron Industries",
    "symbol": "MPTI"
  },
  {
    "name": "M TRON INDUSTRIES INC C/WTS 25/04/2028 (TO PUR COM)",
    "symbol": "MPTI.WS"
  },
  {
    "name": "Mega Matrix",
    "symbol": "MPU"
  },
  {
    "name": "MassMutual Participation Investors",
    "symbol": "MPV"
  },
  {
    "name": "Medical Properties",
    "symbol": "MPW"
  },
  {
    "name": "Monolithic Power",
    "symbol": "MPWR"
  },
  {
    "name": "Marine",
    "symbol": "MPX"
  },
  {
    "name": "Marqeta, Inc.",
    "symbol": "MQ"
  },
  {
    "name": "Tradr 2X Long Innovation 100 Monthly ETF",
    "symbol": "MQQQ"
  },
  {
    "name": "BlackRock MuniYield Quality II",
    "symbol": "MQT"
  },
  {
    "name": "BlackRock MuniYield Quality",
    "symbol": "MQY"
  },
  {
    "name": "GraniteShares 2x Long MARA Daily ETF",
    "symbol": "MRAL"
  },
  {
    "name": "Everspin Technologies Inc",
    "symbol": "MRAM"
  },
  {
    "name": "Meridian Bank",
    "symbol": "MRBK"
  },
  {
    "name": "MRC Global",
    "symbol": "MRC"
  },
  {
    "name": "Monroe Capital",
    "symbol": "MRCC"
  },
  {
    "name": "PGIM S&P 500 Buffer 12 ETF - March",
    "symbol": "MRCP"
  },
  {
    "name": "Mercury",
    "symbol": "MRCY"
  },
  {
    "name": "Mereo Biopharma Group Plc",
    "symbol": "MREO"
  },
  {
    "name": "ProShares Merger ETF",
    "symbol": "MRGR"
  },
  {
    "name": "Marin",
    "symbol": "MRIN"
  },
  {
    "name": "Merck",
    "symbol": "MRK"
  },
  {
    "name": "Marker Therapeutics, Inc.",
    "symbol": "MRKR"
  },
  {
    "name": "MEDIROM Healthcare Technologies, Inc.",
    "symbol": "MRM"
  },
  {
    "name": "Moderna, Inc.",
    "symbol": "MRNA"
  },
  {
    "name": "MURANO GLOBAL INVESTMENTS LIMITED",
    "symbol": "MRNO"
  },
  {
    "name": "MURANO GLOBAL INVESTMENTS LIMITED C/WTS 30/04/2029 (TO PUR COM)",
    "symbol": "MRNOW"
  },
  {
    "name": "YieldMax MRNA Option Income Strategy ETF",
    "symbol": "MRNY"
  },
  {
    "name": "Millrose Properties, Inc.",
    "symbol": "MRP"
  },
  {
    "name": "Toews Agility Shares Managed Risk ETF",
    "symbol": "MRSK"
  },
  {
    "name": "Mersana Therapeutics Inc.",
    "symbol": "MRSN"
  },
  {
    "name": "Marti Technologies Inc.",
    "symbol": "MRT"
  },
  {
    "name": "Marten Transport",
    "symbol": "MRTN"
  },
  {
    "name": "Merus NV",
    "symbol": "MRUS"
  },
  {
    "name": "Maravai LifeSciences Holdings, Inc.",
    "symbol": "MRVI"
  },
  {
    "name": "Marvell Technology",
    "symbol": "MRVL"
  },
  {
    "name": "Marex Group plc",
    "symbol": "MRX"
  },
  {
    "name": "Morgan Stanley",
    "symbol": "MS"
  },
  {
    "name": "MORGAN STANLEY DEP SHS REPSTG 1/1000TH PFD SER Q",
    "symbol": "MS.PRQ"
  },
  {
    "name": "MSA Safety",
    "symbol": "MSA"
  },
  {
    "name": "Medicus Sciences Acquisition Corp.",
    "symbol": "MSACU"
  },
  {
    "name": "MultiSensor AI",
    "symbol": "MSAI"
  },
  {
    "name": "INFRARED CAMERAS HOLDINGS INC C/WTS 19/12/2028(TO PUR COM)",
    "symbol": "MSAIW"
  },
  {
    "name": "Mesabi",
    "symbol": "MSB"
  },
  {
    "name": "Midland States",
    "symbol": "MSBI"
  },
  {
    "name": "Midland States Bancorp Inc",
    "symbol": "MSBIP"
  },
  {
    "name": "Studio City International Holdings Ltd",
    "symbol": "MSC"
  },
  {
    "name": "MSCI Inc",
    "symbol": "MSCI"
  },
  {
    "name": "MS Emerging Markets Debt Fund",
    "symbol": "MSD"
  },
  {
    "name": "GraniteShares 2x Short MSTR Daily ETF",
    "symbol": "MSDD"
  },
  {
    "name": "Morgan Stanley Direct Lending Fund",
    "symbol": "MSDL"
  },
  {
    "name": "Middlesex Water",
    "symbol": "MSEX"
  },
  {
    "name": "DIREXION DAILY MSFT BEAR 1X SHARES",
    "symbol": "MSFD"
  },
  {
    "name": "GRANITESHARES 2X LONG MSFT DAILY ETF",
    "symbol": "MSFL"
  },
  {
    "name": "YIELDMAX MSFT OPTION INCOME STRATEGY ETF",
    "symbol": "MSFO"
  },
  {
    "name": "Microsoft",
    "symbol": "MSFT"
  },
  {
    "name": "DIREXION DAILY MSFT BULL 2X SHARES",
    "symbol": "MSFU"
  },
  {
    "name": "Roundhill MSFT WeeklyPay ETF",
    "symbol": "MSFW"
  },
  {
    "name": "T-REX 2X LONG MICROSOFT DAILY TARGET ETF",
    "symbol": "MSFX"
  },
  {
    "name": "Kurv Yield Premium Strategy Microsoft (MSFT) ETF",
    "symbol": "MSFY"
  },
  {
    "name": "Madison Square Garden Entertainment",
    "symbol": "MSGE"
  },
  {
    "name": "Motorsport Games Inc.",
    "symbol": "MSGM"
  },
  {
    "name": "MSG Sports",
    "symbol": "MSGS"
  },
  {
    "name": "Masonglory Ltd.",
    "symbol": "MSGY"
  },
  {
    "name": "Motorola Solutions",
    "symbol": "MSI"
  },
  {
    "name": "MSC Income Fund Inc",
    "symbol": "MSIF"
  },
  {
    "name": "REX MSTR Growth & Income ETF",
    "symbol": "MSII"
  },
  {
    "name": "MORGAN STANLEY PATHWAY LARGE CAP EQUITY ETF",
    "symbol": "MSLC"
  },
  {
    "name": "MSC Industrial Direct",
    "symbol": "MSM"
  },
  {
    "name": "McElhenny Sheffield Managed Risk ETF",
    "symbol": "MSMR"
  },
  {
    "name": "Emerson Radio",
    "symbol": "MSN"
  },
  {
    "name": "AdvisorShares Pure US Cannabis ETF",
    "symbol": "MSOS"
  },
  {
    "name": "AdvisorShares MSOX 2X Daily ETF",
    "symbol": "MSOX"
  },
  {
    "name": "Datto Holding Corp.",
    "symbol": "MSP"
  },
  {
    "name": "MSP Recovery, Inc.",
    "symbol": "MSPR"
  },
  {
    "name": "MSP Recovery, Inc.",
    "symbol": "MSPRW"
  },
  {
    "name": "MSP Recovery, Inc.",
    "symbol": "MSPRZ"
  },
  {
    "name": "Maison Solutions",
    "symbol": "MSS"
  },
  {
    "name": "Metal Sky Star Acquisition Equity Warrant 31 March 2027 Warrant",
    "symbol": "MSSAW"
  },
  {
    "name": "Morgan Stanley Pathway Small-Mid Cap Equity ETF",
    "symbol": "MSSM"
  },
  {
    "name": "Monarch Select Subsector Index ETF",
    "symbol": "MSSS"
  },
  {
    "name": "Defiance Leveraged Long + Income MSTR ETF",
    "symbol": "MST"
  },
  {
    "name": "LHA Market State Tactical Beta ETF",
    "symbol": "MSTB"
  },
  {
    "name": "MADISON SHORT TERM STRATEGIC INCOME ETF",
    "symbol": "MSTI"
  },
  {
    "name": "Graniteshares 2x Long Mstr Daily Etf",
    "symbol": "MSTP"
  },
  {
    "name": "LHA Market State Tactical Q ETF",
    "symbol": "MSTQ"
  },
  {
    "name": "Strategy",
    "symbol": "MSTR"
  },
  {
    "name": "T-Rex 2X Long MSTR Daily Target ETF",
    "symbol": "MSTU"
  },
  {
    "name": "Roundhill MSTR WeeklyPay ETF",
    "symbol": "MSTW"
  },
  {
    "name": "Defiance Daily Target 2X Long MSTR ETF",
    "symbol": "MSTX"
  },
  {
    "name": "YIELDMAX MSTR OPTION INCOME STRATEGY ETF",
    "symbol": "MSTY"
  },
  {
    "name": "T-Rex 2X Inverse MSTR Daily Target ETF",
    "symbol": "MSTZ"
  },
  {
    "name": "Ming Shing Group Holdings Limited",
    "symbol": "MSW"
  },
  {
    "name": "ArcelorMittal SA",
    "symbol": "MT"
  },
  {
    "name": "Metalla Royalty & Streaming Ltd",
    "symbol": "MTA"
  },
  {
    "name": "MAC Copper Limited",
    "symbol": "MTAL"
  },
  {
    "name": "M&T Bank",
    "symbol": "MTB"
  },
  {
    "name": "M & T BANK CORP DEP SHS EA REP 1/400TH SHS SERIES J",
    "symbol": "MTB.PRJ"
  },
  {
    "name": "SIMPLIFY MBS ETF",
    "symbol": "MTBA"
  },
  {
    "name": "MMTec, Inc.",
    "symbol": "MTC"
  },
  {
    "name": "Match",
    "symbol": "MTCH"
  },
  {
    "name": "Mettler-Toledo",
    "symbol": "MTD"
  },
  {
    "name": "Matador Resources",
    "symbol": "MTDR"
  },
  {
    "name": "Maris Tech Ltd.",
    "symbol": "MTEK"
  },
  {
    "name": "Maris Tech Ltd.",
    "symbol": "MTEKW"
  },
  {
    "name": "Mingteng International Corp.",
    "symbol": "MTEN"
  },
  {
    "name": "Mannatech",
    "symbol": "MTEX"
  },
  {
    "name": "MGIC Investment",
    "symbol": "MTG"
  },
  {
    "name": "WisdomTree Mortgage Plus Bond Fund",
    "symbol": "MTGP"
  },
  {
    "name": "Meritage Homes",
    "symbol": "MTH"
  },
  {
    "name": "Materialise NV",
    "symbol": "MTLS"
  },
  {
    "name": "Vail",
    "symbol": "MTN"
  },
  {
    "name": "Matinas BioPharma Holdings, Inc",
    "symbol": "MTNB"
  },
  {
    "name": "Meritor",
    "symbol": "MTOR"
  },
  {
    "name": "Mesa Royalty",
    "symbol": "MTR"
  },
  {
    "name": "Invesco International Growth Etf",
    "symbol": "MTRA"
  },
  {
    "name": "Materion",
    "symbol": "MTRN"
  },
  {
    "name": "Metros Development Co., Ltd.",
    "symbol": "MTRS"
  },
  {
    "name": "Matrix Service",
    "symbol": "MTRX"
  },
  {
    "name": "MACOM Technology Solutions Holdings, Inc.",
    "symbol": "MTSI"
  },
  {
    "name": "Metsera Inc.",
    "symbol": "MTSR"
  },
  {
    "name": "ETRACS 2x Leveraged MSCI US Momentum Factor TR ETN",
    "symbol": "MTUL"
  },
  {
    "name": "iShares MSCI USA Momentum Factor ETF",
    "symbol": "MTUM"
  },
  {
    "name": "METALLUS",
    "symbol": "MTUS"
  },
  {
    "name": "MetaVia Inc",
    "symbol": "MTVA"
  },
  {
    "name": "Manitowoc",
    "symbol": "MTW"
  },
  {
    "name": "Minerals",
    "symbol": "MTX"
  },
  {
    "name": "MasTec",
    "symbol": "MTZ"
  },
  {
    "name": "Micron Technology",
    "symbol": "MU"
  },
  {
    "name": "BlackRock MuniAssets Fund",
    "symbol": "MUA"
  },
  {
    "name": "iShares National Muni Bond ETF",
    "symbol": "MUB"
  },
  {
    "name": "BlackRock MuniHoldings California Quality Fund, Inc.",
    "symbol": "MUC"
  },
  {
    "name": "Direxion Daily MU Bear 1X Shares",
    "symbol": "MUD"
  },
  {
    "name": "BlackRock MuniHoldings Quality Fund II, Inc.",
    "symbol": "MUE"
  },
  {
    "name": "Mitsubishi UFJ",
    "symbol": "MUFG"
  },
  {
    "name": "BlackRock MuniHoldings New Jersey Quality Fund, Inc.",
    "symbol": "MUJ"
  },
  {
    "name": "GraniteShares 2x Long MU Daily ETF",
    "symbol": "MULL"
  },
  {
    "name": "Mullen Automotive",
    "symbol": "MULN"
  },
  {
    "name": "PIMCO Intermediate Municipal Bond Exchange-Traded Fund",
    "symbol": "MUNI"
  },
  {
    "name": "Vanguard New York Tax-Exempt Bond ETF",
    "symbol": "MUNY"
  },
  {
    "name": "Murphy",
    "symbol": "MUR"
  },
  {
    "name": "Mural Oncology",
    "symbol": "MURA"
  },
  {
    "name": "Murphy USA",
    "symbol": "MUSA"
  },
  {
    "name": "TCW Multisector Credit Income ETF",
    "symbol": "MUSE"
  },
  {
    "name": "American Century Multisector Income ETF",
    "symbol": "MUSI"
  },
  {
    "name": "MUSQ Global Music Industry Index ETF",
    "symbol": "MUSQ"
  },
  {
    "name": "Columbia Multi-Sector Municipal Income ETF",
    "symbol": "MUST"
  },
  {
    "name": "Direxion Daily MU Bull 2X Shares",
    "symbol": "MUU"
  },
  {
    "name": "McEwen Mining",
    "symbol": "MUX"
  },
  {
    "name": "VanEck Morningstar Wide Moat Value ETF",
    "symbol": "MVAL"
  },
  {
    "name": "MVB Financial Corp.",
    "symbol": "MVBF"
  },
  {
    "name": "BlackRock MuniVest",
    "symbol": "MVF"
  },
  {
    "name": "Monarch Volume Factor Dividend Tree Index ETF",
    "symbol": "MVFD"
  },
  {
    "name": "Monarch Volume Factor Global Unconstrained Index ETF",
    "symbol": "MVFG"
  },
  {
    "name": "Microvision",
    "symbol": "MVIS"
  },
  {
    "name": "GraniteShares 2x Long MRVL Daily ETF",
    "symbol": "MVLL"
  },
  {
    "name": "MV Oil Trust",
    "symbol": "MVO"
  },
  {
    "name": "MILLER VALUE PARTNERS APPRECIATION ETF",
    "symbol": "MVPA"
  },
  {
    "name": "Miller Value Partners Leverage ETF",
    "symbol": "MVPL"
  },
  {
    "name": "Maverick Lifestyle, Inc.",
    "symbol": "MVRK"
  },
  {
    "name": "ETRACS Monthly Pay 1.5X Leveraged Mortgage REIT ETN",
    "symbol": "MVRL"
  },
  {
    "name": "Microvast Holdings, Inc.",
    "symbol": "MVST"
  },
  {
    "name": "Microvast Holdings, Inc.",
    "symbol": "MVSTW"
  },
  {
    "name": "BlackRock MuniVest Fund II",
    "symbol": "MVT"
  },
  {
    "name": "ProShares Ultra MidCap 400",
    "symbol": "MVV"
  },
  {
    "name": "Mueller Water Products,",
    "symbol": "MWA"
  },
  {
    "name": "Multi Ways Holdings Ltd.",
    "symbol": "MWG"
  },
  {
    "name": "Marwynn Holdings Inc.",
    "symbol": "MWYN"
  },
  {
    "name": "MagnaChip Semiconductor",
    "symbol": "MX"
  },
  {
    "name": "Mexco",
    "symbol": "MXC"
  },
  {
    "name": "MaxCyte Inc",
    "symbol": "MXCT"
  },
  {
    "name": "Mexico Equity & Income Fund",
    "symbol": "MXE"
  },
  {
    "name": "Mexico Fund Inc",
    "symbol": "MXF"
  },
  {
    "name": "iShares Global Materials ETF",
    "symbol": "MXI"
  },
  {
    "name": "MaxLinear",
    "symbol": "MXL"
  },
  {
    "name": "SPDR SSGA My2026 Corporate Bond ETF",
    "symbol": "MYCF"
  },
  {
    "name": "SPDR SSGA My2027 Corporate Bond ETF",
    "symbol": "MYCG"
  },
  {
    "name": "SPDR SSGA My2028 Corporate Bond ETF",
    "symbol": "MYCH"
  },
  {
    "name": "SPDR SSGA My2029 Corporate Bond ETF",
    "symbol": "MYCI"
  },
  {
    "name": "SPDR SSGA My2030 Corporate Bond ETF",
    "symbol": "MYCJ"
  },
  {
    "name": "SPDR SSGA My2031 Corporate Bond ETF",
    "symbol": "MYCK"
  },
  {
    "name": "SPDR SSGA My2032 Corporate Bond ETF",
    "symbol": "MYCL"
  },
  {
    "name": "SPDR SSGA My2033 Corporate Bond ETF",
    "symbol": "MYCM"
  },
  {
    "name": "SPDR SSGA My2034 Corporate Bond ETF",
    "symbol": "MYCN"
  },
  {
    "name": "BlackRock MuniYield",
    "symbol": "MYD"
  },
  {
    "name": "Myers",
    "symbol": "MYE"
  },
  {
    "name": "First Western Financial Inc",
    "symbol": "MYFW"
  },
  {
    "name": "Myriad Genetics",
    "symbol": "MYGN"
  },
  {
    "name": "BlackRock MuniYield Quality Fund III, Inc.",
    "symbol": "MYI"
  },
  {
    "name": "Cambria Micro and Small Cap Shareholder Yield ETF",
    "symbol": "MYLD"
  },
  {
    "name": "SPDR SSGA My2026 Municipal Bond ETF",
    "symbol": "MYMF"
  },
  {
    "name": "SPDR SSGA My2027 Municipal Bond ETF",
    "symbol": "MYMG"
  },
  {
    "name": "SPDR SSGA My2028 Municipal Bond ETF",
    "symbol": "MYMH"
  },
  {
    "name": "SPDR SSGA My2029 Municipal Bond ETF",
    "symbol": "MYMI"
  },
  {
    "name": "SPDR SSGA My2030 Municipal Bond ETF",
    "symbol": "MYMJ"
  },
  {
    "name": "BlackRock MuniYield New York Quality Fund, Inc.",
    "symbol": "MYN"
  },
  {
    "name": "Mynd AI",
    "symbol": "MYND"
  },
  {
    "name": "Mainz Biomed B.V.",
    "symbol": "MYNZ"
  },
  {
    "name": "Myomo Inc.",
    "symbol": "MYO"
  },
  {
    "name": "Playstudios, Inc.",
    "symbol": "MYPS"
  },
  {
    "name": "PLAYSTUDIOS INC C/WTS (TO PUR COM)",
    "symbol": "MYPSW"
  },
  {
    "name": "MYR Group Inc",
    "symbol": "MYRG"
  },
  {
    "name": "My Size",
    "symbol": "MYSZ"
  },
  {
    "name": "MYT Netherlands Parent B.V.",
    "symbol": "MYTE"
  },
  {
    "name": "ProShares Short MidCap 400",
    "symbol": "MYY"
  },
  {
    "name": "Marzetti",
    "symbol": "MZTI"
  },
  {
    "name": "ProShares UltraShort MidCap 400",
    "symbol": "MZZ"
  },
  {
    "name": "Nano Labs",
    "symbol": "NA"
  },
  {
    "name": "NaaS Technology Inc.",
    "symbol": "NAAS"
  },
  {
    "name": "N-able, Inc.",
    "symbol": "NABL"
  },
  {
    "name": "Nuveen California Dividend Advantage Municipal Fund",
    "symbol": "NAC"
  },
  {
    "name": "Impact Shares NAACP Minority Empowerment ETF",
    "symbol": "NACP"
  },
  {
    "name": "Nuveen Dividend Advantage Municipal Fund",
    "symbol": "NAD"
  },
  {
    "name": "Niagen Bioscience",
    "symbol": "NAGE"
  },
  {
    "name": "Natural Alternatives",
    "symbol": "NAII"
  },
  {
    "name": "Direxion Daily Homebuilders & Supplies Bull 3X Shares",
    "symbol": "NAIL"
  },
  {
    "name": "Northern Dynasty Minerals",
    "symbol": "NAK"
  },
  {
    "name": "Kindly MD, Inc.",
    "symbol": "NAKA"
  },
  {
    "name": "KINDLY MD INC C/WTS 31/05/2029 (TO PUR COM)",
    "symbol": "NAKAW"
  },
  {
    "name": "JINXIN TECHNOLOGY HOLDING COMPANY",
    "symbol": "NAMI"
  },
  {
    "name": "Namib Minerals",
    "symbol": "NAMM"
  },
  {
    "name": "NAMIB MINERALS C/WTS 05/06/2030(TO PUR COM)",
    "symbol": "NAMMW"
  },
  {
    "name": "NEWAMSTERDAM PHARMA CO NV",
    "symbol": "NAMS"
  },
  {
    "name": "NewAmsterdam Pharma Equity Warrant Exp 15th Nov 2027",
    "symbol": "NAMSW"
  },
  {
    "name": "Nuveen New York Dividend Advantage Municipal Fund",
    "symbol": "NAN"
  },
  {
    "name": "UNUSUAL WHALES SUBVERSIVE DEMOCRATIC TRADING ETF",
    "symbol": "NANC"
  },
  {
    "name": "NANO Nuclear Energy Inc.",
    "symbol": "NANO"
  },
  {
    "name": "Nanos Standard & Poor's 500",
    "symbol": "NANOS"
  },
  {
    "name": "SPDR S&P North American Natural Resources ETF",
    "symbol": "NANR"
  },
  {
    "name": "NanoVibronix Inc",
    "symbol": "NAOV"
  },
  {
    "name": "The Duckhorn Portfolio, Inc.",
    "symbol": "NAPA"
  },
  {
    "name": "Innovator Growth-100 Power Buffer ETF - April",
    "symbol": "NAPR"
  },
  {
    "name": "Nordic American Tankers",
    "symbol": "NAT"
  },
  {
    "name": "Nathan's Famous",
    "symbol": "NATH"
  },
  {
    "name": "NCR Atleos Corporation",
    "symbol": "NATL"
  },
  {
    "name": "Themes Transatlantic Defense ETF",
    "symbol": "NATO"
  },
  {
    "name": "Natures Sunshine",
    "symbol": "NATR"
  },
  {
    "name": "Innovator Growth-100 Power Buffer ETF - August",
    "symbol": "NAUG"
  },
  {
    "name": "Nautilus Biotechnolgy, Inc.",
    "symbol": "NAUT"
  },
  {
    "name": "Navistar",
    "symbol": "NAV"
  },
  {
    "name": "Navient",
    "symbol": "NAVI"
  },
  {
    "name": "Nuveen Arizona Premium Income Municipal",
    "symbol": "NAZ"
  },
  {
    "name": "NioCorp Developments Ltd.",
    "symbol": "NB"
  },
  {
    "name": "Newborn Acquisition Corp. Right",
    "symbol": "NBACR"
  },
  {
    "name": "Newborn Acquisition Corp. Unit",
    "symbol": "NBACU"
  },
  {
    "name": "Nuveen Taxable Municipal Income",
    "symbol": "NBB"
  },
  {
    "name": "NB BANCORP",
    "symbol": "NBBK"
  },
  {
    "name": "NEUBERGER BERMAN NEXT GENERATION CONNECTED CONSUMER ETF",
    "symbol": "NBCC"
  },
  {
    "name": "Neuberger Berman China Equity ETF",
    "symbol": "NBCE"
  },
  {
    "name": "NEUBERGER BERMAN COMMODITY STRATEGY ETF",
    "symbol": "NBCM"
  },
  {
    "name": "Neuberger Berman Core Equity ETF",
    "symbol": "NBCR"
  },
  {
    "name": "NEUBERGER BERMAN DISRUPTERS ETF",
    "symbol": "NBDS"
  },
  {
    "name": "NEUBERGER BERMAN ENERGY TRANSITION & INFRASTRUCTURE ETF",
    "symbol": "NBET"
  },
  {
    "name": "Neuberger Berman Flexible Credit Income ETF",
    "symbol": "NBFC"
  },
  {
    "name": "Neuberger Berman Growth ETF",
    "symbol": "NBGX"
  },
  {
    "name": "Neuberger Berman Intermediate Municipal Fund",
    "symbol": "NBH"
  },
  {
    "name": "National Bank",
    "symbol": "NBHC"
  },
  {
    "name": "NASDAQ Biotechnology",
    "symbol": "NBI"
  },
  {
    "name": "NEBIUS",
    "symbol": "NBIS"
  },
  {
    "name": "Neurocrine Biosciences",
    "symbol": "NBIX"
  },
  {
    "name": "Neuberger Berman Japan Equity ETF",
    "symbol": "NBJP"
  },
  {
    "name": "Northeast",
    "symbol": "NBN"
  },
  {
    "name": "NEUBERGER BERMAN OPTION STRATEGY ETF",
    "symbol": "NBOS"
  },
  {
    "name": "Nabors",
    "symbol": "NBR"
  },
  {
    "name": "Neuberger Berman Short Duration Income ETF",
    "symbol": "NBSD"
  },
  {
    "name": "NeuBase Therapeutics Inc.",
    "symbol": "NBSE"
  },
  {
    "name": "Neuberger Berman Small-Mid Cap ETF",
    "symbol": "NBSM"
  },
  {
    "name": "NBT Bancorp Inc",
    "symbol": "NBTB"
  },
  {
    "name": "Neuberger Berman Total Return Bond ETF",
    "symbol": "NBTR"
  },
  {
    "name": "NANOBIOTIX SPON ADS EACH REP 1 ORD SHS",
    "symbol": "NBTX"
  },
  {
    "name": "Neuberger Berman Next Generation Connectivity Fund Inc",
    "symbol": "NBXG"
  },
  {
    "name": "NovaBay Pharmaceuticals",
    "symbol": "NBY"
  },
  {
    "name": "NACCO Industries Inc",
    "symbol": "NC"
  },
  {
    "name": "Nuveen California Municipal Value Fund",
    "symbol": "NCA"
  },
  {
    "name": "Nuveen Churchill Direct Lending Corp",
    "symbol": "NCDL"
  },
  {
    "name": "New Century Logistics",
    "symbol": "NCEW"
  },
  {
    "name": "Neo-Concept International Group Holdings Limited",
    "symbol": "NCI"
  },
  {
    "name": "HASHDEX NASDAQ CRYPTO INDEX US ETF",
    "symbol": "NCIQ"
  },
  {
    "name": "Northann Corp.",
    "symbol": "NCL"
  },
  {
    "name": "Norwegian Cruise Line",
    "symbol": "NCLH"
  },
  {
    "name": "Nuveen AA-BBB CLO ETF",
    "symbol": "NCLO"
  },
  {
    "name": "National CineMedia",
    "symbol": "NCMI"
  },
  {
    "name": "Nucana PLC",
    "symbol": "NCNA"
  },
  {
    "name": "NOCO-NOCO INC C/WTS 31/07/2027 (TO PUR COM CL A)",
    "symbol": "NCNCW"
  },
  {
    "name": "nCino",
    "symbol": "NCNO"
  },
  {
    "name": "Nuveen Core Plus Bond ETF",
    "symbol": "NCPB"
  },
  {
    "name": "Netcapital Inc.",
    "symbol": "NCPL"
  },
  {
    "name": "Netcapital Equity Warrants Exp 05 July 2027",
    "symbol": "NCPLW"
  },
  {
    "name": "Nocera, Inc.",
    "symbol": "NCRA"
  },
  {
    "name": "Ncs Multistage Holdings Inc.",
    "symbol": "NCSM"
  },
  {
    "name": "Intercont Limited",
    "symbol": "NCT"
  },
  {
    "name": "The9",
    "symbol": "NCTY"
  },
  {
    "name": "AllianzGI Convertible & Income Fund",
    "symbol": "NCV"
  },
  {
    "name": "AllianzGI Convertible & Income Fund II",
    "symbol": "NCZ"
  },
  {
    "name": "NED Davis Research 360 Dynamic Allocation Etf",
    "symbol": "NDAA"
  },
  {
    "name": "Nasdaq",
    "symbol": "NDAQ"
  },
  {
    "name": "Innovator Growth-100 Power Buffer ETF - December",
    "symbol": "NDEC"
  },
  {
    "name": "GLOBAL X INDIA ACTIVE ETF",
    "symbol": "NDIA"
  },
  {
    "name": "Amplify Natural Resources Dividend Income ETF",
    "symbol": "NDIV"
  },
  {
    "name": "Noodles",
    "symbol": "NDLS"
  },
  {
    "name": "Nuveen Dynamic Municipal Opportunities Fund",
    "symbol": "NDMO"
  },
  {
    "name": "Anydrus Advantage ETF",
    "symbol": "NDOW"
  },
  {
    "name": "ENDRA Life Sciences Inc",
    "symbol": "NDRA"
  },
  {
    "name": "Nordson",
    "symbol": "NDSN"
  },
  {
    "name": "Nuveen Dividend Growth ETF",
    "symbol": "NDVG"
  },
  {
    "name": "NASDAQ 100",
    "symbol": "NDX"
  },
  {
    "name": "NASDAQ 100 Equal Weighted ",
    "symbol": "NDXE"
  },
  {
    "name": "Noble Corp PLC",
    "symbol": "NE"
  },
  {
    "name": "NOBLE CORPORATION PLC C/WTS (TO PUR COM) 1",
    "symbol": "NE.WS"
  },
  {
    "name": "Nuveen AMT-Free Municipal Income Fund",
    "symbol": "NEA"
  },
  {
    "name": "iShares Short Duration Bond Active ETF",
    "symbol": "NEAR"
  },
  {
    "name": "Northeast Community Bancorp, Inc.",
    "symbol": "NECB"
  },
  {
    "name": "NextEra",
    "symbol": "NEE"
  },
  {
    "name": "Nextera Energy Inc",
    "symbol": "NEE-N"
  },
  {
    "name": "NEXTERA ENERGY INC 7.299% CORP UNIT 01/06/2027",
    "symbol": "NEE.PRS"
  },
  {
    "name": "NEXTERA ENERGY INC CORP UNIT 01/11/2029",
    "symbol": "NEE.PRT"
  },
  {
    "name": "NEXTERA ENERGY CAPITAL HLDGS INC 6.5% BDS 01/06/85 USD25",
    "symbol": "NEE.PRU"
  },
  {
    "name": "Newegg Comm Inc.",
    "symbol": "NEGG"
  },
  {
    "name": "New Era Helium Inc",
    "symbol": "NEHC"
  },
  {
    "name": "New Era Helium Inc Warrant",
    "symbol": "NEHCW"
  },
  {
    "name": "Newmont Mining",
    "symbol": "NEM"
  },
  {
    "name": "New England Realty Associates LP",
    "symbol": "NEN"
  },
  {
    "name": "NeoGenomics",
    "symbol": "NEO"
  },
  {
    "name": "Neogen Corp",
    "symbol": "NEOG"
  },
  {
    "name": "Neonode",
    "symbol": "NEON"
  },
  {
    "name": "NeoVolta, Inc.",
    "symbol": "NEOV"
  },
  {
    "name": "NeoVolta, Inc.",
    "symbol": "NEOVW"
  },
  {
    "name": "Nephros, Inc.",
    "symbol": "NEPH"
  },
  {
    "name": "Roundhill Video Games ETF",
    "symbol": "NERD"
  },
  {
    "name": "Minerva Neurosciences",
    "symbol": "NERV"
  },
  {
    "name": "Nuverra Environmental Solutions, Inc.",
    "symbol": "NES"
  },
  {
    "name": "National Energy Services Reunited Corp.",
    "symbol": "NESR"
  },
  {
    "name": "National Energy Services Reunited Corp.",
    "symbol": "NESRW"
  },
  {
    "name": "Cloudflare, Inc.",
    "symbol": "NET"
  },
  {
    "name": "Nabors Energy Transition Corp.",
    "symbol": "NETC.U"
  },
  {
    "name": "Nabors Energy Transition Corp II",
    "symbol": "NETD"
  },
  {
    "name": "Nabors Energy Transition Corp. II",
    "symbol": "NETDU"
  },
  {
    "name": "NABORS ENERGY TRANSITION CORP II C/WTS 01/09/2028 (TO PUR ORD)",
    "symbol": "NETDW"
  },
  {
    "name": "NETLease Corporate Real Estate ETF",
    "symbol": "NETL"
  },
  {
    "name": "NewMarket",
    "symbol": "NEU"
  },
  {
    "name": "NEUEHEALTH INC",
    "symbol": "NEUE"
  },
  {
    "name": "Neuphoria Therapeutics Inc",
    "symbol": "NEUP"
  },
  {
    "name": "New Pacific Metals Corp.",
    "symbol": "NEWP"
  },
  {
    "name": "NEWTEKONE INC",
    "symbol": "NEWT"
  },
  {
    "name": "NEWTEKONE INC 8.5% NTS 06/01/29 USD25",
    "symbol": "NEWTG"
  },
  {
    "name": "NEWTEKONE INC 8.625% SENIOR NOTES FIXED 15/10/29 USD25",
    "symbol": "NEWTH"
  },
  {
    "name": "Newtek Business Services Corp",
    "symbol": "NEWTI"
  },
  {
    "name": "Newtek Business Services Corp.",
    "symbol": "NEWTL"
  },
  {
    "name": "Newtek Business Services Corp 7.5% Nts 30/09/2022 Usd",
    "symbol": "NEWTZ"
  },
  {
    "name": "StockSnips AI-Powered Sentiment US All Cap ETF",
    "symbol": "NEWZ"
  },
  {
    "name": "NexTier Oilfield Solutions Inc.",
    "symbol": "NEX"
  },
  {
    "name": "Nexa Resources S.A.",
    "symbol": "NEXA"
  },
  {
    "name": "NEXMETALS MINING CORP",
    "symbol": "NEXM"
  },
  {
    "name": "Nexxen International",
    "symbol": "NEXN"
  },
  {
    "name": "NextDecade Corporation",
    "symbol": "NEXT"
  },
  {
    "name": "Northfield",
    "symbol": "NFBK"
  },
  {
    "name": "New Fortress Energy LLC",
    "symbol": "NFE"
  },
  {
    "name": "Innovator Growth-100 Power Buffer ETF - February",
    "symbol": "NFEB"
  },
  {
    "name": "National Fuel Gas",
    "symbol": "NFG"
  },
  {
    "name": "New Found Gold Corp",
    "symbol": "NFGC"
  },
  {
    "name": "AllianzGI NFJ Dividend Interest & Premium Strategy Fund",
    "symbol": "NFJ"
  },
  {
    "name": "KURV YIELD PREMIUM STRATEGY NETFLIX (NFLX) ETF",
    "symbol": "NFLP"
  },
  {
    "name": "Virtus Newfleet Multi-Sector Bond ETF",
    "symbol": "NFLT"
  },
  {
    "name": "T-REX 2X LONG NFLX DAILY TARGET ETF",
    "symbol": "NFLU"
  },
  {
    "name": "Roundhill NFLX WeeklyPay ETF",
    "symbol": "NFLW"
  },
  {
    "name": "Netflix",
    "symbol": "NFLX"
  },
  {
    "name": "YIELDMAX NFLX OPTION INCOME STRATEGY ETF",
    "symbol": "NFLY"
  },
  {
    "name": "Infinite Acquisition Corp.",
    "symbol": "NFNT"
  },
  {
    "name": "Infinite Acquisition Corp.",
    "symbol": "NFNT.U"
  },
  {
    "name": "FlexShares STOXX Global Broad Infrastructure Index Fund",
    "symbol": "NFRA"
  },
  {
    "name": "First Trust India NIFTY 50 Equal Weight ETF",
    "symbol": "NFTY"
  },
  {
    "name": "Direxion Daily NFLX Bull 2X Shares",
    "symbol": "NFXL"
  },
  {
    "name": "Direxion Daily NFLX Bear 1X Shares",
    "symbol": "NFXS"
  },
  {
    "name": "ENPHYS ACQUISITION CORP. Warrant",
    "symbol": "NFYS.WS"
  },
  {
    "name": "Novagold Resources",
    "symbol": "NG"
  },
  {
    "name": "New Gold",
    "symbol": "NGD"
  },
  {
    "name": "National Grid PLC",
    "symbol": "NGG"
  },
  {
    "name": "NGL Energy Partners LP",
    "symbol": "NGL"
  },
  {
    "name": "NEUROGENE INC",
    "symbol": "NGNE"
  },
  {
    "name": "Natural Gas",
    "symbol": "NGS"
  },
  {
    "name": "Natural Grocers by Vitamin Cottage",
    "symbol": "NGVC"
  },
  {
    "name": "Ingevity",
    "symbol": "NGVT"
  },
  {
    "name": "National Healthcare",
    "symbol": "NHC"
  },
  {
    "name": "National Health Investors",
    "symbol": "NHI"
  },
  {
    "name": "Newhold Investment II Corp",
    "symbol": "NHIC"
  },
  {
    "name": "NewHold Investment Corp III",
    "symbol": "NHICU"
  },
  {
    "name": "Newhold Investment Corp",
    "symbol": "NHICW"
  },
  {
    "name": "NATIONAL HEALTHCARE PROPERTIES INC 7.375% CUM RED REP PFD STK SER A",
    "symbol": "NHPAP"
  },
  {
    "name": "NATIONAL HEALTHCARE PROPERTIES INC 7.125% CUM RED REP PFD STK SER B",
    "symbol": "NHPBP"
  },
  {
    "name": "Neuberger Berman High Yield Strategies",
    "symbol": "NHS"
  },
  {
    "name": "Natural Health Trends",
    "symbol": "NHTC"
  },
  {
    "name": "Nuveen High Yield Municipal Bond ETF",
    "symbol": "NHYM"
  },
  {
    "name": "NiSource",
    "symbol": "NI"
  },
  {
    "name": "Nicolet Bankshares Inc.",
    "symbol": "NIC"
  },
  {
    "name": "Nice Ltd",
    "symbol": "NICE"
  },
  {
    "name": "AllianzGI Equity & Convertible Income Fund",
    "symbol": "NIE"
  },
  {
    "name": "SPROTT NICKEL MINERS ETF",
    "symbol": "NIKL"
  },
  {
    "name": "Nuveen Select Maturities Municipal Fund",
    "symbol": "NIM"
  },
  {
    "name": "NiSource Inc.",
    "symbol": "NIMC"
  },
  {
    "name": "Nine Energy Service Inc.",
    "symbol": "NINE"
  },
  {
    "name": "NIO Inc.",
    "symbol": "NIO"
  },
  {
    "name": "NIOCORP DEVELOPMENTS LTD C/WTS 17/03/2028 (TO PUR COM)",
    "symbol": "NIOBW"
  },
  {
    "name": "NIP Group Inc.",
    "symbol": "NIPG"
  },
  {
    "name": "NIQ Global Intelligence",
    "symbol": "NIQ"
  },
  {
    "name": "NiSun International Enterprise Development Group Co., Ltd.",
    "symbol": "NISN"
  },
  {
    "name": "The Nightview Fund",
    "symbol": "NITE"
  },
  {
    "name": "N2OFF, Inc",
    "symbol": "NITO"
  },
  {
    "name": "Niu Technologies",
    "symbol": "NIU"
  },
  {
    "name": "NEWGENIVF GROUP LIMITED",
    "symbol": "NIVF"
  },
  {
    "name": "NEWGENIVF GROUP LIMITED C/WTS 15/07/2028 (TO PUR COM)",
    "symbol": "NIVFW"
  },
  {
    "name": "Research Affiliates Deletions ETF",
    "symbol": "NIXT"
  },
  {
    "name": "Nixxy",
    "symbol": "NIXX"
  },
  {
    "name": "Nixxy, Inc.",
    "symbol": "NIXXW"
  },
  {
    "name": "Innovator Growth-100 Power Buffer ETF - January",
    "symbol": "NJAN"
  },
  {
    "name": "Columbia US High Yield ETF",
    "symbol": "NJNK"
  },
  {
    "name": "New Jersey Resources",
    "symbol": "NJR"
  },
  {
    "name": "Innovator Growth-100 Power Buffer ETF - July",
    "symbol": "NJUL"
  },
  {
    "name": "Innovator Growth-100 Power Buffer ETF - June",
    "symbol": "NJUN"
  },
  {
    "name": "Nike",
    "symbol": "NKE"
  },
  {
    "name": "National Bankshares",
    "symbol": "NKSH"
  },
  {
    "name": "Nektar Therapeutics",
    "symbol": "NKTR"
  },
  {
    "name": "Nkarta",
    "symbol": "NKTX"
  },
  {
    "name": "Nuveen CA AMT-Tax Free Muni Income Fund",
    "symbol": "NKX"
  },
  {
    "name": "NL Industries Inc",
    "symbol": "NL"
  },
  {
    "name": "NET LEASE OFFICE PROPERTIES",
    "symbol": "NLOP"
  },
  {
    "name": "VanEck Uranium and Nuclear ETF",
    "symbol": "NLR"
  },
  {
    "name": "NLS Pharmaceutics Ltd.",
    "symbol": "NLSP"
  },
  {
    "name": "NLS Pharmaceutics Ltd. Warrant",
    "symbol": "NLSPW"
  },
  {
    "name": "Annaly Capital Management",
    "symbol": "NLY"
  },
  {
    "name": "Navios Maritime",
    "symbol": "NM"
  },
  {
    "name": "Nuveen Multi-Asset Income Fund",
    "symbol": "NMAI"
  },
  {
    "name": "Innovator Growth-100 Power Buffer ETF - March",
    "symbol": "NMAR"
  },
  {
    "name": "Newsmax Inc.",
    "symbol": "NMAX"
  },
  {
    "name": "Innovator Growth-100 Power Buffer ETF - May",
    "symbol": "NMAY"
  },
  {
    "name": "Simplify National Muni Bond ETF",
    "symbol": "NMB"
  },
  {
    "name": "Nuveen Municipal Credit Opportunities Fund",
    "symbol": "NMCO"
  },
  {
    "name": "New Mountain Finance",
    "symbol": "NMFC"
  },
  {
    "name": "NEW MOUNTAIN FINANCE CORPORATION 8.250% NOTES DUE 2028",
    "symbol": "NMFCZ"
  },
  {
    "name": "Nouveau Monde Graphite Inc.",
    "symbol": "NMG"
  },
  {
    "name": "Nuveen Municipal Income",
    "symbol": "NMI"
  },
  {
    "name": "NMI Holdings Inc",
    "symbol": "NMIH"
  },
  {
    "name": "Neuberger Berman MLP Income Fund Inc.",
    "symbol": "NML"
  },
  {
    "name": "Navios Maritime Partners LP",
    "symbol": "NMM"
  },
  {
    "name": "NMP Acquisition Corp.",
    "symbol": "NMPAU"
  },
  {
    "name": "Nomura",
    "symbol": "NMR"
  },
  {
    "name": "Neumora Therapeutics, Inc.",
    "symbol": "NMRA"
  },
  {
    "name": "Newmark Group Inc.",
    "symbol": "NMRK"
  },
  {
    "name": "Nuveen Minnesota Municipal Income Fund",
    "symbol": "NMS"
  },
  {
    "name": "Nuveen Massachusetts Premium Income Municipal Fund",
    "symbol": "NMT"
  },
  {
    "name": "NEUROONE MEDICAL TECH",
    "symbol": "NMTC"
  },
  {
    "name": "Nuveen Municipal High Income Opportunity Fund",
    "symbol": "NMZ"
  },
  {
    "name": "NextNav Inc.",
    "symbol": "NN"
  },
  {
    "name": "99 ACQUISITION GROUP INC",
    "symbol": "NNAG"
  },
  {
    "name": "99 ACQUISITION GROUP INC C/WTS 25/08/2028(TO PUR COM)",
    "symbol": "NNAGW"
  },
  {
    "name": "NEXTNAV INC C/WTS (TO PUR COM)",
    "symbol": "NNAVW"
  },
  {
    "name": "NN Inc",
    "symbol": "NNBR"
  },
  {
    "name": "Nano Dimension",
    "symbol": "NNDM"
  },
  {
    "name": "NANO Nuclear Energy Inc",
    "symbol": "NNE"
  },
  {
    "name": "Nelnet",
    "symbol": "NNI"
  },
  {
    "name": "NNN REIT INC",
    "symbol": "NNN"
  },
  {
    "name": "Anbio Biotechnology",
    "symbol": "NNNN"
  },
  {
    "name": "Innovator Growth-100 Power Buffer ETF - November",
    "symbol": "NNOV"
  },
  {
    "name": "Nano-X Imaging Ltd.",
    "symbol": "NNOX"
  },
  {
    "name": "NanoViricides",
    "symbol": "NNVC"
  },
  {
    "name": "Nuveen New York Municipal Value Fund",
    "symbol": "NNY"
  },
  {
    "name": "North American Energy Partners",
    "symbol": "NOA"
  },
  {
    "name": "Noah",
    "symbol": "NOAH"
  },
  {
    "name": "ProShares S&P 500 Aristocrats ETF",
    "symbol": "NOBL"
  },
  {
    "name": "Northrop Grumman",
    "symbol": "NOC"
  },
  {
    "name": "Innovator Growth-100 Power Buffer ETF - October",
    "symbol": "NOCT"
  },
  {
    "name": "VanEck Onchain Economy ETF",
    "symbol": "NODE"
  },
  {
    "name": "NI Holdings, Inc.",
    "symbol": "NODK"
  },
  {
    "name": "CO2 ENERGY TRANSITION CORP",
    "symbol": "NOEM"
  },
  {
    "name": "CO2 ENERGY TRANSITION CORP COM USD0.0001 15/10/2028 (SUB/RIGHTS)",
    "symbol": "NOEMR"
  },
  {
    "name": "CO2 Energy Transition Corp",
    "symbol": "NOEMU"
  },
  {
    "name": "CO2 ENERGY TRANSITION CORP C/WTS 23/10/2029 (TO PUR COM)",
    "symbol": "NOEMW"
  },
  {
    "name": "Northern Oil & Gas",
    "symbol": "NOG"
  },
  {
    "name": "Nokia Oyj",
    "symbol": "NOK"
  },
  {
    "name": "Nuveen Missouri Premium Income Municipal Fund",
    "symbol": "NOM"
  },
  {
    "name": "Nomad",
    "symbol": "NOMD"
  },
  {
    "name": "Global X MSCI Norway ETF",
    "symbol": "NORW"
  },
  {
    "name": "FiscalNote Holdings",
    "symbol": "NOTE"
  },
  {
    "name": "FiscalNote Holdings, Inc. C/WTS (TO PUR COM)",
    "symbol": "NOTE.WS"
  },
  {
    "name": "Inotiv, Inc.",
    "symbol": "NOTV"
  },
  {
    "name": "NOV Inc",
    "symbol": "NOV"
  },
  {
    "name": "FT Vest U.S. Equity Max Buffer ETF - November",
    "symbol": "NOVM"
  },
  {
    "name": "PGIM S&P 500 Buffer 12 ETF - November",
    "symbol": "NOVP"
  },
  {
    "name": "Novanta",
    "symbol": "NOVT"
  },
  {
    "name": "TrueShares Structured Outcome (November) ETF",
    "symbol": "NOVZ"
  },
  {
    "name": "ServiceNow",
    "symbol": "NOW"
  },
  {
    "name": "GraniteShares 2x Long NOW Daily ETF",
    "symbol": "NOWL"
  },
  {
    "name": "New Providence Acquisition Corp II",
    "symbol": "NPAB"
  },
  {
    "name": "New Providence Acquisition Corp II",
    "symbol": "NPABU"
  },
  {
    "name": "New Providence Acquisition Corp II Warrant",
    "symbol": "NPABW"
  },
  {
    "name": "New Providence Acquisition Corp III",
    "symbol": "NPAC"
  },
  {
    "name": "New Providence Acquisition Corp. III/Cayman",
    "symbol": "NPACU"
  },
  {
    "name": "NEW PROVIDENCE ACQUISITION CORP III C/WTS 24/04/2030(TO PUR COM)",
    "symbol": "NPACW"
  },
  {
    "name": "New Providence Acquisition Corp.",
    "symbol": "NPAUU"
  },
  {
    "name": "Northpointe Bancshares Inc.",
    "symbol": "NPB"
  },
  {
    "name": "NeuroPace Inc.",
    "symbol": "NPCE"
  },
  {
    "name": "Nuveen Core Plus Impact Fund",
    "symbol": "NPCT"
  },
  {
    "name": "Nuveen Variable Rate Preferred & Income Fund",
    "symbol": "NPFD"
  },
  {
    "name": "Nuveen Preferred and Income ETF",
    "symbol": "NPFI"
  },
  {
    "name": "National Presto",
    "symbol": "NPK"
  },
  {
    "name": "NPK International",
    "symbol": "NPKI"
  },
  {
    "name": "EnPro",
    "symbol": "NPO"
  },
  {
    "name": "Nuveen Virginia Premium Income Municipal Fund",
    "symbol": "NPV"
  },
  {
    "name": "NET Power",
    "symbol": "NPWR"
  },
  {
    "name": "NET POWER INC C/WTS 08/06/2028(TO PUR COM)",
    "symbol": "NPWR.WS"
  },
  {
    "name": "NASDAQ AlphaDEX Japan",
    "symbol": "NQDXJP"
  },
  {
    "name": "Global Market Composite",
    "symbol": "NQGM"
  },
  {
    "name": "NASDAQ Global Select Market Composite",
    "symbol": "NQGS"
  },
  {
    "name": "Nuveen Pennsylvania Investment Quality Municipal Fund",
    "symbol": "NQP"
  },
  {
    "name": "NORTHERN REVIVAL ACQUISITION CORPORATION",
    "symbol": "NRAC"
  },
  {
    "name": "NORTHERN REVIVAL ACQUISITION CORPORATION (1 CL A & 1/2 RED WT)",
    "symbol": "NRACU"
  },
  {
    "name": "NORTHERN REVIVAL ACQUISITION CORPORATION C/WTS 31/01/2028 (TO PUR COM)",
    "symbol": "NRACW"
  },
  {
    "name": "National Research",
    "symbol": "NRC"
  },
  {
    "name": "NerdWallet",
    "symbol": "NRDS"
  },
  {
    "name": "Nerdy",
    "symbol": "NRDY"
  },
  {
    "name": "NexPoint Real Estate Finance, Inc.",
    "symbol": "NREF"
  },
  {
    "name": "Xtrackers RREEF Global Natural Resources ETF",
    "symbol": "NRES"
  },
  {
    "name": "NRG Energy Inc",
    "symbol": "NRG"
  },
  {
    "name": "MicroSectors U.S. Big Oil Index -3x Inverse Leveraged ETN",
    "symbol": "NRGD"
  },
  {
    "name": "MicroSectors U.S. Big Oil 3X Leveraged ETNs",
    "symbol": "NRGU"
  },
  {
    "name": "Energy Vault Holdings, Inc.",
    "symbol": "NRGV"
  },
  {
    "name": "Northrim BanCorp",
    "symbol": "NRIM"
  },
  {
    "name": "Nurix Therapeutics",
    "symbol": "NRIX"
  },
  {
    "name": "Nuveen Insured New York Tax Free Advantage Municipal Fund",
    "symbol": "NRK"
  },
  {
    "name": "Neuberger Berman Real Estate Securities Income Fund Inc",
    "symbol": "NRO"
  },
  {
    "name": "Natural Resources Partners LP",
    "symbol": "NRP"
  },
  {
    "name": "AZTLAN NORTH AMERICA NEARSHORING STOCK SELECTION ETF",
    "symbol": "NRSH"
  },
  {
    "name": "Neurosense Therapeutics Ltd",
    "symbol": "NRSN"
  },
  {
    "name": "NeuroSense Therapeutics Equity Warrant Exp 9th Nov 2026 Warrant",
    "symbol": "NRSNW"
  },
  {
    "name": "North European Oil Royalty",
    "symbol": "NRT"
  },
  {
    "name": "National Rural Utilities Cooperative Finance Corp",
    "symbol": "NRUC"
  },
  {
    "name": "NRX Pharmaceuticals Inc.",
    "symbol": "NRXP"
  },
  {
    "name": "NRX Pharmaceuticals Inc. Warrant",
    "symbol": "NRXPW"
  },
  {
    "name": "Neuraxis, Inc.",
    "symbol": "NRXS"
  },
  {
    "name": "National Storage Affiliates",
    "symbol": "NSA"
  },
  {
    "name": "Norfolk Southern",
    "symbol": "NSC"
  },
  {
    "name": "Nuveen Sustainable Core ETF",
    "symbol": "NSCR"
  },
  {
    "name": "Innovator Growth-100 Power Buffer ETF - September",
    "symbol": "NSEP"
  },
  {
    "name": "NATIONAL SECURITY EMERGING MARKETS INDEX ETF",
    "symbol": "NSI"
  },
  {
    "name": "Insight Enterprises",
    "symbol": "NSIT"
  },
  {
    "name": "Insperity",
    "symbol": "NSP"
  },
  {
    "name": "InspireMD",
    "symbol": "NSPR"
  },
  {
    "name": "InspireMD Inc. Warrant 2022/03/14 11.5C",
    "symbol": "NSPRZ"
  },
  {
    "name": "NAPCO Security",
    "symbol": "NSSC"
  },
  {
    "name": "Northern Star Investment Corp. II",
    "symbol": "NSTB.U"
  },
  {
    "name": "NSTS Bancorp, Inc",
    "symbol": "NSTS"
  },
  {
    "name": "Nortech",
    "symbol": "NSYS"
  },
  {
    "name": "NetApp",
    "symbol": "NTAP"
  },
  {
    "name": "Bank of NT Butterfield & Son",
    "symbol": "NTB"
  },
  {
    "name": "Netclass Technology Inc.",
    "symbol": "NTCL"
  },
  {
    "name": "NetScout",
    "symbol": "NTCT"
  },
  {
    "name": "NetEase",
    "symbol": "NTES"
  },
  {
    "name": "Netgear",
    "symbol": "NTGR"
  },
  {
    "name": "NeOnc Technologies Holdings",
    "symbol": "NTHI"
  },
  {
    "name": "Northern",
    "symbol": "NTIC"
  },
  {
    "name": "Network-1",
    "symbol": "NTIP"
  },
  {
    "name": "Intellia Therapeutics",
    "symbol": "NTLA"
  },
  {
    "name": "Nutanix Inc.",
    "symbol": "NTNX"
  },
  {
    "name": "Nutrien Ltd.",
    "symbol": "NTR"
  },
  {
    "name": "Natera",
    "symbol": "NTRA"
  },
  {
    "name": "Nutriband Inc.",
    "symbol": "NTRB"
  },
  {
    "name": "NUTRIBAND INC C/WTS (TO PUR COM)",
    "symbol": "NTRBW"
  },
  {
    "name": "NextTrip, Inc.",
    "symbol": "NTRP"
  },
  {
    "name": "Northern",
    "symbol": "NTRS"
  },
  {
    "name": "Northern Trust Corp PFD",
    "symbol": "NTRSO"
  },
  {
    "name": "WisdomTree Emerging Markets Efficient Core Fund",
    "symbol": "NTSE"
  },
  {
    "name": "WisdomTree International Efficient Core Fund",
    "symbol": "NTSI"
  },
  {
    "name": "NetSTREIT Corp.",
    "symbol": "NTST"
  },
  {
    "name": "WisdomTree U.S. Efficient Core Fund",
    "symbol": "NTSX"
  },
  {
    "name": "NATUREX SA S/ADR",
    "symbol": "NTUXY"
  },
  {
    "name": "Netsol",
    "symbol": "NTWK"
  },
  {
    "name": "NEWBURY STREET II ACQUISITION CORP",
    "symbol": "NTWO"
  },
  {
    "name": "NEWBURY STR II ACQUISITION CORP UNIT 1 CL A ORD SHS & 1/2 RED WT",
    "symbol": "NTWOU"
  },
  {
    "name": "NEWBURY STR II ACQUISITION CORP C/WTS 23/10/2029 (TO PUR COM)",
    "symbol": "NTWOW"
  },
  {
    "name": "Natuzzi SPA",
    "symbol": "NTZ"
  },
  {
    "name": "Nu Holdings Ltd.",
    "symbol": "NU"
  },
  {
    "name": "Nuveen Enhanced Yield U.S. Aggregate Bond ETF",
    "symbol": "NUAG"
  },
  {
    "name": "Nuveen ESG U.S. Aggregate Bond ETF",
    "symbol": "NUBD"
  },
  {
    "name": "Nubia Brand International Equity Warrant Exp Date 16th Nov 2026 Warrant",
    "symbol": "NUBIW"
  },
  {
    "name": "Nuveen ESG International Developed Markets Equity ETF",
    "symbol": "NUDM"
  },
  {
    "name": "Nuveen ESG Dividend ETF",
    "symbol": "NUDV"
  },
  {
    "name": "Nucor",
    "symbol": "NUE"
  },
  {
    "name": "Nuveen ESG Emerging Markets Equity ETF",
    "symbol": "NUEM"
  },
  {
    "name": "Nuvee Growth Opportunities ETF",
    "symbol": "NUGO"
  },
  {
    "name": "Direxion Daily Gold Miners Index Bull 2X Shares",
    "symbol": "NUGT"
  },
  {
    "name": "Nuveen ESG High Yield Corporate Bond ETF",
    "symbol": "NUHY"
  },
  {
    "name": "Nukkleus",
    "symbol": "NUKK"
  },
  {
    "name": "NUKKLEUS INC C/WTS 22/12/2028 (TO PUR COM)",
    "symbol": "NUKKW"
  },
  {
    "name": "Range Nuclear Renaissance Index ETF",
    "symbol": "NUKZ"
  },
  {
    "name": "Nuveen ESG Large-Cap ETF",
    "symbol": "NULC"
  },
  {
    "name": "Nuveen ESG Large-Cap Growth ETF",
    "symbol": "NULG"
  },
  {
    "name": "Nuveen ESG Large-Cap Value ETF",
    "symbol": "NULV"
  },
  {
    "name": "Nuveen ESG Mid-Cap Growth ETF",
    "symbol": "NUMG"
  },
  {
    "name": "Nuveen Investment Grade Municipal Bond ETF",
    "symbol": "NUMI"
  },
  {
    "name": "Nuveen ESG Mid-Cap Value ETF",
    "symbol": "NUMV"
  },
  {
    "name": "Nuveen Short-Term REIT ETF",
    "symbol": "NURE"
  },
  {
    "name": "NeuroMetrix",
    "symbol": "NURO"
  },
  {
    "name": "Nu Skin Enterprises",
    "symbol": "NUS"
  },
  {
    "name": "Nuveen ESG 1-5 Year U.S. Aggregate Bond ETF",
    "symbol": "NUSA"
  },
  {
    "name": "Nuveen Ultra Short Income ETF",
    "symbol": "NUSB"
  },
  {
    "name": "Nuveen ESG Small-Cap ETF",
    "symbol": "NUSC"
  },
  {
    "name": "Nusatrip Incorporated",
    "symbol": "NUTR"
  },
  {
    "name": "Nutex Health Inc",
    "symbol": "NUTX"
  },
  {
    "name": "Nuveen Municipal Value Fund",
    "symbol": "NUV"
  },
  {
    "name": "Nuvation Bio, Inc.",
    "symbol": "NUVB"
  },
  {
    "name": "Nuvation Bio, Inc. Warrant",
    "symbol": "NUVB.WS"
  },
  {
    "name": "Nuvalent, Inc.",
    "symbol": "NUVL"
  },
  {
    "name": "Nuveen AMT-Free Municipal Value Fund",
    "symbol": "NUW"
  },
  {
    "name": "Nuwellis, Inc.",
    "symbol": "NUWE"
  },
  {
    "name": "Nova Minerals Ltd.",
    "symbol": "NVA"
  },
  {
    "name": "NorthView Acquisition Corp",
    "symbol": "NVACU"
  },
  {
    "name": "NOVA MINERALS LTD C/WT EXP 24/07/2029 (TO PUR COM)",
    "symbol": "NVAWW"
  },
  {
    "name": "Novavax",
    "symbol": "NVAX"
  },
  {
    "name": "Allianzim U.S. Large Cap Buffer10 Nov ETF",
    "symbol": "NVBT"
  },
  {
    "name": "AllianzIM U.S. Equity Buffer15 Uncapped Nov ETF",
    "symbol": "NVBU"
  },
  {
    "name": "Allianzim U.S. Large Cap Buffer20 Nov ETF",
    "symbol": "NVBW"
  },
  {
    "name": "NovoCure",
    "symbol": "NVCR"
  },
  {
    "name": "Nuvectis Pharma, Inc.",
    "symbol": "NVCT"
  },
  {
    "name": "GraniteShares 2x Short NVDA Daily ETF",
    "symbol": "NVD"
  },
  {
    "name": "NVIDIA",
    "symbol": "NVDA"
  },
  {
    "name": "Direxion Daily NVDA Bear 1X Shares",
    "symbol": "NVDD"
  },
  {
    "name": "Leverage Shares 2X Long NVDA Daily ETF",
    "symbol": "NVDG"
  },
  {
    "name": "GraniteShares 2x Long NVDA Daily ETF",
    "symbol": "NVDL"
  },
  {
    "name": "T-Rex 2X Inverse NVIDIA Daily Target ETF",
    "symbol": "NVDQ"
  },
  {
    "name": "Tradr 1.5X Short NVDA Daily ETF",
    "symbol": "NVDS"
  },
  {
    "name": "Direxion Daily NVDA Bull 2X Shares",
    "symbol": "NVDU"
  },
  {
    "name": "ROUNDHILL NVDA WEEKLYPAY ETF",
    "symbol": "NVDW"
  },
  {
    "name": "T-REX 2X LONG NVIDIA DAILY TARGET ETF",
    "symbol": "NVDX"
  },
  {
    "name": "YIELDMAX NVDA OPTION INCOME STRATEGY ETF",
    "symbol": "NVDY"
  },
  {
    "name": "NVE Corp",
    "symbol": "NVEC"
  },
  {
    "name": "NV5 Global",
    "symbol": "NVEE"
  },
  {
    "name": "Nova Lifestyle",
    "symbol": "NVFY"
  },
  {
    "name": "Nuveen Enhanced AMT-Free Municipal Credit Opportunities Fund",
    "symbol": "NVG"
  },
  {
    "name": "Navigator",
    "symbol": "NVGS"
  },
  {
    "name": "REX NVDA Growth & Income ETF",
    "symbol": "NVII"
  },
  {
    "name": "Horizon Kinetics Energy and Remediation ETF",
    "symbol": "NVIR"
  },
  {
    "name": "Novelis",
    "symbol": "NVL"
  },
  {
    "name": "Nova Ltd",
    "symbol": "NVMI"
  },
  {
    "name": "Nvni Group Limited",
    "symbol": "NVNI"
  },
  {
    "name": "Nvni Group Equity Warrant Exp 1 November 2028",
    "symbol": "NVNIW"
  },
  {
    "name": "enVVeno Medical Corp.",
    "symbol": "NVNO"
  },
  {
    "name": "Novo-Nordisk A/S",
    "symbol": "NVO"
  },
  {
    "name": "Novo Nordisk A/S (B Shares) ADRhedged",
    "symbol": "NVOH"
  },
  {
    "name": "Defiance Daily Target 2X Long NVO ETF",
    "symbol": "NVOX"
  },
  {
    "name": "NVR Inc",
    "symbol": "NVR"
  },
  {
    "name": "Enviri Corporation",
    "symbol": "NVRI"
  },
  {
    "name": "Nevro",
    "symbol": "NVRO"
  },
  {
    "name": "Novartis AG",
    "symbol": "NVS"
  },
  {
    "name": "Envista Holdings",
    "symbol": "NVST"
  },
  {
    "name": "nVent Electric plc",
    "symbol": "NVT"
  },
  {
    "name": "Navitas Semiconductor Corp",
    "symbol": "NVTS"
  },
  {
    "name": "Navitas Semiconductor Corp Warrant  2022/10/19 11.5C",
    "symbol": "NVTSW"
  },
  {
    "name": "Nuvve Holding Corp.",
    "symbol": "NVVE"
  },
  {
    "name": "Nuvve Holding Corp. Warrant",
    "symbol": "NVVEW"
  },
  {
    "name": "Roundhill NVDA WeeklyPay ETF",
    "symbol": "NVW"
  },
  {
    "name": "NOVONIX",
    "symbol": "NVX"
  },
  {
    "name": "GraniteShares YieldBOOST NVDA ETF",
    "symbol": "NVYY"
  },
  {
    "name": "Northwest Bancshares",
    "symbol": "NWBI"
  },
  {
    "name": "NorthWestern",
    "symbol": "NWE"
  },
  {
    "name": "Norwood",
    "symbol": "NWFL"
  },
  {
    "name": "NatWest Group",
    "symbol": "NWG"
  },
  {
    "name": "Nature Wood Group Limited",
    "symbol": "NWGL"
  },
  {
    "name": "New Home",
    "symbol": "NWHM"
  },
  {
    "name": "Newell",
    "symbol": "NWL"
  },
  {
    "name": "Nuveen Winslow Large-Cap Growth ESG ETF",
    "symbol": "NWLG"
  },
  {
    "name": "Northwest Natural Gas",
    "symbol": "NWN"
  },
  {
    "name": "NWPX Infrastructure",
    "symbol": "NWPX"
  },
  {
    "name": "News",
    "symbol": "NWS"
  },
  {
    "name": "News Corp",
    "symbol": "NWSA"
  },
  {
    "name": "Newton Golf Company, Inc.",
    "symbol": "NWTG"
  },
  {
    "name": "NWTN Inc",
    "symbol": "NWTN"
  },
  {
    "name": "NWTN INC C/WTS 31/12/2027 (TO PUR COM)",
    "symbol": "NWTNW"
  },
  {
    "name": "Quanex Building",
    "symbol": "NX"
  },
  {
    "name": "Nuveen California Select Tax-Free Income Portfolio",
    "symbol": "NXC"
  },
  {
    "name": "Nextdoor Holdings",
    "symbol": "NXDR"
  },
  {
    "name": "NexPoint Credit Strategies Fund",
    "symbol": "NXDT"
  },
  {
    "name": "Nexgen Energy Ltd.",
    "symbol": "NXE"
  },
  {
    "name": "NXG NextGen Infrastructure Income Fund",
    "symbol": "NXG"
  },
  {
    "name": "NXG NextGen Infrastructure Income Fund",
    "symbol": "NXG-R"
  },
  {
    "name": "NXG NEXTGEN INFRASTRUCTURE INCM FD COM USD0.001 13/08/2025 (SUBS/RTS)",
    "symbol": "NXG.RT"
  },
  {
    "name": "NEXGEL, INC.",
    "symbol": "NXGL"
  },
  {
    "name": "NexGel Equity Warrant Exp 17th Dec 2026 Warrant",
    "symbol": "NXGLW"
  },
  {
    "name": "Nuveen New Jersey Dividend Advantage Municipal Fund",
    "symbol": "NXJ"
  },
  {
    "name": "Nexalin Technology, Inc.",
    "symbol": "NXL"
  },
  {
    "name": "NEXALIN TECHNOLOGY INC C/WTS (TO PUR COM)",
    "symbol": "NXLIW"
  },
  {
    "name": "Nuveen New York Select Tax-Free Income Fund",
    "symbol": "NXN"
  },
  {
    "name": "Nuveen Select Tax-Free Income Portfolio",
    "symbol": "NXP"
  },
  {
    "name": "NXP Semiconductors NV",
    "symbol": "NXPI"
  },
  {
    "name": "NextPlat",
    "symbol": "NXPL"
  },
  {
    "name": "NextPlat Corp.",
    "symbol": "NXPLW"
  },
  {
    "name": "NexPoint",
    "symbol": "NXRT"
  },
  {
    "name": "Nexstar Broadcasting",
    "symbol": "NXST"
  },
  {
    "name": "NEXTracker Inc",
    "symbol": "NXT"
  },
  {
    "name": "Nextcure Inc.",
    "symbol": "NXTC"
  },
  {
    "name": "Axs Green Alpha ETF",
    "symbol": "NXTE"
  },
  {
    "name": "First Trust Indxx NextG ETF",
    "symbol": "NXTG"
  },
  {
    "name": "Simplify Next Intangible Core Index ETF",
    "symbol": "NXTI"
  },
  {
    "name": "Next Technology",
    "symbol": "NXTT"
  },
  {
    "name": "Nxu Inc",
    "symbol": "NXU"
  },
  {
    "name": "NextNRG Inc.",
    "symbol": "NXXT"
  },
  {
    "name": "Nayax Ltd",
    "symbol": "NYAX"
  },
  {
    "name": "American Strategic Investment",
    "symbol": "NYC"
  },
  {
    "name": "iShares New York Muni Bond ETF",
    "symbol": "NYF"
  },
  {
    "name": "New York Mortgage",
    "symbol": "NYMT"
  },
  {
    "name": "NEW YORK MORTGAGE TRUST INC 9.125% NTS 01/04/25 USD25",
    "symbol": "NYMTG"
  },
  {
    "name": "NEW YORK MORTGAGE TRUST INC 9.875% NTS 01/10/2030 USD25",
    "symbol": "NYMTH"
  },
  {
    "name": "NEW YORK MORTGAGE TRUST INC 9.125% NTS 07/01/29 USD25",
    "symbol": "NYMTI"
  },
  {
    "name": "New York Mortgage Trust Inc",
    "symbol": "NYMTL"
  },
  {
    "name": "New York Mortgage",
    "symbol": "NYMTM"
  },
  {
    "name": "New York Mortgage Trust Inc",
    "symbol": "NYMTN"
  },
  {
    "name": "New York Mortgage",
    "symbol": "NYMTO"
  },
  {
    "name": "New York Mortgage Trust Inc",
    "symbol": "NYMTZ"
  },
  {
    "name": "NYSE",
    "symbol": "NYSE"
  },
  {
    "name": "New York Times",
    "symbol": "NYT"
  },
  {
    "name": "NYIAX, Inc.",
    "symbol": "NYX"
  },
  {
    "name": "Nyxoah SA",
    "symbol": "NYXH"
  },
  {
    "name": "SPDR MSCI ACWI Climate Paris Aligned ETF",
    "symbol": "NZAC"
  },
  {
    "name": "Nuveen Enhanced Municipal Credit Opportunities Fund",
    "symbol": "NZF"
  },
  {
    "name": "SPDR MSCI USA Climate Paris Aligned ETF",
    "symbol": "NZUS"
  },
  {
    "name": "Realty Income",
    "symbol": "O"
  },
  {
    "name": "OmniAb, Inc.",
    "symbol": "OABI"
  },
  {
    "name": "OMNIAB INC C/WTS (TO PUR COM)",
    "symbol": "OABIW"
  },
  {
    "name": "OAKTREE ACQUISITION CORP III LIFE S",
    "symbol": "OACC"
  },
  {
    "name": "Oaktree Acquisition Corp. III",
    "symbol": "OACCU"
  },
  {
    "name": "OAKTREE ACQUISITION CORP III LIFE S C/WTS 01/09/2031",
    "symbol": "OACCW"
  },
  {
    "name": "ONEASCENT CORE PLUS BOND ETF",
    "symbol": "OACP"
  },
  {
    "name": "OneAscent Emerging Markets ETF",
    "symbol": "OAEM"
  },
  {
    "name": "OneAscent International Equity ETF",
    "symbol": "OAIM"
  },
  {
    "name": "Oakmark U.S. Large Cap ETF",
    "symbol": "OAKM"
  },
  {
    "name": "Oak Woods Acquisition Corp",
    "symbol": "OAKU"
  },
  {
    "name": "Oak Woods Acquisition Corp",
    "symbol": "OAKUR"
  },
  {
    "name": "Oak Woods Acquisition Corp.",
    "symbol": "OAKUU"
  },
  {
    "name": "OAK WOODS ACQUISITION CORPORATION C/WTS (TO PUR COM)",
    "symbol": "OAKUW"
  },
  {
    "name": "OneAscent Large Cap Core ETF",
    "symbol": "OALC"
  },
  {
    "name": "YIELDMAX INNOVATION OPTION INCOME STRATEGY ETF",
    "symbol": "OARK"
  },
  {
    "name": "OneAscent Small Cap Core ETF",
    "symbol": "OASC"
  },
  {
    "name": "Oxley Bridge Acquisition Ltd.",
    "symbol": "OBAU"
  },
  {
    "name": "Oxley Bridge Acquisition Ltd",
    "symbol": "OBAWU"
  },
  {
    "name": "Blue Owl Capital Corporation",
    "symbol": "OBDC"
  },
  {
    "name": "Obsidian Energy Ltd.",
    "symbol": "OBE"
  },
  {
    "name": "US TREASURY 12 MONTH BILL ETF",
    "symbol": "OBIL"
  },
  {
    "name": "Orchestra BioMed",
    "symbol": "OBIO"
  },
  {
    "name": "Origin Bancorp",
    "symbol": "OBK"
  },
  {
    "name": "Oblong, Inc.",
    "symbol": "OBLG"
  },
  {
    "name": "SPDR Loomis Sayles Opportunistic Bond ETF",
    "symbol": "OBND"
  },
  {
    "name": "KraneShares MSCI One Belt One Road Index ETF",
    "symbol": "OBOR"
  },
  {
    "name": "Orange County Bancorp Inc",
    "symbol": "OBT"
  },
  {
    "name": "Owens-Corning",
    "symbol": "OC"
  },
  {
    "name": "Optical",
    "symbol": "OCC"
  },
  {
    "name": "OFS Credit Company, Inc.",
    "symbol": "OCCI"
  },
  {
    "name": "OFS Credit Corporation Series F Preferred",
    "symbol": "OCCIM"
  },
  {
    "name": "OFS Credit Company, Inc",
    "symbol": "OCCIN"
  },
  {
    "name": "OFS Credit Company, Inc",
    "symbol": "OCCIO"
  },
  {
    "name": "OceanFirst",
    "symbol": "OCFC"
  },
  {
    "name": "OceanFirst Financial Corp",
    "symbol": "OCFCP"
  },
  {
    "name": "Otter Creek Focus Strategy ETF",
    "symbol": "OCFS"
  },
  {
    "name": "OneConnect Financial Technology Co., Ltd.",
    "symbol": "OCFT"
  },
  {
    "name": "Oriental Culture Holding LTD",
    "symbol": "OCG"
  },
  {
    "name": "Ocugen",
    "symbol": "OCGN"
  },
  {
    "name": "ClearShares OCIO ETF",
    "symbol": "OCIO"
  },
  {
    "name": "Oculis",
    "symbol": "OCS"
  },
  {
    "name": "OCULIS HOLDING AG C/WTS 02/03/2028 (TO PUR ORD)",
    "symbol": "OCSAW"
  },
  {
    "name": "Oaktree Specialty Lending Corp",
    "symbol": "OCSL"
  },
  {
    "name": "INNOVATOR PREMIUM INCOME 10 BARRIER ETF - OCTOBER",
    "symbol": "OCTD"
  },
  {
    "name": "INNOVATOR PREMIUM INCOME 20 BARRIER ETF - OCTOBER",
    "symbol": "OCTH"
  },
  {
    "name": "INNOVATOR PREMIUM INCOME 30 BARRIER ETF - OCTOBER",
    "symbol": "OCTJ"
  },
  {
    "name": "FT Vest U.S. Equity Max Buffer ETF - October",
    "symbol": "OCTM"
  },
  {
    "name": "Eightco Holdings",
    "symbol": "OCTO"
  },
  {
    "name": "PGIM S&P 500 Buffer 12 ETF - October",
    "symbol": "OCTP"
  },
  {
    "name": "INNOVATOR PREMIUM INCOME 40 BARRIER ETF - OCTOBER",
    "symbol": "OCTQ"
  },
  {
    "name": "AllianzIM U.S. Large Cap Buffer10 Oct ETF",
    "symbol": "OCTT"
  },
  {
    "name": "AllianzIM U.S. Equity Buffer15 Uncapped Oct ETF",
    "symbol": "OCTU"
  },
  {
    "name": "ALLIANZIM U.S. LARGE CAP BUFFER20 OCT ETF",
    "symbol": "OCTW"
  },
  {
    "name": "TrueShares Structured Outcome (October) ETF",
    "symbol": "OCTZ"
  },
  {
    "name": "Ocular Therapeutix",
    "symbol": "OCUL"
  },
  {
    "name": "Oil-Dri Corp of America",
    "symbol": "ODC"
  },
  {
    "name": "ODDITY Tech Ltd.",
    "symbol": "ODD"
  },
  {
    "name": "Pacer BlueStar Digital Entertainment ETF",
    "symbol": "ODDS"
  },
  {
    "name": "Old Dominion Freight Lines",
    "symbol": "ODFL"
  },
  {
    "name": "Obra Defensive High Yield ETF",
    "symbol": "ODHY"
  },
  {
    "name": "The ODP",
    "symbol": "ODP"
  },
  {
    "name": "Osisko Development Corp",
    "symbol": "ODV"
  },
  {
    "name": "Osisko Development Equity Warrant Exp 27 May 2027",
    "symbol": "ODVWZ"
  },
  {
    "name": "Odysight.ai Inc.",
    "symbol": "ODYS"
  },
  {
    "name": "Orion Engineered Carbons SA",
    "symbol": "OEC"
  },
  {
    "name": "iShares S&P 100 ETF",
    "symbol": "OEF"
  },
  {
    "name": "Orion",
    "symbol": "OESX"
  },
  {
    "name": "ALPS O'Shares Europe Quality Dividend ETF",
    "symbol": "OEUR"
  },
  {
    "name": "S&P 100",
    "symbol": "OEX"
  },
  {
    "name": "OFA Group",
    "symbol": "OFAL"
  },
  {
    "name": "OFG Bancorp",
    "symbol": "OFG"
  },
  {
    "name": "Orthofix International NV",
    "symbol": "OFIX"
  },
  {
    "name": "Omega Flex",
    "symbol": "OFLX"
  },
  {
    "name": "OFS Capital",
    "symbol": "OFS"
  },
  {
    "name": "Ofs Capital Corporation",
    "symbol": "OFSSH"
  },
  {
    "name": "OFS Capital Corp",
    "symbol": "OFSSO"
  },
  {
    "name": "Empire State Realty OP LP",
    "symbol": "OGCP"
  },
  {
    "name": "OGE Energy Corp",
    "symbol": "OGE"
  },
  {
    "name": "Oragenics",
    "symbol": "OGEN"
  },
  {
    "name": "ORGANIGRAM HOLD",
    "symbol": "OGI"
  },
  {
    "name": "ALPS O'Shares Global Internet Giants ETF",
    "symbol": "OGIG"
  },
  {
    "name": "Organon & Co",
    "symbol": "OGN"
  },
  {
    "name": "ONE Gas",
    "symbol": "OGS"
  },
  {
    "name": "Obra High Grade Structured Products ETF",
    "symbol": "OGSP"
  },
  {
    "name": "Omega Healthcare Investors",
    "symbol": "OHI"
  },
  {
    "name": "Owens-Illinois",
    "symbol": "OI"
  },
  {
    "name": "Invesco Municipal Income Opportunities Trust",
    "symbol": "OIA"
  },
  {
    "name": "VanEck Oil Services ETF",
    "symbol": "OIH"
  },
  {
    "name": "Oceaneering",
    "symbol": "OII"
  },
  {
    "name": "AccuShares S&P GSCI Crude Oil Excess Return Down Shares",
    "symbol": "OILD"
  },
  {
    "name": "ProShares K-1 Free Crude Oil ETF",
    "symbol": "OILK"
  },
  {
    "name": "Texas Oil Index ETF",
    "symbol": "OILT"
  },
  {
    "name": "ProShares UltraPro 3x Crude Oil ETF",
    "symbol": "OILU"
  },
  {
    "name": "Oil States",
    "symbol": "OIS"
  },
  {
    "name": "ONEOK Inc",
    "symbol": "OKE"
  },
  {
    "name": "Defiance Daily Target 2X Long OKLO ETF",
    "symbol": "OKLL"
  },
  {
    "name": "Oklo Inc.",
    "symbol": "OKLO"
  },
  {
    "name": "Okta Inc.",
    "symbol": "OKTA"
  },
  {
    "name": "OnKure Therapeutics, Inc.",
    "symbol": "OKUR"
  },
  {
    "name": "OKYO Pharma Limited",
    "symbol": "OKYO"
  },
  {
    "name": "OLB Group Inc",
    "symbol": "OLB"
  },
  {
    "name": "The Long-Term Care ETF",
    "symbol": "OLD"
  },
  {
    "name": "Universal Display",
    "symbol": "OLED"
  },
  {
    "name": "Ollie's Bargain Outlet",
    "symbol": "OLLI"
  },
  {
    "name": "Olema Pharmaceuticals, Inc.",
    "symbol": "OLMA"
  },
  {
    "name": "Olin",
    "symbol": "OLN"
  },
  {
    "name": "Olo Inc.",
    "symbol": "OLO"
  },
  {
    "name": "One Liberty Properties",
    "symbol": "OLP"
  },
  {
    "name": "Olaplex Holdings, Inc.",
    "symbol": "OLPX"
  },
  {
    "name": "Outset Medical Inc.",
    "symbol": "OM"
  },
  {
    "name": "Grupo Aeroportuario del Centro Norte SAB de CV",
    "symbol": "OMAB"
  },
  {
    "name": "VistaShares Target 15 Berkshire Select Income ETF",
    "symbol": "OMAH"
  },
  {
    "name": "Omnicom",
    "symbol": "OMC"
  },
  {
    "name": "Old Market Capital Corporation",
    "symbol": "OMCC"
  },
  {
    "name": "Omnicell",
    "symbol": "OMCL"
  },
  {
    "name": "Omada Health",
    "symbol": "OMDA"
  },
  {
    "name": "Omeros",
    "symbol": "OMER"
  },
  {
    "name": "Odyssey Marine Exploration",
    "symbol": "OMEX"
  },
  {
    "name": "OneMain",
    "symbol": "OMF"
  },
  {
    "name": "Invesco Russell 1000 Dynamic Multifactor ETF",
    "symbol": "OMFL"
  },
  {
    "name": "Invesco Russell 2000 Dynamic Multifactor ETF",
    "symbol": "OMFS"
  },
  {
    "name": "Ohmyhome Ltd",
    "symbol": "OMH"
  },
  {
    "name": "Owens & Minor",
    "symbol": "OMI"
  },
  {
    "name": "OMS Energy Technologies, Inc.",
    "symbol": "OMSE"
  },
  {
    "name": "ON Semiconductor",
    "symbol": "ON"
  },
  {
    "name": "Old National",
    "symbol": "ONB"
  },
  {
    "name": "Old National Bancorp",
    "symbol": "ONBPO"
  },
  {
    "name": "Old National Bancorp",
    "symbol": "ONBPP"
  },
  {
    "name": "BEIGENE LTD SPON ADS EACH REPR 13 ORD SHS",
    "symbol": "ONC"
  },
  {
    "name": "1RT Acquisition Corp",
    "symbol": "ONCHU"
  },
  {
    "name": "Onconetix Inc.",
    "symbol": "ONCO"
  },
  {
    "name": "Oncternal Therapeutics, Inc.",
    "symbol": "ONCT"
  },
  {
    "name": "Oncolytics Biotech Inc",
    "symbol": "ONCY"
  },
  {
    "name": "ProShares On-Demand ETF",
    "symbol": "OND"
  },
  {
    "name": "Sushi Ginza Onodera, Inc",
    "symbol": "ONDR"
  },
  {
    "name": "Ondas Holdings Inc.",
    "symbol": "ONDS"
  },
  {
    "name": "OneConstruction Group Ltd",
    "symbol": "ONEG"
  },
  {
    "name": "SPDR Russell 1000 Momentum Focus ETF",
    "symbol": "ONEO"
  },
  {
    "name": "Fidelity NASDAQ Composite Index ETF",
    "symbol": "ONEQ"
  },
  {
    "name": "SPDR Russell 1000 Low Volatility Focus ETF",
    "symbol": "ONEV"
  },
  {
    "name": "OneWater Marine Inc.",
    "symbol": "ONEW"
  },
  {
    "name": "SPDR Russell 1000 Yield Focus ETF",
    "symbol": "ONEY"
  },
  {
    "name": "TrueShares Seasonality Laddered Buffered ETF",
    "symbol": "ONEZ"
  },
  {
    "name": "Onfolio Holdings, Inc",
    "symbol": "ONFO"
  },
  {
    "name": "Onfolio Holdings, Inc Warrant",
    "symbol": "ONFOW"
  },
  {
    "name": "Onity Group Inc.",
    "symbol": "ONIT"
  },
  {
    "name": "Orion Properties Inc",
    "symbol": "ONL"
  },
  {
    "name": "ProShares Online Retail ETF",
    "symbol": "ONLN"
  },
  {
    "name": "OneMedNet",
    "symbol": "ONMD"
  },
  {
    "name": "ONEMEDNET CORP C/WTS 07/11/2028 (TO PUR COM)",
    "symbol": "ONMDW"
  },
  {
    "name": "Global X Adaptive U.S. Risk Management ETF",
    "symbol": "ONOF"
  },
  {
    "name": "On Holding AG",
    "symbol": "ONON"
  },
  {
    "name": "ON24, Inc.",
    "symbol": "ONTF"
  },
  {
    "name": "Onto Innovation Inc.",
    "symbol": "ONTO"
  },
  {
    "name": "Onyx Acquisition Co I",
    "symbol": "ONYX"
  },
  {
    "name": "Onyx Acquisition Co I",
    "symbol": "ONYXU"
  },
  {
    "name": "Onyx Acquisition Co I Warrant",
    "symbol": "ONYXW"
  },
  {
    "name": "Ooma",
    "symbol": "OOMA"
  },
  {
    "name": "One+One Bitcoin and Ether ETF",
    "symbol": "OOQB"
  },
  {
    "name": "One+One S&P 500 and Bitcoin ETF",
    "symbol": "OOSB"
  },
  {
    "name": "Obra Opportunistic Structured Products ETF",
    "symbol": "OOSP"
  },
  {
    "name": "Oceanpal Inc",
    "symbol": "OP"
  },
  {
    "name": "Offerpad Solutions",
    "symbol": "OPAD"
  },
  {
    "name": "Offerpad Solutions Warrant",
    "symbol": "OPAD.WS"
  },
  {
    "name": "OPAL Fuels Inc.",
    "symbol": "OPAL"
  },
  {
    "name": "OP Bancorp",
    "symbol": "OPBK"
  },
  {
    "name": "Option Care Health Inc",
    "symbol": "OPCH"
  },
  {
    "name": "Opendoor Technologies Inc",
    "symbol": "OPEN"
  },
  {
    "name": "ClearShares Ultra-Short Maturity ETF",
    "symbol": "OPER"
  },
  {
    "name": "OppFi Inc.",
    "symbol": "OPFI"
  },
  {
    "name": "OppFi Inc. Warrant 2027/07/20 11.5C",
    "symbol": "OPFI.WS"
  },
  {
    "name": "OptimumBank",
    "symbol": "OPHC"
  },
  {
    "name": "Office Properties Income Trust",
    "symbol": "OPI"
  },
  {
    "name": "Office Properties Income Trust",
    "symbol": "OPINL"
  },
  {
    "name": "OPKO Health",
    "symbol": "OPK"
  },
  {
    "name": "Old Point",
    "symbol": "OPOF"
  },
  {
    "name": "RiverNorth/DoubleLine Strategic Opportunity Fund, Inc.",
    "symbol": "OPP"
  },
  {
    "name": "RIVERNORTH/DOUBLELINE STRG OPP FD 4.75% SERIES B CUMULATIVE PFD STK USD25",
    "symbol": "OPP-B"
  },
  {
    "name": "RIVERNORTH DOUBLELINE STRGIC OPP FD 6.00% SERIES C TERM PREFERRED STOCK",
    "symbol": "OPP.PRC"
  },
  {
    "name": "WisdomTree European Opportunities Fund",
    "symbol": "OPPE"
  },
  {
    "name": "WisdomTree Japan Opportunities Fund",
    "symbol": "OPPJ"
  },
  {
    "name": "Opera",
    "symbol": "OPRA"
  },
  {
    "name": "Oportun Financial Corp",
    "symbol": "OPRT"
  },
  {
    "name": "OptimizeRx Corporation",
    "symbol": "OPRX"
  },
  {
    "name": "Opthea Ltd",
    "symbol": "OPT"
  },
  {
    "name": "Ocean Power",
    "symbol": "OPTT"
  },
  {
    "name": "Syntec Optics Holdings, Inc.",
    "symbol": "OPTX"
  },
  {
    "name": "SYNTEC OPTICS HLDGS INC C/WTS 07/11/2028 (TO PUR COM)",
    "symbol": "OPTXW"
  },
  {
    "name": "Optimize Strategy Index Etf",
    "symbol": "OPTZ"
  },
  {
    "name": "Optex Systems Holdings, Inc.",
    "symbol": "OPXS"
  },
  {
    "name": "Oppenheimer",
    "symbol": "OPY"
  },
  {
    "name": "Osisko Gold Royalties",
    "symbol": "OR"
  },
  {
    "name": "Ormat",
    "symbol": "ORA"
  },
  {
    "name": "Orchid Island Capital",
    "symbol": "ORC"
  },
  {
    "name": "Oracle",
    "symbol": "ORCL"
  },
  {
    "name": "DEFIANCE DAILY TARGET 2X LONG ORCL ETF",
    "symbol": "ORCX"
  },
  {
    "name": "Origin Materials Inc.",
    "symbol": "ORGN"
  },
  {
    "name": "Origin Materials Inc.",
    "symbol": "ORGNW"
  },
  {
    "name": "Organogenesis Holdings Inc",
    "symbol": "ORGO"
  },
  {
    "name": "Old Republic",
    "symbol": "ORI"
  },
  {
    "name": "Orion Biotech Opportunities Corp.",
    "symbol": "ORIACU"
  },
  {
    "name": "Oric Pharmaceuticals Inc.",
    "symbol": "ORIC"
  },
  {
    "name": "Origin Investment Corp I",
    "symbol": "ORIQU"
  },
  {
    "name": "ORIENTAL RISE HOLDINGS LIMITED",
    "symbol": "ORIS"
  },
  {
    "name": "ORUKA THERAPEUTICS INC",
    "symbol": "ORKA"
  },
  {
    "name": "OrangeKloud Technology Inc.",
    "symbol": "ORKT"
  },
  {
    "name": "Orla Mining Ltd",
    "symbol": "ORLA"
  },
  {
    "name": "O'Reilly",
    "symbol": "ORLY"
  },
  {
    "name": "Oramed Pharmaceuticals",
    "symbol": "ORMP"
  },
  {
    "name": "Orion",
    "symbol": "ORN"
  },
  {
    "name": "Militia Long/Short Equity ETF",
    "symbol": "ORR"
  },
  {
    "name": "Orrstown",
    "symbol": "ORRF"
  },
  {
    "name": "Onestream Inc",
    "symbol": "OS"
  },
  {
    "name": "ProSomnus",
    "symbol": "OSAAW"
  },
  {
    "name": "Old Second",
    "symbol": "OSBC"
  },
  {
    "name": "Oscar Health, Inc.",
    "symbol": "OSCR"
  },
  {
    "name": "Opus Small Cap Value Plus ETF",
    "symbol": "OSCV"
  },
  {
    "name": "HARBOR INTERNATIONAL COMPOUNDERS ETF",
    "symbol": "OSEA"
  },
  {
    "name": "Overseas Shipholding",
    "symbol": "OSG"
  },
  {
    "name": "Oak Street Health",
    "symbol": "OSH"
  },
  {
    "name": "OSI Systems Inc",
    "symbol": "OSIS"
  },
  {
    "name": "Oshkosh",
    "symbol": "OSK"
  },
  {
    "name": "Onespan Inc",
    "symbol": "OSPN"
  },
  {
    "name": "OSR Holdings",
    "symbol": "OSRH"
  },
  {
    "name": "OSR Holdings, Inc.",
    "symbol": "OSRHW"
  },
  {
    "name": "One Stop Systems",
    "symbol": "OSS"
  },
  {
    "name": "Ostin Technology Group Co., Ltd.",
    "symbol": "OST"
  },
  {
    "name": "Oyster Enterprises Acquisition Corp.",
    "symbol": "OSTRU"
  },
  {
    "name": "OS Therapies",
    "symbol": "OSTX"
  },
  {
    "name": "OraSure",
    "symbol": "OSUR"
  },
  {
    "name": "OneSpaWorld Holdings Limited",
    "symbol": "OSW"
  },
  {
    "name": "Open Text",
    "symbol": "OTEX"
  },
  {
    "name": "Blue Owl Technology Finance Corp",
    "symbol": "OTF"
  },
  {
    "name": "OTG Latin America ETF",
    "symbol": "OTGL"
  },
  {
    "name": "Otis Worldwide Corp",
    "symbol": "OTIS"
  },
  {
    "name": "Outlook Therapeutics, Inc.",
    "symbol": "OTLK"
  },
  {
    "name": "Oatly Group AB",
    "symbol": "OTLY"
  },
  {
    "name": "Ontrak, Inc.",
    "symbol": "OTRK"
  },
  {
    "name": "Otsaw Limited",
    "symbol": "OTSA"
  },
  {
    "name": "Otter Tail",
    "symbol": "OTTR"
  },
  {
    "name": "VanEck Merk Gold ETF",
    "symbol": "OUNZ"
  },
  {
    "name": "ALPS O'Shares U.S. Quality Dividend ETF",
    "symbol": "OUSA"
  },
  {
    "name": "ALPS O'Shares U.S. Small-Cap Quality Dividend ETF",
    "symbol": "OUSM"
  },
  {
    "name": "Ouster Inc.",
    "symbol": "OUST"
  },
  {
    "name": "Ouster Inc.  Warrant 2026/03/11 11.5C",
    "symbol": "OUST.WS"
  },
  {
    "name": "OUSTER INC C/WTS 29/09/2025(TO PUR COM)",
    "symbol": "OUSTW"
  },
  {
    "name": "Ouster Inc.  Warrant 2026/03/11 11.5C",
    "symbol": "OUSTZ"
  },
  {
    "name": "Outfront Media",
    "symbol": "OUT"
  },
  {
    "name": "Overlay Shares Core Bond ETF",
    "symbol": "OVB"
  },
  {
    "name": "Ohio Valley Banc",
    "symbol": "OVBC"
  },
  {
    "name": "Overlay Shares Foreign Equity ETF",
    "symbol": "OVF"
  },
  {
    "name": "Ovid Therapeutics Inc.",
    "symbol": "OVID"
  },
  {
    "name": "Overlay Shares Large Cap Equity ETF",
    "symbol": "OVL"
  },
  {
    "name": "Overlay Shares Hedged Large Cap Equity ETF",
    "symbol": "OVLH"
  },
  {
    "name": "Oak Valley",
    "symbol": "OVLY"
  },
  {
    "name": "Overlay Shares Municipal Bond ETF",
    "symbol": "OVM"
  },
  {
    "name": "Overlay Shares Small Cap Equity ETF",
    "symbol": "OVS"
  },
  {
    "name": "Overlay Shares Short Term Bond ETF",
    "symbol": "OVT"
  },
  {
    "name": "Ovintiv Inc.",
    "symbol": "OVV"
  },
  {
    "name": "Blue Owl Capital Inc.",
    "symbol": "OWL"
  },
  {
    "name": "Owlet Inc.",
    "symbol": "OWLT"
  },
  {
    "name": "BITWISE BITCOIN STANDARD CORPORATIONS ETF",
    "symbol": "OWNB"
  },
  {
    "name": "CCM Affordable Housing MBS ETF",
    "symbol": "OWNS"
  },
  {
    "name": "Oxbridge Re",
    "symbol": "OXBR"
  },
  {
    "name": "Oxbridge Re Holdings Ltd",
    "symbol": "OXBRW"
  },
  {
    "name": "Oxford Lane Capital Corp",
    "symbol": "OXLC"
  },
  {
    "name": "OXFORD LANE CAPITAL CORP 7.95% NTS 02/29/2032 USD 25",
    "symbol": "OXLCG"
  },
  {
    "name": "OXFORD LANE CAPITAL CORP 8.75% NTS 30/06/30 USD25",
    "symbol": "OXLCI"
  },
  {
    "name": "Oxford Lane Capital Corp",
    "symbol": "OXLCL"
  },
  {
    "name": "Oxford Lane Capital Corp",
    "symbol": "OXLCM"
  },
  {
    "name": "Oxford Lane Capital",
    "symbol": "OXLCN"
  },
  {
    "name": "Oxford Lane Capital",
    "symbol": "OXLCO"
  },
  {
    "name": "OXFORD LANE CAP CORP",
    "symbol": "OXLCP"
  },
  {
    "name": "Oxford Lane Capital Corp. 5% Notes due 31/01/2027",
    "symbol": "OXLCZ"
  },
  {
    "name": "Oxford",
    "symbol": "OXM"
  },
  {
    "name": "Oxford Square Capital Corp.",
    "symbol": "OXSQ"
  },
  {
    "name": "Oxford Square Capital Corp",
    "symbol": "OXSQG"
  },
  {
    "name": "Oxford Square Capital Corp.",
    "symbol": "OXSQL"
  },
  {
    "name": "Oxford Square Capital Corp.",
    "symbol": "OXSQZ"
  },
  {
    "name": "Occidental",
    "symbol": "OXY"
  },
  {
    "name": "Occidental Petroleum Corp. Warrants 2027/08/03 22C",
    "symbol": "OXY.WS"
  },
  {
    "name": "Oyster Enterprises II Acquisition Corp.",
    "symbol": "OYEAU"
  },
  {
    "name": "OYSTER ENTERPRISES II ACQUISITION CORP",
    "symbol": "OYSE"
  },
  {
    "name": "OYSTER ENTERPRISES II ACQUISITION C COM USD0.0001(S/R 31/03/2030)",
    "symbol": "OYSER"
  },
  {
    "name": "Oyster Enterprises II Acquisition Corp",
    "symbol": "OYSEU"
  },
  {
    "name": "Belpointe PREP LLC",
    "symbol": "OZ"
  },
  {
    "name": "Roundhill GLP-1 & Weight Loss ETF",
    "symbol": "OZEM"
  },
  {
    "name": "Bank Ozk",
    "symbol": "OZK"
  },
  {
    "name": "Bank Ozk",
    "symbol": "OZKAP"
  },
  {
    "name": "Ozon Holdings PLC",
    "symbol": "OZON"
  },
  {
    "name": "Plains All American Pipeline LP",
    "symbol": "PAA"
  },
  {
    "name": "PGIM AAA CLO ETF",
    "symbol": "PAAA"
  },
  {
    "name": "Pan American Silver",
    "symbol": "PAAS"
  },
  {
    "name": "PGIM Active Aggregate Bond ETF",
    "symbol": "PAB"
  },
  {
    "name": "Ishares Paris-Aligned Climate Msci World EX USA ETF",
    "symbol": "PABD"
  },
  {
    "name": "iShares Paris-Aligned Climate MSCI USA ETF",
    "symbol": "PABU"
  },
  {
    "name": "Grupo Aeroportuario del Pacifico SAB de CV",
    "symbol": "PAC"
  },
  {
    "name": "Pacific Biosciences of California",
    "symbol": "PACB"
  },
  {
    "name": "PIONEER ACQUISITION I CORP UNIT 1 COM & 1/2 WT EXP",
    "symbol": "PACHU"
  },
  {
    "name": "Ranpak Holdings",
    "symbol": "PACK"
  },
  {
    "name": "PACS Group",
    "symbol": "PACS"
  },
  {
    "name": "PacWest",
    "symbol": "PACW"
  },
  {
    "name": "Penske",
    "symbol": "PAG"
  },
  {
    "name": "Plains Group Holdings LP",
    "symbol": "PAGP"
  },
  {
    "name": "Pagseguro Digital Ltd.",
    "symbol": "PAGS"
  },
  {
    "name": "Phibro Animal Health",
    "symbol": "PAHC"
  },
  {
    "name": "Western Asset Income Fund",
    "symbol": "PAI"
  },
  {
    "name": "PYROPHYTE ACQUISITION CORP. II",
    "symbol": "PAII.U"
  },
  {
    "name": "Proficient Auto Logistics",
    "symbol": "PAL"
  },
  {
    "name": "Pacer Lunt Large Cap Multi-Factor Alternator ETF",
    "symbol": "PALC"
  },
  {
    "name": "DIREXION DAILY PANW BEAR 1X SHARES",
    "symbol": "PALD"
  },
  {
    "name": "Palisade Bio Inc.",
    "symbol": "PALI"
  },
  {
    "name": "abrdn Physical Palladium Shares ETF",
    "symbol": "PALL"
  },
  {
    "name": "DIREXION DAILY PANW BULL 2X SHARES",
    "symbol": "PALU"
  },
  {
    "name": "Pampa Energia SA",
    "symbol": "PAM"
  },
  {
    "name": "Pacer Lunt MidCap Multi-Factor Alternator ETF",
    "symbol": "PAMC"
  },
  {
    "name": "PAMT CORP",
    "symbol": "PAMT"
  },
  {
    "name": "Leverage Shares 2X Long PANW Daily ETF",
    "symbol": "PANG"
  },
  {
    "name": "Pangaea Logistics Solutions",
    "symbol": "PANL"
  },
  {
    "name": "Palo Alto Networks",
    "symbol": "PANW"
  },
  {
    "name": "PARAMETRIC EQUITY PREMIUM INCOME ETF",
    "symbol": "PAPI"
  },
  {
    "name": "Pineapple Financial Inc.",
    "symbol": "PAPL"
  },
  {
    "name": "Innovator U.S. Equity Power Buffer ETF - April",
    "symbol": "PAPR"
  },
  {
    "name": "PAR Technology",
    "symbol": "PAR"
  },
  {
    "name": "Paramount Global",
    "symbol": "PARA"
  },
  {
    "name": "Paramount Global",
    "symbol": "PARAA"
  },
  {
    "name": "Paramount Global",
    "symbol": "PARAP"
  },
  {
    "name": "Par Pacific",
    "symbol": "PARR"
  },
  {
    "name": "Passage Bio, Inc.",
    "symbol": "PASG"
  },
  {
    "name": "UiPath",
    "symbol": "PATH"
  },
  {
    "name": "Patrick",
    "symbol": "PATK"
  },
  {
    "name": "Pacer Nasdaq International Patent Leaders ETF",
    "symbol": "PATN"
  },
  {
    "name": "Innovator U.S. Equity Power Buffer ETF - August",
    "symbol": "PAUG"
  },
  {
    "name": "Global X U.S. Infrastructure Development ETF",
    "symbol": "PAVE"
  },
  {
    "name": "PAVmed",
    "symbol": "PAVM"
  },
  {
    "name": "Paranovus Entertainment Technology",
    "symbol": "PAVS"
  },
  {
    "name": "ProShares Pet Care ETF",
    "symbol": "PAWZ"
  },
  {
    "name": "Patria Investments Ltd",
    "symbol": "PAX"
  },
  {
    "name": "PIMCO Access Income Fund",
    "symbol": "PAXS"
  },
  {
    "name": "Paymentus Holdings, Inc.",
    "symbol": "PAY"
  },
  {
    "name": "Paycom",
    "symbol": "PAYC"
  },
  {
    "name": "Payoneer Global Inc.",
    "symbol": "PAYO"
  },
  {
    "name": "PAYONEER GLOBAL INC C/WTS (TO PUR COM)",
    "symbol": "PAYOW"
  },
  {
    "name": "Paysign Inc",
    "symbol": "PAYS"
  },
  {
    "name": "Paychex",
    "symbol": "PAYX"
  },
  {
    "name": "Prosperity Bancshares",
    "symbol": "PB"
  },
  {
    "name": "Pembina Pipeline",
    "symbol": "PBA"
  },
  {
    "name": "PGIM S&P 500 Buffer 20 ETF - April",
    "symbol": "PBAP"
  },
  {
    "name": "PGIM S&P 500 Buffer 20 ETF - August",
    "symbol": "PBAU"
  },
  {
    "name": "PB Bankshares Inc",
    "symbol": "PBBK"
  },
  {
    "name": "Invesco Global Clean Energy ETF",
    "symbol": "PBD"
  },
  {
    "name": "Putnam Bdc Income ETF",
    "symbol": "PBDC"
  },
  {
    "name": "PGIM S&P 500 Buffer 20 ETF - December",
    "symbol": "PBDE"
  },
  {
    "name": "INVESCO BIOTECHNOLOGY & GENOME ETF",
    "symbol": "PBE"
  },
  {
    "name": "PBF Energy Inc",
    "symbol": "PBF"
  },
  {
    "name": "PGIM S&P 500 Buffer 20 ETF - February",
    "symbol": "PBFB"
  },
  {
    "name": "PGIM Laddered S&P 500 Buffer 20 ETF",
    "symbol": "PBFR"
  },
  {
    "name": "Pioneer Savings Bank",
    "symbol": "PBFS"
  },
  {
    "name": "Prestige",
    "symbol": "PBH"
  },
  {
    "name": "Pathfinder",
    "symbol": "PBHC"
  },
  {
    "name": "Pitney Bowes",
    "symbol": "PBI"
  },
  {
    "name": "INVESCO FOOD & BEVERAGE ETF",
    "symbol": "PBJ"
  },
  {
    "name": "PGIM S&P 500 Buffer 20 ETF - January",
    "symbol": "PBJA"
  },
  {
    "name": "PGIM S&P 500 Buffer 20 ETF - July",
    "symbol": "PBJL"
  },
  {
    "name": "PGIM S&P 500 Buffer 20 ETF - June",
    "symbol": "PBJN"
  },
  {
    "name": "PGIM PORTFOLIO BALLAST ETF",
    "symbol": "PBL"
  },
  {
    "name": "Psyence Biomedical Ltd",
    "symbol": "PBM"
  },
  {
    "name": "PGIM S&P 500 Buffer 20 ETF - March",
    "symbol": "PBMR"
  },
  {
    "name": "PSYENCE BIOMEDICAL LTD C/WTS 25/01/2029(TO PUR COM)",
    "symbol": "PBMWW"
  },
  {
    "name": "PGIM S&P 500 Buffer 20 ETF - May",
    "symbol": "PBMY"
  },
  {
    "name": "PGIM S&P 500 Buffer 20 ETF - November",
    "symbol": "PBNV"
  },
  {
    "name": "PGIM S&P 500 Buffer 20 ETF - October",
    "symbol": "PBOC"
  },
  {
    "name": "Invesco S&P 500 BuyWrite ETF",
    "symbol": "PBP"
  },
  {
    "name": "Potbelly",
    "symbol": "PBPB"
  },
  {
    "name": "PGIM Laddered Nasdaq-100 Buffer 12 ETF",
    "symbol": "PBQQ"
  },
  {
    "name": "Petroleo Brasileiro SA Petrobras",
    "symbol": "PBR"
  },
  {
    "name": "Petroleo Brasileiro SA Petrobras",
    "symbol": "PBR.A"
  },
  {
    "name": "PGIM S&P 500 Buffer 20 ETF - September",
    "symbol": "PBSE"
  },
  {
    "name": "Permian Basin Royalty",
    "symbol": "PBT"
  },
  {
    "name": "INVESCO 0-5 YR US TIPS ETF",
    "symbol": "PBTP"
  },
  {
    "name": "INVESCO MSCI USA ETF",
    "symbol": "PBUS"
  },
  {
    "name": "Invesco WilderHill Clean Energy ETF",
    "symbol": "PBW"
  },
  {
    "name": "Puma Biotechnology",
    "symbol": "PBYI"
  },
  {
    "name": "Premium Catering (Holdings) Ltd.",
    "symbol": "PC"
  },
  {
    "name": "ProCap Acquisition Corp",
    "symbol": "PCAP"
  },
  {
    "name": "ProCap Acquisition Corp",
    "symbol": "PCAPU"
  },
  {
    "name": "PROCAP ACQUISITION CORP C/WTS 16/05/2030(TO PUR COM)",
    "symbol": "PCAPW"
  },
  {
    "name": "PACCAR Inc",
    "symbol": "PCAR"
  },
  {
    "name": "PCB Bancorp",
    "symbol": "PCB"
  },
  {
    "name": "POLEN CAPITAL CHINA GROWTH ETF",
    "symbol": "PCCE"
  },
  {
    "name": "Invesco CEF Income Composite ETF",
    "symbol": "PCEF"
  },
  {
    "name": "POLEN CAPITAL EMERGING MARKETS EX-CHINA GROWTH ETF",
    "symbol": "PCEM"
  },
  {
    "name": "Putnam High Income Securities Fund",
    "symbol": "PCF"
  },
  {
    "name": "POLEN FLOATING RATE INCOME ETF",
    "symbol": "PCFI"
  },
  {
    "name": "PG&E Corp",
    "symbol": "PCG"
  },
  {
    "name": "POLEN CAPITAL GLOBAL GROWTH ETF",
    "symbol": "PCGG"
  },
  {
    "name": "Potlatch",
    "symbol": "PCH"
  },
  {
    "name": "POLEN HIGH INCOME ETF",
    "symbol": "PCHI"
  },
  {
    "name": "POLEN CAPITAL INTERNATIONAL GROWTH ETF",
    "symbol": "PCIG"
  },
  {
    "name": "PIMCO California Municipal Income Fund II",
    "symbol": "PCK"
  },
  {
    "name": "PicoCELA",
    "symbol": "PCLA"
  },
  {
    "name": "Virtus SEIX AAA Private Credit CLO ETF",
    "symbol": "PCLO"
  },
  {
    "name": "PCM Fund",
    "symbol": "PCM"
  },
  {
    "name": "BondBloxx Private Credit CLO ETF",
    "symbol": "PCMM"
  },
  {
    "name": "PIMCO Corporate & Income Strategy Fund",
    "symbol": "PCN"
  },
  {
    "name": "Procore Technologies",
    "symbol": "PCOR"
  },
  {
    "name": "PIMCO California Municipal Income Fund",
    "symbol": "PCQ"
  },
  {
    "name": "PUTNAM ESG CORE BOND ETF",
    "symbol": "PCRB"
  },
  {
    "name": "Pacira Pharmaceuticals",
    "symbol": "PCRX"
  },
  {
    "name": "Processa Pharmaceuticals, Inc.",
    "symbol": "PCSA"
  },
  {
    "name": "Perceptive Capital Solutions Corp.",
    "symbol": "PCSC"
  },
  {
    "name": "PureCycle Technologies Inc.",
    "symbol": "PCT"
  },
  {
    "name": "PCTEL Inc",
    "symbol": "PCTI"
  },
  {
    "name": "PureCycle Technologies Inc.",
    "symbol": "PCTTU"
  },
  {
    "name": "PureCycle Technologies Inc. Warrant",
    "symbol": "PCTTW"
  },
  {
    "name": "Paylocity",
    "symbol": "PCTY"
  },
  {
    "name": "Vaxcyte, Inc.",
    "symbol": "PCVX"
  },
  {
    "name": "Invesco Emerging Markets Sovereign Debt ETF",
    "symbol": "PCY"
  },
  {
    "name": "Pure Cycle",
    "symbol": "PCYO"
  },
  {
    "name": "PagerDuty, Inc.",
    "symbol": "PD"
  },
  {
    "name": "INVESCO AGRICULTURE COMMODITY STRATEGY NO K-1 ETF",
    "symbol": "PDBA"
  },
  {
    "name": "Invesco Optimum Yield Diversified Commodity Strategy No K-1 ETF",
    "symbol": "PDBC"
  },
  {
    "name": "Pearl Diver Credit Co LLC",
    "symbol": "PDCC"
  },
  {
    "name": "PDD Holdings Inc",
    "symbol": "PDD"
  },
  {
    "name": "GraniteShares 2x Long PDD Daily ETF",
    "symbol": "PDDL"
  },
  {
    "name": "Innovator U.S. Equity Power Buffer ETF - December",
    "symbol": "PDEC"
  },
  {
    "name": "Pro-Dex",
    "symbol": "PDEX"
  },
  {
    "name": "PDF Solutions",
    "symbol": "PDFS"
  },
  {
    "name": "PIMCO Dynamic Income Fund",
    "symbol": "PDI"
  },
  {
    "name": "PDL Community Bancorp",
    "symbol": "PDLB"
  },
  {
    "name": "Piedmont Office",
    "symbol": "PDM"
  },
  {
    "name": "Invesco RAFI Developed Markets ex-U.S. Small-Mid ETF",
    "symbol": "PDN"
  },
  {
    "name": "PIMCO DYNAMIC INCOME OPP FD",
    "symbol": "PDO"
  },
  {
    "name": "Invesco Dorsey Wright Momentum ETF",
    "symbol": "PDP"
  },
  {
    "name": "PEARL DIVER CREDIT COMPANY INC 8.00% SER A TERM PREF STK DUE 2029",
    "symbol": "PDPA"
  },
  {
    "name": "Precision Drilling",
    "symbol": "PDS"
  },
  {
    "name": "PDS Biotechnology Corporation",
    "symbol": "PDSB"
  },
  {
    "name": "John Hancock Premium Dividend Fund",
    "symbol": "PDT"
  },
  {
    "name": "PIMCO DYNAMIC INCOME STRATEGY FUND",
    "symbol": "PDX"
  },
  {
    "name": "PALLADYNE AI CORP",
    "symbol": "PDYN"
  },
  {
    "name": "PALLADYNE AI CORP C/WTS 24/09/2026 (TO PUR COM)",
    "symbol": "PDYNW"
  },
  {
    "name": "Pebblebrook Hotel",
    "symbol": "PEB"
  },
  {
    "name": "Peoples Bancorp of North Carolina",
    "symbol": "PEBK"
  },
  {
    "name": "Peoples Bancorp Inc (Marietta OH)",
    "symbol": "PEBO"
  },
  {
    "name": "Phillips Edison & Company, Inc.",
    "symbol": "PECO"
  },
  {
    "name": "Pedevco",
    "symbol": "PED"
  },
  {
    "name": "Public Service Enterprise Group Inc",
    "symbol": "PEG"
  },
  {
    "name": "Pegasystems",
    "symbol": "PEGA"
  },
  {
    "name": "INVESCO LEISURE AND ENTERTAINMENT ETF",
    "symbol": "PEJ"
  },
  {
    "name": "Pelican Acquisition Corp",
    "symbol": "PELI"
  },
  {
    "name": "Pelican Acquisition Corp",
    "symbol": "PELIR"
  },
  {
    "name": "Pelican Acquisition Corp.",
    "symbol": "PELIU"
  },
  {
    "name": "PUTNAM EMERGING MARKETS EX-CHINA ETF",
    "symbol": "PEMX"
  },
  {
    "name": "Penumbra",
    "symbol": "PEN"
  },
  {
    "name": "Penguin Solutions, Inc.",
    "symbol": "PENG"
  },
  {
    "name": "Penn Ent",
    "symbol": "PENN"
  },
  {
    "name": "Adams Natural Resources Fund",
    "symbol": "PEO"
  },
  {
    "name": "Pepsi",
    "symbol": "PEP"
  },
  {
    "name": "PepGen Inc.",
    "symbol": "PEPG"
  },
  {
    "name": "PepperLime Health Acquisition Corp",
    "symbol": "PEPL"
  },
  {
    "name": "PepperLime Health Acquisition Corp Warrant",
    "symbol": "PEPLW"
  },
  {
    "name": "Parametric Equity Plus ETF",
    "symbol": "PEPS"
  },
  {
    "name": "Perfect Corp.",
    "symbol": "PERF"
  },
  {
    "name": "Perfect Corp. Warrant",
    "symbol": "PERF.WS"
  },
  {
    "name": "Perion Network",
    "symbol": "PERI"
  },
  {
    "name": "Perma-Fix Environmental",
    "symbol": "PESI"
  },
  {
    "name": "Wag! Group Co",
    "symbol": "PET"
  },
  {
    "name": "PetMed",
    "symbol": "PETS"
  },
  {
    "name": "Wag! Group Co.",
    "symbol": "PETWW"
  },
  {
    "name": "TDH Holdings, Inc.",
    "symbol": "PETZ"
  },
  {
    "name": "PACER PE/VC ETF",
    "symbol": "PEVC"
  },
  {
    "name": "GrabAGun Digital Holdings Inc.",
    "symbol": "PEW"
  },
  {
    "name": "GrabAGun Digital Holdings Inc.",
    "symbol": "PEW.WS"
  },
  {
    "name": "ProShares Global Listed Private Equity ETF",
    "symbol": "PEX"
  },
  {
    "name": "Pacer US Export Leaders ETF",
    "symbol": "PEXL"
  },
  {
    "name": "Invesco High Yield Equity Dividend Achievers ETF",
    "symbol": "PEY"
  },
  {
    "name": "Invesco Dorsey Wright Consumer Cyclicals Momentum ETF",
    "symbol": "PEZ"
  },
  {
    "name": "Pinnacle Food Group Limited",
    "symbol": "PFAI"
  },
  {
    "name": "Preferred Bank",
    "symbol": "PFBC"
  },
  {
    "name": "Flaherty & Crumrine Preferred Income Fund",
    "symbol": "PFD"
  },
  {
    "name": "Pfizer",
    "symbol": "PFE"
  },
  {
    "name": "Innovator U.S. Equity Power Buffer ETF - February",
    "symbol": "PFEB"
  },
  {
    "name": "iShares Preferred and Income Securities ETF",
    "symbol": "PFF"
  },
  {
    "name": "Virtus InfraCap U.S. Preferred Stock ETF",
    "symbol": "PFFA"
  },
  {
    "name": "Global X U.S. Preferred ETF",
    "symbol": "PFFD"
  },
  {
    "name": "ETRACS Monthly Pay 2xLeveraged Preferred Stock ETN",
    "symbol": "PFFL"
  },
  {
    "name": "Infracap REIT Preferred ETF",
    "symbol": "PFFR"
  },
  {
    "name": "Global X Variable Rate Preferred ETF",
    "symbol": "PFFV"
  },
  {
    "name": "Principal",
    "symbol": "PFG"
  },
  {
    "name": "Performance Food",
    "symbol": "PFGC"
  },
  {
    "name": "Prudential Financial Inc",
    "symbol": "PFH"
  },
  {
    "name": "Invesco Dorsey Wright Financial Momentum ETF",
    "symbol": "PFI"
  },
  {
    "name": "Invesco Fundamental Investment Grade Corporate Bond ETF",
    "symbol": "PFIG"
  },
  {
    "name": "Peoples Financial Services Corp.",
    "symbol": "PFIS"
  },
  {
    "name": "Simplify Interest Rate Hedge ETF",
    "symbol": "PFIX"
  },
  {
    "name": "PIMCO Income Strategy Fund",
    "symbol": "PFL"
  },
  {
    "name": "AAM Low Duration Preferred & Income Securities ETF",
    "symbol": "PFLD"
  },
  {
    "name": "PennantPark Floating Rate Capital",
    "symbol": "PFLT"
  },
  {
    "name": "Invesco Dividend Achievers ETF",
    "symbol": "PFM"
  },
  {
    "name": "PIMCO Income Strategy Fund II",
    "symbol": "PFN"
  },
  {
    "name": "Flaherty & Crumrine Preferred Income Opportunity Fund",
    "symbol": "PFO"
  },
  {
    "name": "PGIM FLOATING RATE INCOME ETF",
    "symbol": "PFRL"
  },
  {
    "name": "Provident",
    "symbol": "PFS"
  },
  {
    "name": "Profusa Inc",
    "symbol": "PFSA"
  },
  {
    "name": "PennyMac",
    "symbol": "PFSI"
  },
  {
    "name": "Portage Fintech Acquisition Corporation",
    "symbol": "PFTA"
  },
  {
    "name": "Portage Fintech Acquisition Corporation",
    "symbol": "PFTAU"
  },
  {
    "name": "Portage Fintech Acquisition Corporation Warrant",
    "symbol": "PFTAW"
  },
  {
    "name": "Putnam Sustainable Future ETF",
    "symbol": "PFUT"
  },
  {
    "name": "PhenixFIN Corporation",
    "symbol": "PFX"
  },
  {
    "name": "VanEck Preferred Securities ex Financials ETF",
    "symbol": "PFXF"
  },
  {
    "name": "Phenixfin Corporation",
    "symbol": "PFXNZ"
  },
  {
    "name": "Procter & Gamble",
    "symbol": "PG"
  },
  {
    "name": "Peapack Gladstone",
    "symbol": "PGC"
  },
  {
    "name": "Precigen",
    "symbol": "PGEN"
  },
  {
    "name": "Invesco Financial Preferred ETF",
    "symbol": "PGF"
  },
  {
    "name": "Invesco Global ex-US High Yield Corporate Bond ETF",
    "symbol": "PGHY"
  },
  {
    "name": "Invesco Golden Dragon China ETF",
    "symbol": "PGJ"
  },
  {
    "name": "Progyny",
    "symbol": "PGNY"
  },
  {
    "name": "PIMCO Global StocksPLUS and Income Fund",
    "symbol": "PGP"
  },
  {
    "name": "Progressive",
    "symbol": "PGR"
  },
  {
    "name": "Paramount",
    "symbol": "PGRE"
  },
  {
    "name": "Putnam Focused Large Cap Growth ETF",
    "symbol": "PGRO"
  },
  {
    "name": "PropertyGuru Group Limited",
    "symbol": "PGRU"
  },
  {
    "name": "PGT Inc",
    "symbol": "PGTI"
  },
  {
    "name": "Invesco Preferred ETF",
    "symbol": "PGX"
  },
  {
    "name": "Pagaya Technologies Ltd.",
    "symbol": "PGY"
  },
  {
    "name": "PAGAYA TECHNOLOGIES LTD C/WTS (TO PUR COM)",
    "symbol": "PGYWW"
  },
  {
    "name": "Principal Real Estate Income Fund",
    "symbol": "PGZ"
  },
  {
    "name": "Parker Hannifin",
    "symbol": "PH"
  },
  {
    "name": "Pharming Group N.V.",
    "symbol": "PHAR"
  },
  {
    "name": "Phathom Pharmaceuticals",
    "symbol": "PHAT"
  },
  {
    "name": "Invesco Fundamental High Yield Corporate Bond ETF",
    "symbol": "PHB"
  },
  {
    "name": "Pioneer Floating Rate Trust",
    "symbol": "PHD"
  },
  {
    "name": "Invesco S&P 500 Downside Hedged ETF",
    "symbol": "PHDG"
  },
  {
    "name": "PARAMETRIC HEDGED EQUITY ETF",
    "symbol": "PHEQ"
  },
  {
    "name": "Royal Philips NV",
    "symbol": "PHG"
  },
  {
    "name": "BiomX Inc.",
    "symbol": "PHGE"
  },
  {
    "name": "Park Ha Biological Technology Co. Ltd.",
    "symbol": "PHH"
  },
  {
    "name": "PLDT",
    "symbol": "PHI"
  },
  {
    "name": "PHINIA INC",
    "symbol": "PHIN"
  },
  {
    "name": "Phio Pharmaceuticals",
    "symbol": "PHIO"
  },
  {
    "name": "PIMCO High Income Fund",
    "symbol": "PHK"
  },
  {
    "name": "Performant Healthcare, Inc.",
    "symbol": "PHLT"
  },
  {
    "name": "PulteGroup",
    "symbol": "PHM"
  },
  {
    "name": "Invesco Water Resources ETF",
    "symbol": "PHO"
  },
  {
    "name": "Phoenix Asia Holdings Ltd.",
    "symbol": "PHOE"
  },
  {
    "name": "Phreesia, Inc.",
    "symbol": "PHR"
  },
  {
    "name": "Pioneer High Income Trust",
    "symbol": "PHT"
  },
  {
    "name": "Phunware, Inc.",
    "symbol": "PHUN"
  },
  {
    "name": "Pharvaris N.V.",
    "symbol": "PHVS"
  },
  {
    "name": "PHX Minerals",
    "symbol": "PHX"
  },
  {
    "name": "PHAXIAM THERAPEUTICS S A SPON ADR EACH REPR 1 ORD",
    "symbol": "PHXM"
  },
  {
    "name": "PUTNAM ESG HIGH YIELD ETF",
    "symbol": "PHYD"
  },
  {
    "name": "PGIM Active High Yield Bond ETF",
    "symbol": "PHYL"
  },
  {
    "name": "Sprott Physical Gold Trust",
    "symbol": "PHYS"
  },
  {
    "name": "Pyrophyte Acquisition Corp. C/WTS 03/05/2028 (TO PUR COM)",
    "symbol": "PHYT.WS"
  },
  {
    "name": "Impinj",
    "symbol": "PI"
  },
  {
    "name": "Invesco International Corporate Bond ETF",
    "symbol": "PICB"
  },
  {
    "name": "iShares MSCI Global Metals & Mining Producers ETF",
    "symbol": "PICK"
  },
  {
    "name": "Invesco International Dividend Achievers ETF",
    "symbol": "PID"
  },
  {
    "name": "Invesco Dorsey Wright Emerging Markets Momentum ETF",
    "symbol": "PIE"
  },
  {
    "name": "Principal International Equity ETF",
    "symbol": "PIEQ"
  },
  {
    "name": "ClearShares Piton Intermediate Fixed Income ETF",
    "symbol": "PIFI"
  },
  {
    "name": "Polaris",
    "symbol": "PII"
  },
  {
    "name": "3 Health Partners",
    "symbol": "PIII"
  },
  {
    "name": "3 Health Partners Warrant",
    "symbol": "PIIIW"
  },
  {
    "name": "Direxion Daily Pharmaceutical & Medical Bull 3X Shares",
    "symbol": "PILL"
  },
  {
    "name": "Putnam Master Intermediate Income Trust",
    "symbol": "PIM"
  },
  {
    "name": "Invesco India ETF",
    "symbol": "PIN"
  },
  {
    "name": "Premier",
    "symbol": "PINC"
  },
  {
    "name": "Alpine Income Property Trust, Inc.",
    "symbol": "PINE"
  },
  {
    "name": "Ping Identity Holding",
    "symbol": "PING"
  },
  {
    "name": "SIMPLIFY HEALTH CARE ETF",
    "symbol": "PINK"
  },
  {
    "name": "Pinterest, Inc.",
    "symbol": "PINS"
  },
  {
    "name": "Invesco Global Water ETF",
    "symbol": "PIO"
  },
  {
    "name": "Invesco SteelPath MLP & Energy Infrastructure ETF",
    "symbol": "PIPE"
  },
  {
    "name": "Piper Sandler Companies",
    "symbol": "PIPR"
  },
  {
    "name": "VanEck Commodity Strategy ETF",
    "symbol": "PIT"
  },
  {
    "name": "Heramba Electric plc",
    "symbol": "PITAW"
  },
  {
    "name": "Shiftpixy Inc.",
    "symbol": "PIXY"
  },
  {
    "name": "Invesco Dorsey Wright Developed Markets Momentum ETF",
    "symbol": "PIZ"
  },
  {
    "name": "Innovator U.S. Equity Power Buffer ETF - January",
    "symbol": "PJAN"
  },
  {
    "name": "PGIM JENNISON BETTER FUTURE ETF",
    "symbol": "PJBF"
  },
  {
    "name": "PGIM JENNISON FOCUSED GROWTH ETF",
    "symbol": "PJFG"
  },
  {
    "name": "PGIM Jennison Focused Mid-Cap ETF",
    "symbol": "PJFM"
  },
  {
    "name": "PGIM JENNISON FOCUSED VALUE ETF",
    "symbol": "PJFV"
  },
  {
    "name": "PGIM JENNISON INTERNATIONAL OPPORTUNITIES ETF",
    "symbol": "PJIO"
  },
  {
    "name": "INVESCO PHARMACEUTICALS ETF",
    "symbol": "PJP"
  },
  {
    "name": "PJT Partners",
    "symbol": "PJT"
  },
  {
    "name": "Innovator U.S. Equity Power Buffer ETF - July",
    "symbol": "PJUL"
  },
  {
    "name": "Innovator U.S. Equity Power Buffer ETF - June",
    "symbol": "PJUN"
  },
  {
    "name": "Park Hotels & Resorts Inc.",
    "symbol": "PK"
  },
  {
    "name": "INVESCO BUILDING & CONSTRUCTION ETF",
    "symbol": "PKB"
  },
  {
    "name": "Parke",
    "symbol": "PKBK"
  },
  {
    "name": "Park Aerospace Corp",
    "symbol": "PKE"
  },
  {
    "name": "Packaging Corp of America",
    "symbol": "PKG"
  },
  {
    "name": "Park-Ohio Holdings Corp",
    "symbol": "PKOH"
  },
  {
    "name": "PEAKSTONE REALTY TRUST",
    "symbol": "PKST"
  },
  {
    "name": "Invesco BuyBack Achievers ETF",
    "symbol": "PKW"
  },
  {
    "name": "Posco",
    "symbol": "PKX"
  },
  {
    "name": "Planet  Labs Pbc",
    "symbol": "PL"
  },
  {
    "name": "Planet  Labs Pbc Warrant",
    "symbol": "PL.WS"
  },
  {
    "name": "Photronics",
    "symbol": "PLAB"
  },
  {
    "name": "Planet Green holdings Corp",
    "symbol": "PLAG"
  },
  {
    "name": "Patria Latin American Opportunity Acquisition Corp",
    "symbol": "PLAO"
  },
  {
    "name": "Patria Latin American Growth Opportunity Acquisition Equity Warrant Exp 23rd Feb Warrant",
    "symbol": "PLAOW"
  },
  {
    "name": "Dave & Buster's Entertainment",
    "symbol": "PLAY"
  },
  {
    "name": "Plumas",
    "symbol": "PLBC"
  },
  {
    "name": "Playboy Inc",
    "symbol": "PLBY"
  },
  {
    "name": "Children's Place",
    "symbol": "PLCE"
  },
  {
    "name": "Prologis",
    "symbol": "PLD"
  },
  {
    "name": "Putnam Sustainable Leaders ETF",
    "symbol": "PLDR"
  },
  {
    "name": "Platinum Group Metals",
    "symbol": "PLG"
  },
  {
    "name": "Piedmont Lithium Ltd",
    "symbol": "PLL"
  },
  {
    "name": "PLUM ACQUISITION CORP IV",
    "symbol": "PLMK"
  },
  {
    "name": "Plum Acquisition Corp IV",
    "symbol": "PLMKU"
  },
  {
    "name": "PLUM ACQUISITION CORP IV C/WTS 14/01/2030 (TO PUR COM)",
    "symbol": "PLMKW"
  },
  {
    "name": "Palomar Holdings",
    "symbol": "PLMR"
  },
  {
    "name": "Planet Fitness",
    "symbol": "PLNT"
  },
  {
    "name": "Douglas Dynamics",
    "symbol": "PLOW"
  },
  {
    "name": "Preformed Line",
    "symbol": "PLPC"
  },
  {
    "name": "Pliant Therapeutics, Inc.",
    "symbol": "PLRX"
  },
  {
    "name": "Polyrizon Ltd.",
    "symbol": "PLRZ"
  },
  {
    "name": "Pulse Biosciences",
    "symbol": "PLSE"
  },
  {
    "name": "Direxion Daily PLTR Bear 1X Shares",
    "symbol": "PLTD"
  },
  {
    "name": "Leverage Shares 2X Long PLTR Daily ETF",
    "symbol": "PLTG"
  },
  {
    "name": "Playtika Holding Corp.",
    "symbol": "PLTK"
  },
  {
    "name": "GraniteShares Platinum Trust",
    "symbol": "PLTM"
  },
  {
    "name": "Plutonian Acquisition Corp",
    "symbol": "PLTNR"
  },
  {
    "name": "PLUTONIAN ACQUISITION CORP C/WTS (TO PUR COM)",
    "symbol": "PLTNW"
  },
  {
    "name": "Palantir Technologies Inc.",
    "symbol": "PLTR"
  },
  {
    "name": "Direxion Daily PLTR Bull 2X Shares",
    "symbol": "PLTU"
  },
  {
    "name": "Roundhill PLTR WeeklyPay ETF",
    "symbol": "PLTW"
  },
  {
    "name": "Peloton Therapeutics",
    "symbol": "PLTX"
  },
  {
    "name": "YIELDMAX PLTR OPTION INCOME STRATEGY ETF",
    "symbol": "PLTY"
  },
  {
    "name": "Defiance Daily Target 2X Short PLTR ETF",
    "symbol": "PLTZ"
  },
  {
    "name": "Plug Power",
    "symbol": "PLUG"
  },
  {
    "name": "Pluri Inc.",
    "symbol": "PLUR"
  },
  {
    "name": "ePlus",
    "symbol": "PLUS"
  },
  {
    "name": "Plutus Financial Group",
    "symbol": "PLUT"
  },
  {
    "name": "Protalix BioTherapeutics",
    "symbol": "PLX"
  },
  {
    "name": "Plexus",
    "symbol": "PLXS"
  },
  {
    "name": "Playa Hotels & Resorts NV",
    "symbol": "PLYA"
  },
  {
    "name": "Plymouth Industrial Reit Inc.",
    "symbol": "PLYM"
  },
  {
    "name": "Philip Morris",
    "symbol": "PM"
  },
  {
    "name": "PGIM S&P 500 MAX BUFFER ETF - APRIL",
    "symbol": "PMAP"
  },
  {
    "name": "Innovator U.S. Equity Power Buffer ETF - March",
    "symbol": "PMAR"
  },
  {
    "name": "Powell Max Limited",
    "symbol": "PMAX"
  },
  {
    "name": "Innovator U.S. Equity Power Buffer ETF - May",
    "symbol": "PMAY"
  },
  {
    "name": "PIMCO Mortgage-Backed Securities Active ETF",
    "symbol": "PMBS"
  },
  {
    "name": "PharmaCyte Biotech, Inc.",
    "symbol": "PMCB"
  },
  {
    "name": "Primech Holdings Ltd.",
    "symbol": "PMEC"
  },
  {
    "name": "PIMCO Municipal Income Fund",
    "symbol": "PMF"
  },
  {
    "name": "PGIM S&P 500 Max Buffer ETF - February",
    "symbol": "PMFB"
  },
  {
    "name": "PRIVETERRA ACQUISITION CORP II",
    "symbol": "PMGM"
  },
  {
    "name": "Priveterra Acquisition Corp. II",
    "symbol": "PMGMU"
  },
  {
    "name": "Priveterra Acquisition Corp. II C/WTS 07/01/2027(TO PUR COM)",
    "symbol": "PMGMW"
  },
  {
    "name": "PGIM Municipal Income Opportunities ETF",
    "symbol": "PMIO"
  },
  {
    "name": "PGIM S&P 500 Max Buffer ETF - January",
    "symbol": "PMJA"
  },
  {
    "name": "PGIM S&P 500 Max Buffer ETF - July",
    "symbol": "PMJL"
  },
  {
    "name": "PGIM S&P 500 Max Buffer ETF - June",
    "symbol": "PMJN"
  },
  {
    "name": "PIMCO Municipal Income Fund II",
    "symbol": "PML"
  },
  {
    "name": "Putnam Managed Municipal Income Trust",
    "symbol": "PMM"
  },
  {
    "name": "ISHARES PRIME MONEY MARKET ETF",
    "symbol": "PMMF"
  },
  {
    "name": "PGIM S&P 500 MAX BUFFER ETF - MARCH",
    "symbol": "PMMR"
  },
  {
    "name": "PGIM S&P 500 Max Buffer ETF - May",
    "symbol": "PMMY"
  },
  {
    "name": "ProMIS Neurosciences Inc",
    "symbol": "PMN"
  },
  {
    "name": "Perfect Moment",
    "symbol": "PMNT"
  },
  {
    "name": "Putnam Municipal Opportunities Trust",
    "symbol": "PMO"
  },
  {
    "name": "PennyMac Mortgage Investment",
    "symbol": "PMT"
  },
  {
    "name": "Perimeter Acquisition Corp I",
    "symbol": "PMTR"
  },
  {
    "name": "Perimeter Acquisition Corp I",
    "symbol": "PMTRU"
  },
  {
    "name": "PERIMETER ACQUISITION CORP I C/WTS 13/05/2030 (TO PUR COM)",
    "symbol": "PMTRW"
  },
  {
    "name": "CPI Card Group Inc.",
    "symbol": "PMTS"
  },
  {
    "name": "PENNYMAC MORTGAGE INVESTMENT TRUST 8.50% SENIOR NOTES DUE 30/09/2028",
    "symbol": "PMTU"
  },
  {
    "name": "PENNYMAC MORTGAGE INVESTMENT TRUST 9.00% SENIOR NOTES DUE 15/02/2030",
    "symbol": "PMTV"
  },
  {
    "name": "PENNYMAC MORTGAGE INVESTMENT TRUST 9.00% SR NTS DUE 15/06/2030 USD25",
    "symbol": "PMTW"
  },
  {
    "name": "PMV Pharmaceuticals",
    "symbol": "PMVP"
  },
  {
    "name": "PIMCO Municipal Income Fund III",
    "symbol": "PMX"
  },
  {
    "name": "Skycorp Solar Group Limited",
    "symbol": "PN"
  },
  {
    "name": "Pacific Mercantile Bancorp",
    "symbol": "PNBK"
  },
  {
    "name": "PNC Financial Services Group Inc",
    "symbol": "PNC"
  },
  {
    "name": "PIMCO New York Municipal Income Fund",
    "symbol": "PNF"
  },
  {
    "name": "Pinnacle Financial Partners",
    "symbol": "PNFP"
  },
  {
    "name": "Pinnacle Financial Partners Inc",
    "symbol": "PNFPP"
  },
  {
    "name": "PIMCO New York Municipal Income Fund II",
    "symbol": "PNI"
  },
  {
    "name": "Pennant Park Investment",
    "symbol": "PNNT"
  },
  {
    "name": "Innovator U.S. Equity Power Buffer ETF - November",
    "symbol": "PNOV"
  },
  {
    "name": "Invesco NASDAQ Internet ETF",
    "symbol": "PNQI"
  },
  {
    "name": "Pentair PLC",
    "symbol": "PNR"
  },
  {
    "name": "PrimeEnergy",
    "symbol": "PNRG"
  },
  {
    "name": "Pinstripes Holdings Inc.",
    "symbol": "PNST.WS"
  },
  {
    "name": "The Pennant Group, Inc.",
    "symbol": "PNTG"
  },
  {
    "name": "Pinnacle West Capital",
    "symbol": "PNW"
  },
  {
    "name": "Predictive Oncology",
    "symbol": "POAI"
  },
  {
    "name": "PRECISION OPTICS INC(MASS)",
    "symbol": "POCI"
  },
  {
    "name": "Innovator U.S. Equity Power Buffer ETF - October",
    "symbol": "POCT"
  },
  {
    "name": "PodcastOne",
    "symbol": "PODC"
  },
  {
    "name": "Insulet",
    "symbol": "PODD"
  },
  {
    "name": "POET Technologies Inc",
    "symbol": "POET"
  },
  {
    "name": "Polar Power Inc.",
    "symbol": "POLA"
  },
  {
    "name": "Andretti Acquisition Corp II",
    "symbol": "POLE"
  },
  {
    "name": "Andretti Acquisition Corp. II",
    "symbol": "POLEU"
  },
  {
    "name": "ANDRETTI ACQUISITION CORP. II C/WTS 09/09/2029 (TO PUR COM)",
    "symbol": "POLEW"
  },
  {
    "name": "Pony AI Inc",
    "symbol": "PONY"
  },
  {
    "name": "Pool",
    "symbol": "POOL"
  },
  {
    "name": "Portland General",
    "symbol": "POR"
  },
  {
    "name": "Southport Acquisition Corp. Warrant",
    "symbol": "PORT.WS"
  },
  {
    "name": "Post",
    "symbol": "POST"
  },
  {
    "name": "Global X Cannabis ETF",
    "symbol": "POTX"
  },
  {
    "name": "INVESCO BLOOMBERG PRICING POWER ETF",
    "symbol": "POWA"
  },
  {
    "name": "Power Integrations",
    "symbol": "POWI"
  },
  {
    "name": "Powell",
    "symbol": "POWL"
  },
  {
    "name": "Outdoor Holding Company",
    "symbol": "POWW"
  },
  {
    "name": "AMMO Inc.",
    "symbol": "POWWP"
  },
  {
    "name": "Invesco Aerospace & Defense ETF",
    "symbol": "PPA"
  },
  {
    "name": "Pacific Premier",
    "symbol": "PPBI"
  },
  {
    "name": "Purple Biotech Ltd.",
    "symbol": "PPBT"
  },
  {
    "name": "Pilgrims Pride",
    "symbol": "PPC"
  },
  {
    "name": "PPD, Inc.",
    "symbol": "PPD"
  },
  {
    "name": "PUTNAM PANAGORA ESG EMERGING MARKETS EQUITY ETF",
    "symbol": "PPEM"
  },
  {
    "name": "PPG Industries Inc",
    "symbol": "PPG"
  },
  {
    "name": "VanEck Pharmaceutical ETF",
    "symbol": "PPH"
  },
  {
    "name": "PHP Ventures Acquisition Corp",
    "symbol": "PPHP"
  },
  {
    "name": "PHP Ventures Acquisition Corp Warrant",
    "symbol": "PPHPR"
  },
  {
    "name": "PHP Ventures Acquisition Corp",
    "symbol": "PPHPU"
  },
  {
    "name": "PHP Ventures Acquisition Corp Warrant",
    "symbol": "PPHPW"
  },
  {
    "name": "AXS Astoria Inflation Sensitive ETF",
    "symbol": "PPI"
  },
  {
    "name": "PUTNAM PANAGORA ESG INTERNATIONAL EQUITY ETF",
    "symbol": "PPIE"
  },
  {
    "name": "Perma-Pipe International Holdings, Inc.",
    "symbol": "PPIH"
  },
  {
    "name": "PPL Corp",
    "symbol": "PPL"
  },
  {
    "name": "abrdn Physical Platinum Shares ETF",
    "symbol": "PPLT"
  },
  {
    "name": "Post Properties",
    "symbol": "PPS"
  },
  {
    "name": "Pioneer Power Solutions",
    "symbol": "PPSI"
  },
  {
    "name": "Putnam Premier Income Trust",
    "symbol": "PPT"
  },
  {
    "name": "Perpetua Resources Corp.",
    "symbol": "PPTA"
  },
  {
    "name": "U.S. Diversified Real Estate ETF",
    "symbol": "PPTY"
  },
  {
    "name": "PGIM Nasdaq-100 Buffer 12 ETF - April",
    "symbol": "PQAP"
  },
  {
    "name": "Principal Spectrum Tax-Advantaged Dividend Active ETF",
    "symbol": "PQDI"
  },
  {
    "name": "PGIM Nasdaq-100 Buffer 12 ETF - January",
    "symbol": "PQJA"
  },
  {
    "name": "PGIM Nasdaq-100 Buffer 12 ETF - July",
    "symbol": "PQJL"
  },
  {
    "name": "PGIM Nasdaq-100 Buffer 12 ETF - October",
    "symbol": "PQOC"
  },
  {
    "name": "Permian Resources Corp",
    "symbol": "PR"
  },
  {
    "name": "ProAssurance",
    "symbol": "PRA"
  },
  {
    "name": "PRA Group Inc",
    "symbol": "PRAA"
  },
  {
    "name": "PLANROCK ALTERNATIVE GROWTH ETF",
    "symbol": "PRAE"
  },
  {
    "name": "Praxis Precision Medicines, Inc.",
    "symbol": "PRAX"
  },
  {
    "name": "FIS Biblically Responsible Risk Managed ETF",
    "symbol": "PRAY"
  },
  {
    "name": "Peak Resources LP",
    "symbol": "PRB"
  },
  {
    "name": "Porch Group, Inc.",
    "symbol": "PRCH"
  },
  {
    "name": "PARNASSUS CORE SELECT ETF",
    "symbol": "PRCS"
  },
  {
    "name": "PROCEPT BioRobotics",
    "symbol": "PRCT"
  },
  {
    "name": "Perdoceo Education Corporation",
    "symbol": "PRDO"
  },
  {
    "name": "Prenetics Global",
    "symbol": "PRE"
  },
  {
    "name": "Principal Spectrum Preferred Securities Active ETF",
    "symbol": "PREF"
  },
  {
    "name": "Prenetics Global Equity Warrant Exp 17th May 2027",
    "symbol": "PRENW"
  },
  {
    "name": "Invesco RAFI US 1000 ETF",
    "symbol": "PRF"
  },
  {
    "name": "PIMCO PREFERRED AND CAPITAL SECURITIES ACTIVE EXCHANGE-TRADED FUND",
    "symbol": "PRFD"
  },
  {
    "name": "PainReform",
    "symbol": "PRFX"
  },
  {
    "name": "Invesco RAFI US 1500 Small-Mid ETF",
    "symbol": "PRFZ"
  },
  {
    "name": "PROG Holdings, Inc.",
    "symbol": "PRG"
  },
  {
    "name": "Perrigo Co PLC",
    "symbol": "PRGO"
  },
  {
    "name": "Progress",
    "symbol": "PRGS"
  },
  {
    "name": "PRUDENTIAL FINANCIAL INC 5.950%JUNIOR SUBORD NOTES DUE 2062 USD25",
    "symbol": "PRH"
  },
  {
    "name": "Primerica",
    "symbol": "PRI"
  },
  {
    "name": "PRIORITY INCOME FUND INC 6.375% PFD SER L DUE 2029",
    "symbol": "PRIF-L"
  },
  {
    "name": "Primoris",
    "symbol": "PRIM"
  },
  {
    "name": "SPDR SSGA APOLLO IG PUBLIC & PRIVATE CREDIT ETF",
    "symbol": "PRIV"
  },
  {
    "name": "Park National",
    "symbol": "PRK"
  },
  {
    "name": "United Parks & Resorts",
    "symbol": "PRKS"
  },
  {
    "name": "Proto Labs",
    "symbol": "PRLB"
  },
  {
    "name": "Prelude Therapeutics Inc",
    "symbol": "PRLD"
  },
  {
    "name": "Pearl Holdings Acquisition Corp",
    "symbol": "PRLH"
  },
  {
    "name": "Pearl Holdings Acquisition Equity Warrant Exp 15th Dec 2026 Warrant",
    "symbol": "PRLHW"
  },
  {
    "name": "Perimeter Solutions, SA",
    "symbol": "PRM"
  },
  {
    "name": "Primo Brands Corp",
    "symbol": "PRMB"
  },
  {
    "name": "Prime Medicine, Inc.",
    "symbol": "PRME"
  },
  {
    "name": "Invesco Dorsey Wright Industrials Momentum ETF",
    "symbol": "PRN"
  },
  {
    "name": "The 3D Printing ETF",
    "symbol": "PRNT"
  },
  {
    "name": "Pros",
    "symbol": "PRO"
  },
  {
    "name": "Profound Medical Corp.",
    "symbol": "PROF"
  },
  {
    "name": "ProKidney Corp.",
    "symbol": "PROK"
  },
  {
    "name": "Prairie Operating Co.",
    "symbol": "PROP"
  },
  {
    "name": "ProSight Global, Inc.",
    "symbol": "PROS"
  },
  {
    "name": "Provident",
    "symbol": "PROV"
  },
  {
    "name": "ProPhase Labs",
    "symbol": "PRPH"
  },
  {
    "name": "Purple Innovation Inc.",
    "symbol": "PRPL"
  },
  {
    "name": "Precipio, Inc.",
    "symbol": "PRPO"
  },
  {
    "name": "ProQR Therapeutics NV",
    "symbol": "PRQR"
  },
  {
    "name": "Prudential Financial, Inc.",
    "symbol": "PRS"
  },
  {
    "name": "Peraso Inc",
    "symbol": "PRSO"
  },
  {
    "name": "Pursuit Attractions and Hospitality, Inc.",
    "symbol": "PRSU"
  },
  {
    "name": "Permrock Royalty Trust",
    "symbol": "PRT"
  },
  {
    "name": "Prothena Corp PLC",
    "symbol": "PRTA"
  },
  {
    "name": "PureTech Health PLC",
    "symbol": "PRTC"
  },
  {
    "name": "Portage Biotech Inc.",
    "symbol": "PRTG"
  },
  {
    "name": "Priority Technology Holdings Inc",
    "symbol": "PRTH"
  },
  {
    "name": "CarParts",
    "symbol": "PRTS"
  },
  {
    "name": "Prudential",
    "symbol": "PRU"
  },
  {
    "name": "Privia Health Group, Inc.",
    "symbol": "PRVA"
  },
  {
    "name": "Parnassus Value Select ETF",
    "symbol": "PRVS"
  },
  {
    "name": "Praxis Impact Large Cap Growth ETF",
    "symbol": "PRXG"
  },
  {
    "name": "Praxis Impact Large Cap Value ETF",
    "symbol": "PRXV"
  },
  {
    "name": "ParaZero Technologies Ltd",
    "symbol": "PRZO"
  },
  {
    "name": "Pluralsight",
    "symbol": "PS"
  },
  {
    "name": "Public Storage",
    "symbol": "PSA"
  },
  {
    "name": "Public Storage",
    "symbol": "PSA-N"
  },
  {
    "name": "Property Solutions Acquisition",
    "symbol": "PSACU"
  },
  {
    "name": "Property Solutions Acquisition Corp Warrant",
    "symbol": "PSACW"
  },
  {
    "name": "Palmer Square Capital BDC Inc.",
    "symbol": "PSBD"
  },
  {
    "name": "Principal U.S. Small-Cap Multi-Factor ETF",
    "symbol": "PSC"
  },
  {
    "name": "Invesco S&P SmallCap Consumer Staples ETF",
    "symbol": "PSCC"
  },
  {
    "name": "Invesco S&P SmallCap Consumer Discretionary ETF",
    "symbol": "PSCD"
  },
  {
    "name": "Invesco S&P SmallCap Energy ETF",
    "symbol": "PSCE"
  },
  {
    "name": "Invesco S&P SmallCap Financials ETF",
    "symbol": "PSCF"
  },
  {
    "name": "Invesco S&P SmallCap Health Care ETF",
    "symbol": "PSCH"
  },
  {
    "name": "Invesco S&P SmallCap Industrials ETF",
    "symbol": "PSCI"
  },
  {
    "name": "Pacer Swan SOS Conservative (July) ETF",
    "symbol": "PSCJ"
  },
  {
    "name": "Invesco S&P SmallCap Materials ETF",
    "symbol": "PSCM"
  },
  {
    "name": "Pacer Swan SOS Conservative (October) ETF",
    "symbol": "PSCQ"
  },
  {
    "name": "Invesco S&P SmallCap Information Technology ETF",
    "symbol": "PSCT"
  },
  {
    "name": "Invesco S&P SmallCap Utilities & Communication Services ETF",
    "symbol": "PSCU"
  },
  {
    "name": "Pacer Swan SOS Conservative (April) ETF",
    "symbol": "PSCW"
  },
  {
    "name": "Pacer Swan SOS Conservative (January) ETF",
    "symbol": "PSCX"
  },
  {
    "name": "PGIM SHORT DURATION MULTI-SECTOR BOND ETF",
    "symbol": "PSDM"
  },
  {
    "name": "Prospect Capital",
    "symbol": "PSEC"
  },
  {
    "name": "Innovator U.S. Equity Power Buffer ETF - September",
    "symbol": "PSEP"
  },
  {
    "name": "Principal Quality ETF",
    "symbol": "PSET"
  },
  {
    "name": "Cohen & Steers Select Preferred and Income Fund",
    "symbol": "PSF"
  },
  {
    "name": "Pacer Swan SOS Flex (January) ETF",
    "symbol": "PSFD"
  },
  {
    "name": "Paysafe Ltd",
    "symbol": "PSFE"
  },
  {
    "name": "PAYSAFE LTD C/W 30/03/26(PAYSAFEPAR)USD11.5",
    "symbol": "PSFE.WS"
  },
  {
    "name": "Pacer Swan SOS Fund of Funds ETF",
    "symbol": "PSFF"
  },
  {
    "name": "Pacer Swan SOS Flex (July) ETF",
    "symbol": "PSFJ"
  },
  {
    "name": "Pacer Swan SOS Flex (April) ETF",
    "symbol": "PSFM"
  },
  {
    "name": "Pacer Swan SOS Flex (October) ETF",
    "symbol": "PSFO"
  },
  {
    "name": "PGIM Short Duration High Yield ETF",
    "symbol": "PSH"
  },
  {
    "name": "Performance Shipping Inc.",
    "symbol": "PSHG"
  },
  {
    "name": "INVESCO SEMICONDUCTORS ETF",
    "symbol": "PSI"
  },
  {
    "name": "PS International",
    "symbol": "PSIG"
  },
  {
    "name": "AdvisorShares Psychedelics ETF",
    "symbol": "PSIL"
  },
  {
    "name": "Power Solutions International, Inc.",
    "symbol": "PSIX"
  },
  {
    "name": "SPDR ICE Preferred Securities ETF",
    "symbol": "PSK"
  },
  {
    "name": "Invesco Dorsey Wright Consumer Staples Momentum ETF",
    "symbol": "PSL"
  },
  {
    "name": "Sprott Physical Silver Trust",
    "symbol": "PSLV"
  },
  {
    "name": "Pacer Swan SOS Moderate (January) ETF",
    "symbol": "PSMD"
  },
  {
    "name": "Pacer Swan SOS Moderate (July) ETF",
    "symbol": "PSMJ"
  },
  {
    "name": "Pacer Swan SOS Moderate (October) ETF",
    "symbol": "PSMO"
  },
  {
    "name": "Pacer Swan SOS Moderate (April) ETF",
    "symbol": "PSMR"
  },
  {
    "name": "Pricesmart",
    "symbol": "PSMT"
  },
  {
    "name": "Parsons Corp",
    "symbol": "PSN"
  },
  {
    "name": "Personalis",
    "symbol": "PSNL"
  },
  {
    "name": "Polestar Automotive",
    "symbol": "PSNY"
  },
  {
    "name": "Polestar Automotive Warrant",
    "symbol": "PSNYW"
  },
  {
    "name": "Pearson PLC",
    "symbol": "PSO"
  },
  {
    "name": "Invesco Global Listed Private Equity ETF",
    "symbol": "PSP"
  },
  {
    "name": "ProShares Short QQQ",
    "symbol": "PSQ"
  },
  {
    "name": "Palmer Square CLO Senior Debt ETF",
    "symbol": "PSQA"
  },
  {
    "name": "PSQ HOLDINGS INC",
    "symbol": "PSQH"
  },
  {
    "name": "PSQ Holdings, Inc.",
    "symbol": "PSQH.WS"
  },
  {
    "name": "Palmer Square Credit Opportunities ETF",
    "symbol": "PSQO"
  },
  {
    "name": "Invesco Active U.S. Real Estate ETF",
    "symbol": "PSR"
  },
  {
    "name": "ProShares UltraShort Lehman 7-10 Year Treasury",
    "symbol": "PST"
  },
  {
    "name": "Pure Storage",
    "symbol": "PSTG"
  },
  {
    "name": "Pershing Square Tontine Holdings Warrants 2025/07/24 23C",
    "symbol": "PSTH.WS"
  },
  {
    "name": "Postal Realty Trust, Inc.",
    "symbol": "PSTL"
  },
  {
    "name": "INNOVATOR POWER BUFFER STEP-UP STRATEGY ETF",
    "symbol": "PSTP"
  },
  {
    "name": "PeakShares Sector Rotation ETF",
    "symbol": "PSTR"
  },
  {
    "name": "Plus Therapeutics, Inc.",
    "symbol": "PSTV"
  },
  {
    "name": "Pershing Square USA, Ltd.",
    "symbol": "PSUS"
  },
  {
    "name": "XTRACKERS CYBERSECURITY SELECT EQUITY ETF",
    "symbol": "PSWD"
  },
  {
    "name": "Phillips 66",
    "symbol": "PSX"
  },
  {
    "name": "Pintec Technology",
    "symbol": "PT"
  },
  {
    "name": "Cohen & Steers Tax-Advantaged Preferred Securities and Income Fund",
    "symbol": "PTA"
  },
  {
    "name": "Pacer Trendpilot US Bond ETF",
    "symbol": "PTBD"
  },
  {
    "name": "PTC Inc",
    "symbol": "PTC"
  },
  {
    "name": "PTC Therapeutics",
    "symbol": "PTCT"
  },
  {
    "name": "Global X PropTech ETF",
    "symbol": "PTEC"
  },
  {
    "name": "Patterson-UTI",
    "symbol": "PTEN"
  },
  {
    "name": "Pacer Trendpilot European Index ETF",
    "symbol": "PTEU"
  },
  {
    "name": "Invesco Dorsey Wright Technology Momentum ETF",
    "symbol": "PTF"
  },
  {
    "name": "Protagonist Therapeutics",
    "symbol": "PTGX"
  },
  {
    "name": "Invesco Dorsey Wright Healthcare Momentum ETF",
    "symbol": "PTH"
  },
  {
    "name": "Pheton Holdings Ltd",
    "symbol": "PTHL"
  },
  {
    "name": "PELTHOS THERAPEUTICS INC",
    "symbol": "PTHS"
  },
  {
    "name": "Pacer Trendpilot International ETF",
    "symbol": "PTIN"
  },
  {
    "name": "GraniteShares 2x Long PLTR Daily ETF",
    "symbol": "PTIR"
  },
  {
    "name": "Protagenic Therapeutics Inc",
    "symbol": "PTIX"
  },
  {
    "name": "PROTAGENIC THERAPEUTICS INC C/WTS 29/04/2026 (TO PUR COM)",
    "symbol": "PTIXW"
  },
  {
    "name": "Inspire 500 ETF",
    "symbol": "PTL"
  },
  {
    "name": "Pacer Trendpilot US Large Cap ETF",
    "symbol": "PTLC"
  },
  {
    "name": "Petrolink Energy Limited",
    "symbol": "PTLE"
  },
  {
    "name": "Portillo’s Inc.",
    "symbol": "PTLO"
  },
  {
    "name": "Pacer Trendpilot US Mid Cap ETF",
    "symbol": "PTMC"
  },
  {
    "name": "Portman Ridge Finance Corporation",
    "symbol": "PTMN"
  },
  {
    "name": "Pitanium Limited",
    "symbol": "PTNM"
  },
  {
    "name": "Pacer Trendpilot 100 ETF",
    "symbol": "PTNQ"
  },
  {
    "name": "Peloton Interactive, Inc.",
    "symbol": "PTON"
  },
  {
    "name": "pgim total return bond etf",
    "symbol": "PTRB"
  },
  {
    "name": "PIMCO Corporate and Income Opportunity Fund",
    "symbol": "PTY"
  },
  {
    "name": "PubMatic, Inc.",
    "symbol": "PUBM"
  },
  {
    "name": "Invesco Dorsey Wright Utilities Momentum ETF",
    "symbol": "PUI"
  },
  {
    "name": "Prudential PLC",
    "symbol": "PUK"
  },
  {
    "name": "Pulmatrix",
    "symbol": "PULM"
  },
  {
    "name": "PGIM Ultra Short Bond ETF",
    "symbol": "PULS"
  },
  {
    "name": "PUTNAM ESG ULTRA SHORT ETF",
    "symbol": "PULT"
  },
  {
    "name": "Propetro Holding Corp.",
    "symbol": "PUMP"
  },
  {
    "name": "PGIM Ultra Short Municipal Bond ETF",
    "symbol": "PUSH"
  },
  {
    "name": "Cboe Validus S&P 500 Dynamic PutWrite Index ETF",
    "symbol": "PUTD"
  },
  {
    "name": "Putnam Focused Large Cap Value ETF",
    "symbol": "PVAL"
  },
  {
    "name": "Provident",
    "symbol": "PVBC"
  },
  {
    "name": "TrueShares ConVex Protect ETF",
    "symbol": "PVEX"
  },
  {
    "name": "PVH Corp",
    "symbol": "PVH"
  },
  {
    "name": "Invesco Floating Rate Municipal Income ETF",
    "symbol": "PVI"
  },
  {
    "name": "Enduro Royalty Trust",
    "symbol": "PVL"
  },
  {
    "name": "Palvella Therapeutics",
    "symbol": "PVLA"
  },
  {
    "name": "Power",
    "symbol": "PW"
  },
  {
    "name": "Invesco Large Cap Growth ETF",
    "symbol": "PWB"
  },
  {
    "name": "MACQUARIE ENERGY TRANSITION ETF",
    "symbol": "PWER"
  },
  {
    "name": "Prestige Wealth Inc.",
    "symbol": "PWM"
  },
  {
    "name": "Penns Woods",
    "symbol": "PWOD"
  },
  {
    "name": "Perella Weinberg Partners",
    "symbol": "PWP"
  },
  {
    "name": "Quanta",
    "symbol": "PWR"
  },
  {
    "name": "TCW Transform Systems ETF",
    "symbol": "PWRD"
  },
  {
    "name": "Pacer WealthShield ETF",
    "symbol": "PWS"
  },
  {
    "name": "Invesco Large Cap Value ETF",
    "symbol": "PWV"
  },
  {
    "name": "Invesco California AMT-Free Municipal Bond ETF",
    "symbol": "PWZ"
  },
  {
    "name": "P10, INC.",
    "symbol": "PX"
  },
  {
    "name": "Pioneer Natural Resources",
    "symbol": "PXD"
  },
  {
    "name": "Pixie Dust Technologies, Inc.",
    "symbol": "PXDT"
  },
  {
    "name": "Invesco Energy Exploration & Production ETF",
    "symbol": "PXE"
  },
  {
    "name": "Invesco RAFI Developed Markets ex-U.S. ETF",
    "symbol": "PXF"
  },
  {
    "name": "Invesco RAFI Emerging Markets ETF",
    "symbol": "PXH"
  },
  {
    "name": "Invesco Dorsey Wright Energy Momentum ETF",
    "symbol": "PXI"
  },
  {
    "name": "Invesco Oil & Gas Services ETF",
    "symbol": "PXJ"
  },
  {
    "name": "Pixelworks",
    "symbol": "PXLW"
  },
  {
    "name": "Pyxis Tankers",
    "symbol": "PXS"
  },
  {
    "name": "Pyxis Tankers Inc",
    "symbol": "PXSAP"
  },
  {
    "name": "Pyxis Tankers Equity Warrant Exp 19th Aug 2025",
    "symbol": "PXSAW"
  },
  {
    "name": "Principal Value ETF",
    "symbol": "PY"
  },
  {
    "name": "PIMCO MULTI SECTOR BOND ACTIVE ETF",
    "symbol": "PYLD"
  },
  {
    "name": "PIMCO New York Municipal Income Fund III",
    "symbol": "PYN"
  },
  {
    "name": "PolyPid Ltd.",
    "symbol": "PYPD"
  },
  {
    "name": "Leverage Shares 2X Long PYPL Daily ETF",
    "symbol": "PYPG"
  },
  {
    "name": "PayPal",
    "symbol": "PYPL"
  },
  {
    "name": "YieldMax PYPL Option Income Strategy ETF",
    "symbol": "PYPY"
  },
  {
    "name": "PPLUS Trust Series RRD-1",
    "symbol": "PYS"
  },
  {
    "name": "PPLUS Trust Series GSC-2",
    "symbol": "PYT"
  },
  {
    "name": "Pyxis Oncology, Inc.",
    "symbol": "PYXS"
  },
  {
    "name": "Invesco Dorsey Wright Basic Materials Momentum ETF",
    "symbol": "PYZ"
  },
  {
    "name": "Invesco National AMT-Free Municipal Bond ETF",
    "symbol": "PZA"
  },
  {
    "name": "PIMCO California Municipal Income Fund III",
    "symbol": "PZC"
  },
  {
    "name": "Paramount Gold Nevada",
    "symbol": "PZG"
  },
  {
    "name": "Invesco New York AMT-Free Municipal Bond ETF",
    "symbol": "PZT"
  },
  {
    "name": "Papa John's",
    "symbol": "PZZA"
  },
  {
    "name": "First Trust NASDAQ ABA Community Bank Index Fund",
    "symbol": "QABA"
  },
  {
    "name": "NYLI Hedge Multi-Strategy Tracker ETF",
    "symbol": "QAI"
  },
  {
    "name": "Xtrackers Russell 1000 US QARP ETF",
    "symbol": "QARP"
  },
  {
    "name": "iShares MSCI Qatar ETF",
    "symbol": "QAT"
  },
  {
    "name": "ProShares Nasdaq-100 Dynamic Buffer ETF",
    "symbol": "QB"
  },
  {
    "name": "TrueShares Quarterly Bear Hedge ETF",
    "symbol": "QBER"
  },
  {
    "name": "Innovator Uncapped Bitcoin 20 Floor ETF - Quarterly",
    "symbol": "QBF"
  },
  {
    "name": "Invesco Top QQQ ETF",
    "symbol": "QBIG"
  },
  {
    "name": "AllianzIM U.S. Equity Buffer15 ETF",
    "symbol": "QBSF"
  },
  {
    "name": "D-Wave Quantum Inc.",
    "symbol": "QBTS"
  },
  {
    "name": "D-WAVE QUANTUM INC C/WTS 05/08/2027 (TO PUR COM)",
    "symbol": "QBTS.WS"
  },
  {
    "name": "Tradr 2X Long QBTS Daily ETF",
    "symbol": "QBTX"
  },
  {
    "name": "Innovator Nasdaq-100 10 Buffer ETF - Quarterly",
    "symbol": "QBUF"
  },
  {
    "name": "TrueShares Quarterly Bull Hedge ETF",
    "symbol": "QBUL"
  },
  {
    "name": "FT Vest Nasdaq-100 Conservative Buffer ETF - April",
    "symbol": "QCAP"
  },
  {
    "name": "FT Vest Nasdaq-100 Conservative Buffer ETF - January",
    "symbol": "QCJA"
  },
  {
    "name": "FT Vest Nasdaq-100 Conservative Buffer ETF - July-S",
    "symbol": "QCJL"
  },
  {
    "name": "First Trust NASDAQ Clean Edge Green Energy Index Fund",
    "symbol": "QCLN"
  },
  {
    "name": "Global X NASDAQ 100 Collar 95-110 ETF",
    "symbol": "QCLR"
  },
  {
    "name": "Direxion Daily QCOM Bear 1X Shares",
    "symbol": "QCMD"
  },
  {
    "name": "GraniteShares 2x Long QCOM Daily ETF",
    "symbol": "QCML"
  },
  {
    "name": "Direxion Daily QCOM Bull 2X Shares",
    "symbol": "QCMU"
  },
  {
    "name": "FT Vest Nasdaq-100 Conservative Buffer ETF - October",
    "symbol": "QCOC"
  },
  {
    "name": "Qualcomm",
    "symbol": "QCOM"
  },
  {
    "name": "American Century Quality Convertible Securities ETF",
    "symbol": "QCON"
  },
  {
    "name": "QCR Holdings Inc",
    "symbol": "QCRH"
  },
  {
    "name": "Qudian Inc.",
    "symbol": "QD"
  },
  {
    "name": "Global X S&P 500 Quality Dividend Covered Call ETF",
    "symbol": "QDCC"
  },
  {
    "name": "FT Vest Nasdaq-100 Buffer ETF - December",
    "symbol": "QDEC"
  },
  {
    "name": "FlexShares Quality Dividend Defensive Index Fund",
    "symbol": "QDEF"
  },
  {
    "name": "Quidel",
    "symbol": "QDEL"
  },
  {
    "name": "FlexShares Quality Dividend Index Fund",
    "symbol": "QDF"
  },
  {
    "name": "Global X S&P 500 Quality Dividend ETF",
    "symbol": "QDIV"
  },
  {
    "name": "Pacer Metaurus US Large Cap Dividend Multiplier 400 ETF",
    "symbol": "QDPL"
  },
  {
    "name": "Quadro Acquisition One Corp",
    "symbol": "QDRO"
  },
  {
    "name": "Quadro Acquisition One Corp Unit 1 CL A & 1/3 RED WT EXP",
    "symbol": "QDROU"
  },
  {
    "name": "Quadro Acquisition One Corp C/WTS 30/06/2026 (TO PUR COM)",
    "symbol": "QDROW"
  },
  {
    "name": "Roundhill N-100 0DTE Covered Call Strategy ETF",
    "symbol": "QDTE"
  },
  {
    "name": "YIELDMAX NASDAQ 100 0DTE COVERED CALL STRATEGY ETF",
    "symbol": "QDTY"
  },
  {
    "name": "Amplify CWP Growth & Income ETF",
    "symbol": "QDVO"
  },
  {
    "name": "DailyDelta Q100 Downside Option Strategy ETF",
    "symbol": "QDWN"
  },
  {
    "name": "SPDR MSCI EAFE StrategicFactors ETF",
    "symbol": "QEFA"
  },
  {
    "name": "SPDR MSCI Emerging Markets StrategicFactors ETF",
    "symbol": "QEMM"
  },
  {
    "name": "QUETTA ACQUISITION CORPORATION",
    "symbol": "QETA"
  },
  {
    "name": "QUETTA ACQUISITION CORPORATION COM USD0.0001 (SUB RIGHTS 30/11/2024)",
    "symbol": "QETAR"
  },
  {
    "name": "Quetta Acquisition Corp.",
    "symbol": "QETAU"
  },
  {
    "name": "Invesco Galaxy Ethereum ETF",
    "symbol": "QETH"
  },
  {
    "name": "Qifu Technology",
    "symbol": "QFIN"
  },
  {
    "name": "Innovator Nasdaq-100 Managed Floor ETF",
    "symbol": "QFLR"
  },
  {
    "name": "Qiagen NV",
    "symbol": "QGEN"
  },
  {
    "name": "Horizon Nasdaq-100 Defined Risk ETF",
    "symbol": "QGRD"
  },
  {
    "name": "American Century U.S. Quality Growth ETF",
    "symbol": "QGRO"
  },
  {
    "name": "WISDOMTREE U.S. QUALITY GROWTH FUND",
    "symbol": "QGRW"
  },
  {
    "name": "Quhuo",
    "symbol": "QH"
  },
  {
    "name": "INNOVATOR HEDGED NASDAQ-100 ETF",
    "symbol": "QHDG"
  },
  {
    "name": "WisdomTree U.S. High Yield Corporate Bond Fund",
    "symbol": "QHY"
  },
  {
    "name": "ProShares UltraShort QQQ",
    "symbol": "QID"
  },
  {
    "name": "Indexperts Quality Earnings Focused ETF",
    "symbol": "QIDX"
  },
  {
    "name": "WisdomTree U.S. Corporate Bond Fund",
    "symbol": "QIG"
  },
  {
    "name": "American Century Quality Diversified International ETF",
    "symbol": "QINT"
  },
  {
    "name": "Quipt Home Medical Corp.",
    "symbol": "QIPT"
  },
  {
    "name": "SIMPLIFY MULTI-QIS ALTERNATIVE ETF",
    "symbol": "QIS"
  },
  {
    "name": "QIWI Plc",
    "symbol": "QIWI"
  },
  {
    "name": "FT Vest Nasdaq-100 Buffer ETF - June",
    "symbol": "QJUN"
  },
  {
    "name": "FlexShares US Quality Large Cap Index Fund",
    "symbol": "QLC"
  },
  {
    "name": "ProShares Ultra QQQ",
    "symbol": "QLD"
  },
  {
    "name": "Qualigen Therapeutics, Inc.",
    "symbol": "QLGN"
  },
  {
    "name": "iShares Aaa - A Rated Corporate Bond ETF",
    "symbol": "QLTA"
  },
  {
    "name": "GMO International Quality ETF",
    "symbol": "QLTI"
  },
  {
    "name": "GMO U.S. QUALITY ETF",
    "symbol": "QLTY"
  },
  {
    "name": "FlexShares US Quality Low Volatility Index Fund",
    "symbol": "QLV"
  },
  {
    "name": "FlexShares Developed Markets ex-US Quality Low Volatility Index Fund",
    "symbol": "QLVD"
  },
  {
    "name": "FlexShares Emerging Markets Quality Low Volatility Index Fund",
    "symbol": "QLVE"
  },
  {
    "name": "Qualys",
    "symbol": "QLYS"
  },
  {
    "name": "FT Vest Nasdaq-100 Moderate Buffer ETF - August",
    "symbol": "QMAG"
  },
  {
    "name": "FT Vest Nasdaq-100 Buffer ETF - March",
    "symbol": "QMAR"
  },
  {
    "name": "QUANTUM CORP",
    "symbol": "QMCO"
  },
  {
    "name": "FT VEST NASDAQ-100 MODERATE BUFFER ETF - FEBRUARY",
    "symbol": "QMFE"
  },
  {
    "name": "WISDOMTREE U.S. MIDCAP QUALITY GROWTH FUND",
    "symbol": "QMID"
  },
  {
    "name": "QMMM Holdings Limited.",
    "symbol": "QMMM"
  },
  {
    "name": "FT Vest Nasdaq-100 Moderate Buffer ETF - May",
    "symbol": "QMMY"
  },
  {
    "name": "FT Vest Nasdaq-100 Moderate Buffer ETF - November",
    "symbol": "QMNV"
  },
  {
    "name": "Alpha Architect U.S. Quantitative Momentum ETF",
    "symbol": "QMOM"
  },
  {
    "name": "Quince Therapeutics, Inc.",
    "symbol": "QNCX"
  },
  {
    "name": "NASDAQ Internet",
    "symbol": "QNET"
  },
  {
    "name": "Nasdaq China US Internet Tiger Index",
    "symbol": "QNETCN"
  },
  {
    "name": "Quanergy Systems Warrant",
    "symbol": "QNGY.WS"
  },
  {
    "name": "Qiniu Limited",
    "symbol": "QNIU"
  },
  {
    "name": "Quoin Pharmaceuticals",
    "symbol": "QNRX"
  },
  {
    "name": "QuinStreet",
    "symbol": "QNST"
  },
  {
    "name": "Quantum Biopharma Ltd.",
    "symbol": "QNTM"
  },
  {
    "name": "iShares Nasdaq-100 ex Top 30 ETF",
    "symbol": "QNXT"
  },
  {
    "name": "Qomolangma Acquisition Corp",
    "symbol": "QOMO"
  },
  {
    "name": "Qomolangma Acquisition Corp",
    "symbol": "QOMOU"
  },
  {
    "name": "Qomolangma Acquisition Corp Warrant",
    "symbol": "QOMOW"
  },
  {
    "name": "INVESCO NASDAQ FREE CASH FLOW ACHIEVERS ETF",
    "symbol": "QOWZ"
  },
  {
    "name": "American Century Quality Preferred ETF",
    "symbol": "QPFF"
  },
  {
    "name": "AdvisorShares Q Dynamic Growth ETF",
    "symbol": "QPX"
  },
  {
    "name": "Invesco QQQ Income Advantage ETF",
    "symbol": "QQA"
  },
  {
    "name": "PROSHARES ULTRASHORT TOP QQQ",
    "symbol": "QQDN"
  },
  {
    "name": "First Trust NASDAQ-100 Equal Weighted Index Fund",
    "symbol": "QQEW"
  },
  {
    "name": "HCM Defender 100 Index ETF",
    "symbol": "QQH"
  },
  {
    "name": "Invesco QQQ Hedged Advantage ETF",
    "symbol": "QQHG"
  },
  {
    "name": "INVESCO ESG NASDAQ NEXT GEN 100 ETF",
    "symbol": "QQJG"
  },
  {
    "name": "Invesco QQQ Low Volatility ETF",
    "symbol": "QQLV"
  },
  {
    "name": "INVESCO ESG NASDAQ 100 ETF",
    "symbol": "QQMG"
  },
  {
    "name": "Invesco QQQ",
    "symbol": "QQQ"
  },
  {
    "name": "ProShares Nasdaq-100 Dorsey Wright Momentum ETF",
    "symbol": "QQQA"
  },
  {
    "name": "Direxion Daily Magnificent 7 Bear 1X Shares",
    "symbol": "QQQD"
  },
  {
    "name": "Direxion NASDAQ-100 Equal Weighted Index Shares",
    "symbol": "QQQE"
  },
  {
    "name": "Pacer Nasdaq 100 Top 50 Cash Cows Growth Leaders ETF",
    "symbol": "QQQG"
  },
  {
    "name": "NEOS NASDAQ-100 HEDGED EQUITY INCOME ETF",
    "symbol": "QQQH"
  },
  {
    "name": "NEOS Nasdaq 100 High Income ETF",
    "symbol": "QQQI"
  },
  {
    "name": "Invesco NASDAQ Next Gen 100 ETF",
    "symbol": "QQQJ"
  },
  {
    "name": "Invesco NASDAQ 100 ETF",
    "symbol": "QQQM"
  },
  {
    "name": "Tradr 2X Long Innovation 100 Quarterly ETF",
    "symbol": "QQQP"
  },
  {
    "name": "INVESCO NASDAQ FUTURE GEN 200 ETF",
    "symbol": "QQQS"
  },
  {
    "name": "Defiance Nasdaq 100 Income Target ETF",
    "symbol": "QQQT"
  },
  {
    "name": "Direxion Daily Magnificent 7 Bull 2X Shares",
    "symbol": "QQQU"
  },
  {
    "name": "Tradr 2X Long Triple Q Weekly ETF",
    "symbol": "QQQW"
  },
  {
    "name": "Nuveen NASDAQ 100 Dynamic Overwrite Fund",
    "symbol": "QQQX"
  },
  {
    "name": "Defiance Nasdaq 100 Enhanced Options & 0DTE Income ETF",
    "symbol": "QQQY"
  },
  {
    "name": "PROSHARES ULTRA TOP QQQ",
    "symbol": "QQUP"
  },
  {
    "name": "Pacer Cash COWZ 100-Nasdaq 100 Rotator ETF",
    "symbol": "QQWZ"
  },
  {
    "name": "First Trust NASDAQ-100 Ex-Technology Sector Index Fund",
    "symbol": "QQXT"
  },
  {
    "name": "QRAFT AI-Enhanced U.S. Large Cap ETF",
    "symbol": "QRFT"
  },
  {
    "name": "Quest Resource",
    "symbol": "QRHC"
  },
  {
    "name": "Global X NASDAQ 100 Risk Managed Income ETF",
    "symbol": "QRMI"
  },
  {
    "name": "Qorvo",
    "symbol": "QRVO"
  },
  {
    "name": "Quantumscape Corp.",
    "symbol": "QS"
  },
  {
    "name": "Quantumscape Corp Warrant",
    "symbol": "QS.WS"
  },
  {
    "name": "QUARTZSEA ACQUISITION CORPORATION",
    "symbol": "QSEA"
  },
  {
    "name": "Quartzsea Acquisition Corp",
    "symbol": "QSEAR"
  },
  {
    "name": "Quartzsea Acquisition Corp.",
    "symbol": "QSEAU"
  },
  {
    "name": "QuantaSing Group Limited",
    "symbol": "QSG"
  },
  {
    "name": "Quantum-Si Inc.",
    "symbol": "QSI"
  },
  {
    "name": "Quantum-Si Inc. Warrant",
    "symbol": "QSIAW"
  },
  {
    "name": "WisdomTree U.S. Short-Term Corporate Bond Fund",
    "symbol": "QSIG"
  },
  {
    "name": "Pacer Metaurus Nasdaq-100 Dividend Multiplier 600 ETF",
    "symbol": "QSIX"
  },
  {
    "name": "WISDOMTREE U.S. SMALLCAP QUALITY GROWTH FUND",
    "symbol": "QSML"
  },
  {
    "name": "FT Vest Nasdaq-100 Buffer ETF - September",
    "symbol": "QSPT"
  },
  {
    "name": "Restaurant",
    "symbol": "QSR"
  },
  {
    "name": "Innovator Growth Accelerated Plus ETF - April",
    "symbol": "QTAP"
  },
  {
    "name": "First Trust NASDAQ-100 Technology Sector Index Fund",
    "symbol": "QTEC"
  },
  {
    "name": "Innovator Growth Accelerated Plus ETF - January",
    "symbol": "QTJA"
  },
  {
    "name": "Innovator Growth Accelerated Plus ETF - July",
    "symbol": "QTJL"
  },
  {
    "name": "Innovator Growth Accelerated Plus ETF - October",
    "symbol": "QTOC"
  },
  {
    "name": "iShares Nasdaq Top 30 Stocks ETF",
    "symbol": "QTOP"
  },
  {
    "name": "North Square RCIM Tax-Advantaged Preferred and Income Securities ETF",
    "symbol": "QTPI"
  },
  {
    "name": "Global X NASDAQ 100 Tail Risk ETF",
    "symbol": "QTR"
  },
  {
    "name": "Quanterix Corp",
    "symbol": "QTRX"
  },
  {
    "name": "QTS Realty Trust Inc",
    "symbol": "QTS"
  },
  {
    "name": "Q32 Bio Inc.",
    "symbol": "QTTB"
  },
  {
    "name": "Defiance Quantum ETF",
    "symbol": "QTUM"
  },
  {
    "name": "Q2 Hldgs Inc",
    "symbol": "QTWO"
  },
  {
    "name": "Quad/Graphics",
    "symbol": "QUAD"
  },
  {
    "name": "iShares MSCI USA Quality Factor ETF",
    "symbol": "QUAL"
  },
  {
    "name": "Quantum Computing Inc.",
    "symbol": "QUBT"
  },
  {
    "name": "Tradr 2X Long QUBT Daily ETF",
    "symbol": "QUBX"
  },
  {
    "name": "QuickLogic",
    "symbol": "QUIK"
  },
  {
    "name": "ETRACS 2x Leveraged MSCI US Quality Factor TR ETN",
    "symbol": "QULL"
  },
  {
    "name": "Daily Delta Q100 Upside Option Strategy ETF",
    "symbol": "QUP"
  },
  {
    "name": "uniQure NV",
    "symbol": "QURE"
  },
  {
    "name": "SPDR MSCI USA StrategicFactors ETF",
    "symbol": "QUS"
  },
  {
    "name": "VISTASHARES TARGET 15 USA QUALITY INCOME ETF",
    "symbol": "QUSA"
  },
  {
    "name": "HARTFORD QUALITY VALUE ETF",
    "symbol": "QUVU"
  },
  {
    "name": "Alpha Architect U.S. Quantitative Value ETF",
    "symbol": "QVAL"
  },
  {
    "name": "QVC Inc",
    "symbol": "QVCC"
  },
  {
    "name": "QVC, Inc.",
    "symbol": "QVCD"
  },
  {
    "name": "QVC Group Inc.",
    "symbol": "QVCGA"
  },
  {
    "name": "QVC Group Inc.",
    "symbol": "QVCGP"
  },
  {
    "name": "Invesco S&P 500 QVM Multi-factor ETF",
    "symbol": "QVML"
  },
  {
    "name": "Invesco S&P MidCap 400 QVM Multi-factor ETF",
    "symbol": "QVMM"
  },
  {
    "name": "Invesco S&P SmallCap 600 QVM Multi-factor ETF",
    "symbol": "QVMS"
  },
  {
    "name": "Q3 ALL-SEASON ACTIVE ROTATION ETF",
    "symbol": "QVOY"
  },
  {
    "name": "SPDR MSCI World StrategicFactors ETF",
    "symbol": "QWLD"
  },
  {
    "name": "QXO Inc",
    "symbol": "QXO"
  },
  {
    "name": "QXO Inc",
    "symbol": "QXO-B"
  },
  {
    "name": "QXO INC DEP SH REP 1/20TH INT CONV PFD SER B WI",
    "symbol": "QXO.PRB"
  },
  {
    "name": "SGI ENHANCED NASDAQ-100 ETF",
    "symbol": "QXQ"
  },
  {
    "name": "Global X Nasdaq 100 Covered Call ETF",
    "symbol": "QYLD"
  },
  {
    "name": "GLOBAL X NASDAQ 100 ESG COVERED CALL ETF",
    "symbol": "QYLE"
  },
  {
    "name": "Nasdaq 100 Covered Call & Growth ETF",
    "symbol": "QYLG"
  },
  {
    "name": "Ryder",
    "symbol": "R"
  },
  {
    "name": "Brookfield Real Assets Income Fund Inc.",
    "symbol": "RA"
  },
  {
    "name": "SMI 3Fourteen REAL Asset Allocation ETF",
    "symbol": "RAA"
  },
  {
    "name": "Reckoner Leveraged AAA CLO ETF",
    "symbol": "RAAA"
  },
  {
    "name": "Revolution Acceleration Acquisition Corp",
    "symbol": "RAACU"
  },
  {
    "name": "Real Asset Acquisition Corp",
    "symbol": "RAAQ"
  },
  {
    "name": "Real Asset Acquisition Corp.",
    "symbol": "RAAQU"
  },
  {
    "name": "REAL ASSET ACQUISITION CORP C/WTS 24/04/2030(TO PUR COM)",
    "symbol": "RAAQW"
  },
  {
    "name": "VanEck Real Assets ETF",
    "symbol": "RAAX"
  },
  {
    "name": "Rithm Acquisition Corp",
    "symbol": "RAC"
  },
  {
    "name": "RITHM ACQUISITION CORP UNIT 1 CL A & 1/3 WT EXP",
    "symbol": "RAC.U"
  },
  {
    "name": "RITHM ACQUISITION CORP C/WTS (TO PUR COM)",
    "symbol": "RAC.WS"
  },
  {
    "name": "Ferrari NV",
    "symbol": "RACE"
  },
  {
    "name": "Relativity Acquisition Corp",
    "symbol": "RACY"
  },
  {
    "name": "Relativity Acquisition Corp",
    "symbol": "RACYU"
  },
  {
    "name": "RADIOPHARM THERANOSTICS LIMITED SPON ADR EACH REP 300 ORD",
    "symbol": "RADX"
  },
  {
    "name": "PIMCO RAFI ESG U.S. ETF",
    "symbol": "RAFE"
  },
  {
    "name": "FreightCar America",
    "symbol": "RAIL"
  },
  {
    "name": "Rain Enhancement Technologies",
    "symbol": "RAIN"
  },
  {
    "name": "Rain Enhancement Technologies Holdco Equity Warrants Exp 31st Dec 2029 Warrant",
    "symbol": "RAINW"
  },
  {
    "name": "Ralliant Corporation",
    "symbol": "RAL"
  },
  {
    "name": "RALLIANT CORPORATION",
    "symbol": "RAL.WI"
  },
  {
    "name": "LiveRamp Holdings, Inc.",
    "symbol": "RAMP"
  },
  {
    "name": "RanMarine Technology B.V.",
    "symbol": "RAN"
  },
  {
    "name": "Rand Capital",
    "symbol": "RAND"
  },
  {
    "name": "Range Capital Acquisition Corp",
    "symbol": "RANG"
  },
  {
    "name": "Range Capital Acquisition Corp",
    "symbol": "RANGR"
  },
  {
    "name": "RANGE CAP ACQUISITION CORP UNIT 1 COM & 1 RT",
    "symbol": "RANGU"
  },
  {
    "name": "Rani Therapeutics Holdings",
    "symbol": "RANI"
  },
  {
    "name": "Rapport Therapeutics, Inc.",
    "symbol": "RAPP"
  },
  {
    "name": "RAPT Therapeutics, Inc.",
    "symbol": "RAPT"
  },
  {
    "name": "Ultragenyx Pharmaceutical",
    "symbol": "RARE"
  },
  {
    "name": "Global X Interest Rate Hedge ETF",
    "symbol": "RATE"
  },
  {
    "name": "Rave Restaurant",
    "symbol": "RAVE"
  },
  {
    "name": "FLEXSHARES ULTRA-SHORT INCOME FUND",
    "symbol": "RAVI"
  },
  {
    "name": "Raytech Holding Limited",
    "symbol": "RAY"
  },
  {
    "name": "Erayak Power Solution Group Inc.",
    "symbol": "RAYA"
  },
  {
    "name": "Rayliant Quantamental China Equity ETF",
    "symbol": "RAYC"
  },
  {
    "name": "RAYLIANT QUANTITATIVE DEVELOPED MARKET EQUITY ETF",
    "symbol": "RAYD"
  },
  {
    "name": "Rayliant Quantamental Emerging Markets Equity ETF",
    "symbol": "RAYE"
  },
  {
    "name": "Rayliant SMDAM Japan Equity ETF",
    "symbol": "RAYJ"
  },
  {
    "name": "Global X Solar ETF",
    "symbol": "RAYS"
  },
  {
    "name": "ProShares Russell 2000 Dynamic Buffer ETF",
    "symbol": "RB"
  },
  {
    "name": "RB GLOBAL INC",
    "symbol": "RBA"
  },
  {
    "name": "RBB Bancorp",
    "symbol": "RBB"
  },
  {
    "name": "Ribbon Communications Inc.",
    "symbol": "RBBN"
  },
  {
    "name": "RBC Bearings",
    "symbol": "RBC"
  },
  {
    "name": "Republic",
    "symbol": "RBCAA"
  },
  {
    "name": "F/m Ultrashort Treasury Inflation-Protected Security TIPS ETF",
    "symbol": "RBIL"
  },
  {
    "name": "Rhinebeck Bancorp, Inc.",
    "symbol": "RBKB"
  },
  {
    "name": "First Trust Alerian U.S. NextGen Infrastructure ETF",
    "symbol": "RBLD"
  },
  {
    "name": "T-REX 2X LONG RBLX DAILY TARGET ETF",
    "symbol": "RBLU"
  },
  {
    "name": "Roblox Corporation",
    "symbol": "RBLX"
  },
  {
    "name": "ROBIN ENERGY LTD.",
    "symbol": "RBNE"
  },
  {
    "name": "Vicarious Surgical Inc.",
    "symbol": "RBOT"
  },
  {
    "name": "VICARIOUS SURGICAL INC C/WTS 17/09/2026 (TO PUR COM)",
    "symbol": "RBOT.WS"
  },
  {
    "name": "Rubrik Inc.",
    "symbol": "RBRK"
  },
  {
    "name": "Innovator U.S. Small Cap 10 Buffer ETF - Quarterly",
    "symbol": "RBUF"
  },
  {
    "name": "Ready Capital Corp",
    "symbol": "RC"
  },
  {
    "name": "Red Cat Holdings Inc.",
    "symbol": "RCAT"
  },
  {
    "name": "Ready Capital Corp",
    "symbol": "RCB"
  },
  {
    "name": "Ready Capital Corp",
    "symbol": "RCC"
  },
  {
    "name": "READY CAPITAL CORPORATION 9.00% SENIOR NOTES DUE 2029",
    "symbol": "RCD"
  },
  {
    "name": "Avita Medical Ltd.",
    "symbol": "RCEL"
  },
  {
    "name": "Perception Capital Corp IV",
    "symbol": "RCFA"
  },
  {
    "name": "Perception Capital Corp. IV",
    "symbol": "RCFA.U"
  },
  {
    "name": "RCF Acquisition Corp C/WTS (TO PUR COM)",
    "symbol": "RCFA.WS"
  },
  {
    "name": "RENN Global Entrepreneurs Fund, Inc.",
    "symbol": "RCG"
  },
  {
    "name": "RockCreek Global Equality ETF",
    "symbol": "RCGE"
  },
  {
    "name": "Rogers",
    "symbol": "RCI"
  },
  {
    "name": "Rocket Pharmaceuticals, Inc.",
    "symbol": "RCKT"
  },
  {
    "name": "ROCKET PHARMACEUTICALS INC C/WTS 02/09/2026 (TO PUR COM)",
    "symbol": "RCKTW"
  },
  {
    "name": "Rocky",
    "symbol": "RCKY"
  },
  {
    "name": "Royal Caribbean Cruises",
    "symbol": "RCL"
  },
  {
    "name": "R C M Technologies Inc",
    "symbol": "RCMT"
  },
  {
    "name": "Recon Technology",
    "symbol": "RCON"
  },
  {
    "name": "PIMCO Strategic Income Fund",
    "symbol": "RCS"
  },
  {
    "name": "RedCloud Holdings plc",
    "symbol": "RCT"
  },
  {
    "name": "Arcus Biosciences Inc.",
    "symbol": "RCUS"
  },
  {
    "name": "Rising Dragon Acquisition Corp",
    "symbol": "RDAC"
  },
  {
    "name": "Rising Dragon Acquisition Corp",
    "symbol": "RDACR"
  },
  {
    "name": "Rising Dragon Acquisition Corp.",
    "symbol": "RDACU"
  },
  {
    "name": "Republic Digital Acquisition Co",
    "symbol": "RDAG"
  },
  {
    "name": "REPUBLIC DIGITAL ACQUISITION CO UNITS 1 CL A SHS &1/2 WT",
    "symbol": "RDAGU"
  },
  {
    "name": "REPUBLIC DIGITAL ACQUISITION CO C/WTS 01/05/2031(TO PUR COM)",
    "symbol": "RDAGW"
  },
  {
    "name": "Radcom",
    "symbol": "RDCM"
  },
  {
    "name": "Reddit",
    "symbol": "RDDT"
  },
  {
    "name": "Rareview Dynamic Fixed Income ETF",
    "symbol": "RDFI"
  },
  {
    "name": "RIDGETECH Inc",
    "symbol": "RDGT"
  },
  {
    "name": "Redhill Biopharma",
    "symbol": "RDHL"
  },
  {
    "name": "Reading",
    "symbol": "RDI"
  },
  {
    "name": "Reading",
    "symbol": "RDIB"
  },
  {
    "name": "Invesco S&P Ultra Dividend Revenue ETF",
    "symbol": "RDIV"
  },
  {
    "name": "Radian",
    "symbol": "RDN"
  },
  {
    "name": "RadNet",
    "symbol": "RDNT"
  },
  {
    "name": "ALPS REIT Dividend Dogs ETF",
    "symbol": "RDOG"
  },
  {
    "name": "Roundhill Russell 2000 0DTE Covered Call Strategy ETF",
    "symbol": "RDTE"
  },
  {
    "name": "GraniteShares 2x Long RDDT Daily ETF",
    "symbol": "RDTL"
  },
  {
    "name": "YIELDMAX RUSSELL 2000 0DTE COVERED CALL STRATEGY ETF",
    "symbol": "RDTY"
  },
  {
    "name": "Radius Recycling",
    "symbol": "RDUS"
  },
  {
    "name": "FT Vest Rising Dividend Achievers Target Income ETF",
    "symbol": "RDVI"
  },
  {
    "name": "Red Violet, Inc.",
    "symbol": "RDVT"
  },
  {
    "name": "First Trust Rising Dividend Achievers ETF",
    "symbol": "RDVY"
  },
  {
    "name": "Redwire Corp.",
    "symbol": "RDW"
  },
  {
    "name": "Radware",
    "symbol": "RDWR"
  },
  {
    "name": "Dr Reddy's Laboratories",
    "symbol": "RDY"
  },
  {
    "name": "Roadzen Inc.",
    "symbol": "RDZN"
  },
  {
    "name": "Roadzen Inc.",
    "symbol": "RDZNW"
  },
  {
    "name": "The Intelligent Real Estate ETF",
    "symbol": "REAI"
  },
  {
    "name": "The RealReal",
    "symbol": "REAL"
  },
  {
    "name": "The Real Brokerage Inc",
    "symbol": "REAX"
  },
  {
    "name": "Reborn Coffee, Inc.",
    "symbol": "REBN"
  },
  {
    "name": "Columbia Research Enhanced Core ETF",
    "symbol": "RECS"
  },
  {
    "name": "Rectitude Holdings Ltd",
    "symbol": "RECT"
  },
  {
    "name": "Ree Automotive Ltd",
    "symbol": "REE"
  },
  {
    "name": "iShares Global REIT ETF",
    "symbol": "REET"
  },
  {
    "name": "Chicago Atlantic Real Estate Finance, Inc.",
    "symbol": "REFI"
  },
  {
    "name": "Research Frontiers",
    "symbol": "REFR"
  },
  {
    "name": "Regency Centers",
    "symbol": "REG"
  },
  {
    "name": "REGENCY CENTERS CORP 5.875% CUM RED SER B PFD SHS",
    "symbol": "REGCO"
  },
  {
    "name": "REGENCY CENTERS CORP 6.25% CUM RED SER A PFD SHS",
    "symbol": "REGCP"
  },
  {
    "name": "ProShares S&P MidCap 400 Dividend Aristocrats ETF",
    "symbol": "REGL"
  },
  {
    "name": "Regeneron Pharmaceuticals",
    "symbol": "REGN"
  },
  {
    "name": "Ring",
    "symbol": "REI"
  },
  {
    "name": "ALPS Active REIT ETF",
    "symbol": "REIT"
  },
  {
    "name": "ProShares Short Real Estate",
    "symbol": "REK"
  },
  {
    "name": "Rekor Systems Inc",
    "symbol": "REKR"
  },
  {
    "name": "Direxion Daily Crypto Industry Bear 1X Shares",
    "symbol": "REKT"
  },
  {
    "name": "Reliance Global Group, Inc.",
    "symbol": "RELI"
  },
  {
    "name": "Reliance Global Group, Inc. Warrant",
    "symbol": "RELIW"
  },
  {
    "name": "Richardson Electronics",
    "symbol": "RELL"
  },
  {
    "name": "Relx PLC",
    "symbol": "RELX"
  },
  {
    "name": "Remitly Global, Inc.",
    "symbol": "RELY"
  },
  {
    "name": "iShares Mortgage Real Estate ETF",
    "symbol": "REM"
  },
  {
    "name": "Emerging Markets Equity Active ETF",
    "symbol": "REMG"
  },
  {
    "name": "VanEck Rare Earth and Strategic Metals ETF",
    "symbol": "REMX"
  },
  {
    "name": "RENOVARO BIOSCIENCES INC",
    "symbol": "RENB"
  },
  {
    "name": "Cartesian Growth Corporation II",
    "symbol": "RENE"
  },
  {
    "name": "Cartesian Growth II Equity Warrant Exp 12 July 2028 Warrant",
    "symbol": "RENEW"
  },
  {
    "name": "Rent the Runway, Inc.",
    "symbol": "RENT"
  },
  {
    "name": "Replimune Group Inc.",
    "symbol": "REPL"
  },
  {
    "name": "Riley Exploration Permian",
    "symbol": "REPX"
  },
  {
    "name": "ATRenew",
    "symbol": "RERE"
  },
  {
    "name": "RPC Inc",
    "symbol": "RES"
  },
  {
    "name": "Reata Pharmaceuticals",
    "symbol": "RETA"
  },
  {
    "name": "Direxion Daily Retail Bull 3X Shares",
    "symbol": "RETL"
  },
  {
    "name": "Reto Eco-solutions Inc.",
    "symbol": "RETO"
  },
  {
    "name": "Revelation Biosciences, Inc.",
    "symbol": "REVB"
  },
  {
    "name": "Revelation Biosciences, Inc.",
    "symbol": "REVBW"
  },
  {
    "name": "Rev Group Inc.",
    "symbol": "REVG"
  },
  {
    "name": "Columbia Research Enhanced Value ETF",
    "symbol": "REVS"
  },
  {
    "name": "ProShares UltraShort Technology",
    "symbol": "REW"
  },
  {
    "name": "REX American Resources",
    "symbol": "REX"
  },
  {
    "name": "Rexford Industrial",
    "symbol": "REXR"
  },
  {
    "name": "Reynolds Consumer Products, Inc.",
    "symbol": "REYN"
  },
  {
    "name": "iShares Residential and Multisector Real Estate ETF",
    "symbol": "REZ"
  },
  {
    "name": "Resideo Technologies, Inc.",
    "symbol": "REZI"
  },
  {
    "name": "Regions",
    "symbol": "RF"
  },
  {
    "name": "REGIONS FINANCIAL CORP DEP SHS REPSTG 1/40TH PERP PFD SER F",
    "symbol": "RF.PRF"
  },
  {
    "name": "RF Acquisition Corp II",
    "symbol": "RFAI"
  },
  {
    "name": "RF Acquisition Corp II",
    "symbol": "RFAIR"
  },
  {
    "name": "RF Acquisition Corp. II",
    "symbol": "RFAIU"
  },
  {
    "name": "RiverFront Dynamic Core Income ETF",
    "symbol": "RFCI"
  },
  {
    "name": "RiverFront Dynamic US Dividend Advantage ETF",
    "symbol": "RFDA"
  },
  {
    "name": "First Trust RiverFront Dynamic Developed International ETF",
    "symbol": "RFDI"
  },
  {
    "name": "First Trust RiverFront Dynamic Emerging Markets ETF",
    "symbol": "RFEM"
  },
  {
    "name": "First Trust RiverFront Dynamic Europe ETF",
    "symbol": "RFEU"
  },
  {
    "name": "ALPS Active Equity Opportunity ETF",
    "symbol": "RFFC"
  },
  {
    "name": "Invesco S&P MidCap 400 Pure Growth ETF",
    "symbol": "RFG"
  },
  {
    "name": "Cohen & Steers Total Return Realty",
    "symbol": "RFI"
  },
  {
    "name": "RF Industries Ltd",
    "symbol": "RFIL"
  },
  {
    "name": "Simplify Bond Bull ETF",
    "symbol": "RFIX"
  },
  {
    "name": "Rafael Holdings, Inc.",
    "symbol": "RFL"
  },
  {
    "name": "RAFAEL HOLDINGS INC C/WTS 20/12/2025 (TO PUR COM CL B)",
    "symbol": "RFL.WS"
  },
  {
    "name": "Innovator U.S. Small Cap Managed Floor ETF",
    "symbol": "RFLR"
  },
  {
    "name": "Rivernorth Flexible Municipal Income Fund Inc",
    "symbol": "RFM"
  },
  {
    "name": "RiverNorth Flexible Municipal Income Fund II Inc",
    "symbol": "RFMZ"
  },
  {
    "name": "Invesco S&P MidCap 400 Pure Value ETF",
    "symbol": "RFV"
  },
  {
    "name": "Reinsurance Group of America",
    "symbol": "RGA"
  },
  {
    "name": "Regencell Bioscience Limited",
    "symbol": "RGC"
  },
  {
    "name": "RGC Resources",
    "symbol": "RGCO"
  },
  {
    "name": "ROCKEFELLER GLOBAL EQUITY ETF",
    "symbol": "RGEF"
  },
  {
    "name": "Repligen",
    "symbol": "RGEN"
  },
  {
    "name": "Royal",
    "symbol": "RGLD"
  },
  {
    "name": "Global Equity Active ETF",
    "symbol": "RGLO"
  },
  {
    "name": "Regenxbio",
    "symbol": "RGNX"
  },
  {
    "name": "Resources Global Professionals",
    "symbol": "RGP"
  },
  {
    "name": "Sturm Ruger",
    "symbol": "RGR"
  },
  {
    "name": "Regis",
    "symbol": "RGS"
  },
  {
    "name": "ROYCE GLOBAL TRUST INC",
    "symbol": "RGT"
  },
  {
    "name": "Rigetti Computing",
    "symbol": "RGTI"
  },
  {
    "name": "Rigetti Computing Warrant",
    "symbol": "RGTIW"
  },
  {
    "name": "Tradr 2X Long RGTI Daily ETF",
    "symbol": "RGTU"
  },
  {
    "name": "Defiance Daily Target 2X Long RGTI ETF",
    "symbol": "RGTX"
  },
  {
    "name": "RH",
    "symbol": "RH"
  },
  {
    "name": "Robert Half",
    "symbol": "RHI"
  },
  {
    "name": "RESOLUTE HOLDINGS MANAGEMENT INC",
    "symbol": "RHLD"
  },
  {
    "name": "Ryman Hospitality Properties",
    "symbol": "RHP"
  },
  {
    "name": "RH Tactical Rotation ETF",
    "symbol": "RHRX"
  },
  {
    "name": "RH TACTICAL OUTLOOK ETF",
    "symbol": "RHTX"
  },
  {
    "name": "RIBBON ACQUISITION CORP",
    "symbol": "RIBB"
  },
  {
    "name": "RIBBON ACQUISITION CORP COM USD0.0001 CL A 31/12/2026(SUB/RIGHT)",
    "symbol": "RIBBR"
  },
  {
    "name": "Ribbon Acquisition Corp",
    "symbol": "RIBBU"
  },
  {
    "name": "RCI Hospitality",
    "symbol": "RICK"
  },
  {
    "name": "Hoya Capital Housing ETF",
    "symbol": "RIET"
  },
  {
    "name": "Global Infrastructure Active ETF",
    "symbol": "RIFR"
  },
  {
    "name": "Transocean",
    "symbol": "RIG"
  },
  {
    "name": "Rigel Pharmaceuticals",
    "symbol": "RIGL"
  },
  {
    "name": "Transocean Partners LLC",
    "symbol": "RIGP"
  },
  {
    "name": "RiverFront Strategic Income Fund",
    "symbol": "RIGS"
  },
  {
    "name": "Indexperts Gorilla Aggressive Growth ETF",
    "symbol": "RILA"
  },
  {
    "name": "B. Riley",
    "symbol": "RILY"
  },
  {
    "name": "B. Riley Financial Inc",
    "symbol": "RILYG"
  },
  {
    "name": "B. Riley Financial, Inc.",
    "symbol": "RILYH"
  },
  {
    "name": "B. Riley Financial, Inc. 6.875% Senior Notes due 2023",
    "symbol": "RILYI"
  },
  {
    "name": "B. Riley Financial Inc",
    "symbol": "RILYK"
  },
  {
    "name": "B. Riley Financial Inc",
    "symbol": "RILYL"
  },
  {
    "name": "B. Riley Financial Inc",
    "symbol": "RILYM"
  },
  {
    "name": "B. Riley Financial Inc",
    "symbol": "RILYN"
  },
  {
    "name": "B. Riley Financial Inc",
    "symbol": "RILYO"
  },
  {
    "name": "B. Riley Financial Inc",
    "symbol": "RILYP"
  },
  {
    "name": "B. Riley Financial Inc",
    "symbol": "RILYT"
  },
  {
    "name": "B. Riley Financial Inc",
    "symbol": "RILYZ"
  },
  {
    "name": "Algorhythm Holdings Inc.",
    "symbol": "RIME"
  },
  {
    "name": "AXS Real Estate Income ETF",
    "symbol": "RINC"
  },
  {
    "name": "ProShares Inflation Expectations ETF",
    "symbol": "RINF"
  },
  {
    "name": "iShares MSCI Global Gold Miners ETF",
    "symbol": "RING"
  },
  {
    "name": "International Developed Equity Active ETF",
    "symbol": "RINT"
  },
  {
    "name": "Rio Tinto PLC",
    "symbol": "RIO"
  },
  {
    "name": "Riot Platforms",
    "symbol": "RIOT"
  },
  {
    "name": "Defiance Daily Target 2X Long RIOT ETF",
    "symbol": "RIOX"
  },
  {
    "name": "Inspire Tactical Balanced ETF",
    "symbol": "RISN"
  },
  {
    "name": "FOLIOBEYOND RISING RATE ETF",
    "symbol": "RISR"
  },
  {
    "name": "ETFB GREEN SRI REITS ETF",
    "symbol": "RITA"
  },
  {
    "name": "Rithm Capital",
    "symbol": "RITM"
  },
  {
    "name": "Reitar Logtech Holdings Limited",
    "symbol": "RITR"
  },
  {
    "name": "River north Opportunities Fund Inc",
    "symbol": "RIV"
  },
  {
    "name": "Rivian Automotive, Inc.",
    "symbol": "RIVN"
  },
  {
    "name": "Raymond James",
    "symbol": "RJF"
  },
  {
    "name": "FT RAYMOND JAMES MULTICAP GROWTH EQUITY ETF",
    "symbol": "RJMG"
  },
  {
    "name": "Arcadia Biosciences",
    "symbol": "RKDA"
  },
  {
    "name": "Rocket Lab USA, Inc.",
    "symbol": "RKLB"
  },
  {
    "name": "Rocket Lab USA, Inc. Warrant 2026/08/25 11.5C",
    "symbol": "RKLBW"
  },
  {
    "name": "DEFIANCE DAILY TARGET 2X LONG RKLB ETF",
    "symbol": "RKLX"
  },
  {
    "name": "Rocket Companies",
    "symbol": "RKT"
  },
  {
    "name": "Ralph Lauren",
    "symbol": "RL"
  },
  {
    "name": "Relay Therapeutics",
    "symbol": "RLAY"
  },
  {
    "name": "Radiant Logistics",
    "symbol": "RLGT"
  },
  {
    "name": "RLI Corp",
    "symbol": "RLI"
  },
  {
    "name": "RLJ Lodging",
    "symbol": "RLJ"
  },
  {
    "name": "Realm Therapeutics plc",
    "symbol": "RLM"
  },
  {
    "name": "Relmada Therapeutics, Inc.",
    "symbol": "RLMD"
  },
  {
    "name": "RoyaLand",
    "symbol": "RLND"
  },
  {
    "name": "Cohen & Steers Real Estate Opportunities & Income Fund",
    "symbol": "RLTY"
  },
  {
    "name": "RLX Technology",
    "symbol": "RLX"
  },
  {
    "name": "SPDR SSgA Multi-Asset Real Return ETF",
    "symbol": "RLY"
  },
  {
    "name": "Rallybio Corp.",
    "symbol": "RLYB"
  },
  {
    "name": "Regional Management",
    "symbol": "RM"
  },
  {
    "name": "Re/Max Holdings Inc",
    "symbol": "RMAX"
  },
  {
    "name": "Richmond Mutual Bancorporation, Inc.",
    "symbol": "RMBI"
  },
  {
    "name": "Rumbleon Inc.",
    "symbol": "RMBL"
  },
  {
    "name": "Rambus",
    "symbol": "RMBS"
  },
  {
    "name": "ROCKEFELLER CALIFORNIA MUNICIPAL BOND ETF",
    "symbol": "RMCA"
  },
  {
    "name": "Rocky Mountain Chocolate Factory",
    "symbol": "RMCF"
  },
  {
    "name": "Royalty Management",
    "symbol": "RMCO"
  },
  {
    "name": "ROYALTY MANAGEMENT HOLDING CORPORATION C/WTS 28/05/2026 (TO PUR COM)",
    "symbol": "RMCOW"
  },
  {
    "name": "ResMed",
    "symbol": "RMD"
  },
  {
    "name": "ReNew Energy Global plc",
    "symbol": "RMGBU"
  },
  {
    "name": "RMG Acquisition Corp. III Warrant",
    "symbol": "RMGCW"
  },
  {
    "name": "RiverNorth Opp Muni Income Fund Inc",
    "symbol": "RMI"
  },
  {
    "name": "LHA Risk-Managed Income ETF",
    "symbol": "RMIF"
  },
  {
    "name": "Rivernorth Managed Duration Municipal Income Fund Inc.",
    "symbol": "RMM"
  },
  {
    "name": "RiverNorth Managed Duration Municipal Income Fund II, Inc.",
    "symbol": "RMMZ"
  },
  {
    "name": "Rimini Street, Inc.",
    "symbol": "RMNI"
  },
  {
    "name": "ROCKEFELLER NEW YORK MUNICIPAL BOND ETF",
    "symbol": "RMNY"
  },
  {
    "name": "ROCKEFELLER OPPORTUNISTIC MUNICIPAL BOND ETF",
    "symbol": "RMOP"
  },
  {
    "name": "RMR Group Inc",
    "symbol": "RMR"
  },
  {
    "name": "Real Messenger Corp",
    "symbol": "RMSG"
  },
  {
    "name": "Real Messenger Corp",
    "symbol": "RMSGW"
  },
  {
    "name": "Royce Micro Cap Trust",
    "symbol": "RMT"
  },
  {
    "name": "Rockwell Medical",
    "symbol": "RMTI"
  },
  {
    "name": "Avidity Biosciences, Inc.",
    "symbol": "RNA"
  },
  {
    "name": "Cartesian Therapeutics",
    "symbol": "RNAC"
  },
  {
    "name": "TransCode Therapeutics  Inc.",
    "symbol": "RNAZ"
  },
  {
    "name": "Rainbow Capital Holdings Limited",
    "symbol": "RNBW"
  },
  {
    "name": "First Trust Bloomberg R&D Leaders ETF",
    "symbol": "RND"
  },
  {
    "name": "Emerging Markets Equity Select ETF",
    "symbol": "RNEM"
  },
  {
    "name": "RingCentral",
    "symbol": "RNG"
  },
  {
    "name": "Ranger Energy Services Inc.",
    "symbol": "RNGR"
  },
  {
    "name": "Bushido Capital US SMID Cap Equity ETF",
    "symbol": "RNIN"
  },
  {
    "name": "Cohen & Steers REIT & Preferred Income Fund",
    "symbol": "RNP"
  },
  {
    "name": "RenaissanceRe",
    "symbol": "RNR"
  },
  {
    "name": "Global X Renewable Energy Producers ETF",
    "symbol": "RNRG"
  },
  {
    "name": "Renasant",
    "symbol": "RNST"
  },
  {
    "name": "REIN THERAPEUTICS INC",
    "symbol": "RNTX"
  },
  {
    "name": "YIELDMAX TARGET 12 REAL ESTATE OPTION INCOME ETF",
    "symbol": "RNTY"
  },
  {
    "name": "ReNew Energy Global",
    "symbol": "RNW"
  },
  {
    "name": "ReNew Energy Global Plc. Warrant",
    "symbol": "RNWWW"
  },
  {
    "name": "TRUESHARES EAGLE GLOBAL RENEWABLE ENERGY INCOME ETF",
    "symbol": "RNWZ"
  },
  {
    "name": "RenovoRx Inc",
    "symbol": "RNXT"
  },
  {
    "name": "Construction Partners",
    "symbol": "ROAD"
  },
  {
    "name": "Hartford Multifactor Emerging Markets ETF",
    "symbol": "ROAM"
  },
  {
    "name": "T-REX 2X Long HOOD Daily Target ETF",
    "symbol": "ROBN"
  },
  {
    "name": "Robo Global Robotics & Automation ETF",
    "symbol": "ROBO"
  },
  {
    "name": "First Trust Nasdaq Artificial Intelligence and Robotics ETF",
    "symbol": "ROBT"
  },
  {
    "name": "Gibraltar",
    "symbol": "ROCK"
  },
  {
    "name": "Hartford Multifactor Developed Markets (ex-US) ETF",
    "symbol": "RODM"
  },
  {
    "name": "ASTORIA US QUALITY KINGS ETF",
    "symbol": "ROE"
  },
  {
    "name": "Rogers",
    "symbol": "ROG"
  },
  {
    "name": "Retail Opportunity Investments",
    "symbol": "ROIC"
  },
  {
    "name": "Roivant Sciences Ltd.",
    "symbol": "ROIV"
  },
  {
    "name": "Rockwell Automation",
    "symbol": "ROK"
  },
  {
    "name": "SPDR S&P Kensho Final Frontiers ETF",
    "symbol": "ROKT"
  },
  {
    "name": "Roku Inc",
    "symbol": "ROKU"
  },
  {
    "name": "Rollins",
    "symbol": "ROL"
  },
  {
    "name": "High Roller Technologies, Inc.",
    "symbol": "ROLR"
  },
  {
    "name": "ProShares Ultra Technology",
    "symbol": "ROM"
  },
  {
    "name": "Roma Green Finance, Ltd.",
    "symbol": "ROMA"
  },
  {
    "name": "Strategy Shares Newfound/ReSolve Robust Momentum ETF",
    "symbol": "ROMO"
  },
  {
    "name": "Root, Inc.",
    "symbol": "ROOT"
  },
  {
    "name": "Roper",
    "symbol": "ROP"
  },
  {
    "name": "Coastal Compass 100 ETF",
    "symbol": "ROPE"
  },
  {
    "name": "ATAC US Rotation ETF",
    "symbol": "RORO"
  },
  {
    "name": "Hartford Multifactor Small Cap ETF",
    "symbol": "ROSC"
  },
  {
    "name": "Rose Hill Acquisition Corp",
    "symbol": "ROSE"
  },
  {
    "name": "Rose Hill Acquisition Corp.",
    "symbol": "ROSEU"
  },
  {
    "name": "Ross Acquisition II Corp",
    "symbol": "ROSS"
  },
  {
    "name": "Ross Acquisition Corp II",
    "symbol": "ROSS.U"
  },
  {
    "name": "ROSS ACQUISITION CORP II C/WTS 01/02/2026 (TO PUR COM)",
    "symbol": "ROSS.WS"
  },
  {
    "name": "Ross",
    "symbol": "ROST"
  },
  {
    "name": "Hartford Multifactor US Equity ETF",
    "symbol": "ROUS"
  },
  {
    "name": "RPAR Risk Parity ETF",
    "symbol": "RPAR"
  },
  {
    "name": "Repay Holdings Corporation",
    "symbol": "RPAY"
  },
  {
    "name": "Rapid7",
    "symbol": "RPD"
  },
  {
    "name": "Invesco S&P 500 Pure Growth ETF",
    "symbol": "RPG"
  },
  {
    "name": "Regents Park Hedged Market Strategy ETF",
    "symbol": "RPHS"
  },
  {
    "name": "Rapid Micro Biosystems, Inc.",
    "symbol": "RPID"
  },
  {
    "name": "RPM International Inc",
    "symbol": "RPM"
  },
  {
    "name": "Royalty Pharma plc",
    "symbol": "RPRX"
  },
  {
    "name": "Rithm Property Trust Inc.",
    "symbol": "RPT"
  },
  {
    "name": "RITHM PROPERTY TRUST INC 9.875% FXD-FLT CUM RED SER C",
    "symbol": "RPT.PRC"
  },
  {
    "name": "Repare Therapeutics Inc.",
    "symbol": "RPTX"
  },
  {
    "name": "Invesco S&P 500 Pure Value ETF",
    "symbol": "RPV"
  },
  {
    "name": "Cohen & Steers Quality Income Realty Fund",
    "symbol": "RQI"
  },
  {
    "name": "Richtech Robotics",
    "symbol": "RR"
  },
  {
    "name": "Rigel Resource Acquisition Corp C/WTS (TO PUR COM)",
    "symbol": "RRAC.WS"
  },
  {
    "name": "Red River Bancshares, Inc.",
    "symbol": "RRBI"
  },
  {
    "name": "Range Resources",
    "symbol": "RRC"
  },
  {
    "name": "Red Robin Gourmet Burgers",
    "symbol": "RRGB"
  },
  {
    "name": "Red Rock",
    "symbol": "RRR"
  },
  {
    "name": "Regal Rexnord",
    "symbol": "RRX"
  },
  {
    "name": "Reliance Steel & Aluminum",
    "symbol": "RS"
  },
  {
    "name": "Return Stacked Bonds & Merger Arbitrage ETF",
    "symbol": "RSBA"
  },
  {
    "name": "RETURN STACKED BONDS & MANAGED FUTURES ETF",
    "symbol": "RSBT"
  },
  {
    "name": "RETURN STACKED BONDS & FUTURES YIELD ETF",
    "symbol": "RSBY"
  },
  {
    "name": "FT Vest U.S. Equity Equal Weight Buffer ETF - December",
    "symbol": "RSDE"
  },
  {
    "name": "Rareview Systematic Equity ETF",
    "symbol": "RSEE"
  },
  {
    "name": "RIVERNORTH CAPITAL AND INCOME",
    "symbol": "RSF"
  },
  {
    "name": "Republic",
    "symbol": "RSG"
  },
  {
    "name": "TEMA AMERICAN RESHORING ETF",
    "symbol": "RSHO"
  },
  {
    "name": "Rush Street Interactive, Inc.",
    "symbol": "RSI"
  },
  {
    "name": "FT Vest U.S. Equity Equal Weight Buffer ETF - June",
    "symbol": "RSJN"
  },
  {
    "name": "Riskified Ltd.",
    "symbol": "RSKD"
  },
  {
    "name": "ReShape Lifesciences, Inc.",
    "symbol": "RSLS"
  },
  {
    "name": "Rockefeller U.S. Small-Mid Cap ETF",
    "symbol": "RSMC"
  },
  {
    "name": "FT VEST U.S. EQUITY EQUAL WEIGHT BUFFER ETF - MARCH",
    "symbol": "RSMR"
  },
  {
    "name": "Relative Strength Managed Volatility Strategy ETF",
    "symbol": "RSMV"
  },
  {
    "name": "Invesco S&P 500 Equal Weight ETF",
    "symbol": "RSP"
  },
  {
    "name": "Invesco S&P 500 Equal Weight Income Advantage ETF",
    "symbol": "RSPA"
  },
  {
    "name": "Invesco S&P 500 Equal Weight Communication Services ETF",
    "symbol": "RSPC"
  },
  {
    "name": "Invesco S&P 500 Equal Weight Consumer Discretionary ETF",
    "symbol": "RSPD"
  },
  {
    "name": "INVESCO ESG S&P 500 EQUAL WEIGHT ETF",
    "symbol": "RSPE"
  },
  {
    "name": "Invesco S&P 500 Equal Weight Financials ETF",
    "symbol": "RSPF"
  },
  {
    "name": "Invesco S&P 500 Equal Weight Energy ETF",
    "symbol": "RSPG"
  },
  {
    "name": "Invesco S&P 500 Equal Weight Health Care ETF",
    "symbol": "RSPH"
  },
  {
    "name": "Invesco S&P 500 Equal Weight Materials ETF",
    "symbol": "RSPM"
  },
  {
    "name": "Invesco S&P 500 Equal Weight Industrials ETF",
    "symbol": "RSPN"
  },
  {
    "name": "Invesco S&P 500 Equal Weight Real Estate ETF",
    "symbol": "RSPR"
  },
  {
    "name": "Invesco S&P 500 Equal Weight Consumer Staples ETF",
    "symbol": "RSPS"
  },
  {
    "name": "Invesco S&P 500 Equal Weight Technology ETF",
    "symbol": "RSPT"
  },
  {
    "name": "Invesco S&P 500 Equal Weight Utilities ETF",
    "symbol": "RSPU"
  },
  {
    "name": "RETURN STACKED GLOBAL STOCKS & BONDS ETF",
    "symbol": "RSSB"
  },
  {
    "name": "FT Vest U.S. Equity Equal Weight Buffer ETF - September",
    "symbol": "RSSE"
  },
  {
    "name": "Global X Russell 2000 ETF",
    "symbol": "RSSL"
  },
  {
    "name": "Research Solutions, Inc.",
    "symbol": "RSSS"
  },
  {
    "name": "RETURN STACKED U.S. STOCKS & MANAGED FUTURES ETF",
    "symbol": "RSST"
  },
  {
    "name": "Return Stacked U.S. Stocks & Gold/Bitcoin ETF",
    "symbol": "RSSX"
  },
  {
    "name": "Return Stacked U.S. Stocks & Futures Yield ETF",
    "symbol": "RSSY"
  },
  {
    "name": "Reservoir Media Inc.",
    "symbol": "RSVR"
  },
  {
    "name": "Reservoir Media Inc. Warrant",
    "symbol": "RSVRW"
  },
  {
    "name": "VanEck Russia Small-Cap ETF",
    "symbol": "RSXJ"
  },
  {
    "name": "Renatus Tactical Acquisition Corp I",
    "symbol": "RTAC"
  },
  {
    "name": "Renatus Tactical Acquisition Corp I",
    "symbol": "RTACU"
  },
  {
    "name": "RENATUS TACTICAL ACQUISTION CORP I C/WTS 15/05/2030 (TO PUR COM)",
    "symbol": "RTACW"
  },
  {
    "name": "Rareview Tax Advantaged Income ETF",
    "symbol": "RTAI"
  },
  {
    "name": "VanEck Retail ETF",
    "symbol": "RTH"
  },
  {
    "name": "Raytheon",
    "symbol": "RTN"
  },
  {
    "name": "Rentokil Initial PLC",
    "symbol": "RTO"
  },
  {
    "name": "Reinvent Technology Partners Y",
    "symbol": "RTPYU"
  },
  {
    "name": "Rareview Total Return Bond ETF",
    "symbol": "RTRE"
  },
  {
    "name": "RTX Corp",
    "symbol": "RTX"
  },
  {
    "name": "Leverage Shares 2X Long RTX Daily ETF",
    "symbol": "RTXG"
  },
  {
    "name": "Adaptive Core ETF",
    "symbol": "RULE"
  },
  {
    "name": "Rumble Inc.",
    "symbol": "RUM"
  },
  {
    "name": "RUMBLE INC C/WTS 16/09/2027 (TO PUR COM)",
    "symbol": "RUMBW"
  },
  {
    "name": "Sunrun",
    "symbol": "RUN"
  },
  {
    "name": "RUNNING OAK EFFICIENT GROWTH ETF",
    "symbol": "RUNN"
  },
  {
    "name": "US Small Cap Equity Active ETF",
    "symbol": "RUSC"
  },
  {
    "name": "Rush Enterprises",
    "symbol": "RUSHA"
  },
  {
    "name": "Rush Enterprises",
    "symbol": "RUSHB"
  },
  {
    "name": "The Trenchless Fund",
    "symbol": "RVER"
  },
  {
    "name": "Revolve Group, LLC",
    "symbol": "RVLV"
  },
  {
    "name": "Revolution Medicines, Inc.",
    "symbol": "RVMD"
  },
  {
    "name": "REVOLUTION MEDICINES INC C/WTS (TO PUR COM)",
    "symbol": "RVMDW"
  },
  {
    "name": "GraniteShares 2x Long RIVN Daily ETF",
    "symbol": "RVNL"
  },
  {
    "name": "Xtrackers Municipal Infrastructure Revenue Bond ETF",
    "symbol": "RVNU"
  },
  {
    "name": "Retractable",
    "symbol": "RVP"
  },
  {
    "name": "Reviva Pharmaceuticals Holdings, Inc.",
    "symbol": "RVPH"
  },
  {
    "name": "Reviva Pharmaceuticals Holdings, Inc. Warrant 2025/12/25 11.5C",
    "symbol": "RVPHW"
  },
  {
    "name": "Reverb ETF",
    "symbol": "RVRB"
  },
  {
    "name": "Riverview",
    "symbol": "RVSB"
  },
  {
    "name": "Rail Vision Ltd",
    "symbol": "RVSN"
  },
  {
    "name": "Rail Vision Equity Warrant Exp 27th Mar 2027 Warrant",
    "symbol": "RVSNW"
  },
  {
    "name": "ROYCE SMALL-CAP TRUST INC",
    "symbol": "RVT"
  },
  {
    "name": "REVVITY INC",
    "symbol": "RVTY"
  },
  {
    "name": "Ryvyl Inc.",
    "symbol": "RVYL"
  },
  {
    "name": "Rainwater Equity ETF",
    "symbol": "RW"
  },
  {
    "name": "Runway Growth Finance Corp.",
    "symbol": "RWAY"
  },
  {
    "name": "Runway Growth Finance Corp",
    "symbol": "RWAYL"
  },
  {
    "name": "RUNWAY GROWTH FINANCE CORP 8.00% NOTES DUE 31/12/2027",
    "symbol": "RWAYZ"
  },
  {
    "name": "Invesco S&P SmallCap 600 Revenue ETF",
    "symbol": "RWJ"
  },
  {
    "name": "Invesco S&P MidCap 400 Revenue ETF",
    "symbol": "RWK"
  },
  {
    "name": "Invesco S&P 500 Revenue ETF",
    "symbol": "RWL"
  },
  {
    "name": "ProShares Short Russell2000",
    "symbol": "RWM"
  },
  {
    "name": "SPDR Dow Jones Global Real Estate ETF",
    "symbol": "RWO"
  },
  {
    "name": "Redwoods Acquisition Corp",
    "symbol": "RWODR"
  },
  {
    "name": "SPDR Dow Jones REIT ETF",
    "symbol": "RWR"
  },
  {
    "name": "Redwood",
    "symbol": "RWT"
  },
  {
    "name": "REDWOOD TRUST INC 10% SER A FIXED RATE RESET CUM RED PFD",
    "symbol": "RWT-A"
  },
  {
    "name": "Redwood Trust Inc",
    "symbol": "RWTN"
  },
  {
    "name": "REDWOOD TRUST INC 9.00% SENIOR NOTES DUE 01/09/2029",
    "symbol": "RWTO"
  },
  {
    "name": "REDWOOD TRUST INC 9.125% SENIOR NOTES DUE 01/03/2030",
    "symbol": "RWTP"
  },
  {
    "name": "SPDR Dow Jones International Real Estate ETF",
    "symbol": "RWX"
  },
  {
    "name": "ProShares UltraShort Health Care",
    "symbol": "RXD"
  },
  {
    "name": "iShares Global Consumer Discretionary ETF",
    "symbol": "RXI"
  },
  {
    "name": "ProShares Ultra Health Care",
    "symbol": "RXL"
  },
  {
    "name": "RXO INC",
    "symbol": "RXO"
  },
  {
    "name": "Recursion Pharmaceuticals, Inc.",
    "symbol": "RXRX"
  },
  {
    "name": "RxSIGHT, INC.",
    "symbol": "RXST"
  },
  {
    "name": "Rackspace Technology",
    "symbol": "RXT"
  },
  {
    "name": "Royal Bank of Canada",
    "symbol": "RY"
  },
  {
    "name": "Ryanair Holdings PLC",
    "symbol": "RYAAY"
  },
  {
    "name": "Rayonier Advanced Materials",
    "symbol": "RYAM"
  },
  {
    "name": "Ryan Specialty Group Holdings, Inc.",
    "symbol": "RYAN"
  },
  {
    "name": "Ryde Group",
    "symbol": "RYDE"
  },
  {
    "name": "Ruanyun Edai Technology Inc.",
    "symbol": "RYET"
  },
  {
    "name": "Ryerson",
    "symbol": "RYI"
  },
  {
    "name": "Global X Russell 2000 Covered Call ETF",
    "symbol": "RYLD"
  },
  {
    "name": "Global X Russell 2000 Covered Call & Growth ETF",
    "symbol": "RYLG"
  },
  {
    "name": "Rayonier",
    "symbol": "RYN"
  },
  {
    "name": "Ryojbaba Co. Ltd.",
    "symbol": "RYOJ"
  },
  {
    "name": "Vest 10 Year Interest Rate Hedge ETF",
    "symbol": "RYSE"
  },
  {
    "name": "Rhythm Pharmaceuticals Inc.",
    "symbol": "RYTM"
  },
  {
    "name": "Reinsurance Group of America, Incorporated",
    "symbol": "RZB"
  },
  {
    "name": "7.125% Fixed-Rate Reset Subordinated Debentures due 2052",
    "symbol": "RZC"
  },
  {
    "name": "Invesco S&P SmallCap 600 Pure Growth ETF",
    "symbol": "RZG"
  },
  {
    "name": "Rezolute, Inc.",
    "symbol": "RZLT"
  },
  {
    "name": "Rezolve AI",
    "symbol": "RZLV"
  },
  {
    "name": "REZOLVE AI LTD C/WTS 09/07/2029 (TO PUR COM)",
    "symbol": "RZLVW"
  },
  {
    "name": "Invesco S&P SmallCap 600 Pure Value ETF",
    "symbol": "RZV"
  },
  {
    "name": "SentinelOne, Inc",
    "symbol": "S"
  },
  {
    "name": "Seabridge",
    "symbol": "SA"
  },
  {
    "name": "ProShares Ultra SmallCap600",
    "symbol": "SAA"
  },
  {
    "name": "inContact",
    "symbol": "SAAS"
  },
  {
    "name": "Saba Capital Income & Opportunities Fund II",
    "symbol": "SABA"
  },
  {
    "name": "Sabre",
    "symbol": "SABR"
  },
  {
    "name": "SAB Biotherapeutics, Inc.",
    "symbol": "SABS"
  },
  {
    "name": "SAB Biotherapeutics, Inc. Warrant",
    "symbol": "SABSW"
  },
  {
    "name": "Sachem Capital Corp.",
    "symbol": "SACH"
  },
  {
    "name": "Sachem Capital Corp",
    "symbol": "SACH-A"
  },
  {
    "name": "Schwab Ariel ESG ETF",
    "symbol": "SAEF"
  },
  {
    "name": "Safehold",
    "symbol": "SAFE"
  },
  {
    "name": "Safety Insurance",
    "symbol": "SAFT"
  },
  {
    "name": "XCF Global Inc",
    "symbol": "SAFX"
  },
  {
    "name": "Sagaliam Acquisition Corp Rights",
    "symbol": "SAGAR"
  },
  {
    "name": "Sagaliam Acquisition Corp",
    "symbol": "SAGAU"
  },
  {
    "name": "Sage Therapeutics",
    "symbol": "SAGE"
  },
  {
    "name": "Strategas Global Policy Opportunities ETF",
    "symbol": "SAGP"
  },
  {
    "name": "Sagtec Global Limited",
    "symbol": "SAGT"
  },
  {
    "name": "Sonic",
    "symbol": "SAH"
  },
  {
    "name": "Saia",
    "symbol": "SAIA"
  },
  {
    "name": "Science Applications",
    "symbol": "SAIC"
  },
  {
    "name": "SAIHEAT Limited",
    "symbol": "SAIH"
  },
  {
    "name": "Saiheat Limited",
    "symbol": "SAIHW"
  },
  {
    "name": "SailPoint Parent, LP",
    "symbol": "SAIL"
  },
  {
    "name": "SAI.TECH Global Corporation Warrant 2027/12/31 11.5C",
    "symbol": "SAITW"
  },
  {
    "name": "SARATOGA INVESTMENT CORP 8% NOTES 31/10/27 USD25",
    "symbol": "SAJ"
  },
  {
    "name": "Boston Beer",
    "symbol": "SAM"
  },
  {
    "name": "Silvercrest Asset Management",
    "symbol": "SAMG"
  },
  {
    "name": "Strategas Macro Momentum ETF",
    "symbol": "SAMM"
  },
  {
    "name": "Strategas Macro Thematic Opportunities ETF",
    "symbol": "SAMT"
  },
  {
    "name": "Banco Santander SA",
    "symbol": "SAN"
  },
  {
    "name": "Sana Biotechnology, Inc.",
    "symbol": "SANA"
  },
  {
    "name": "Sandstorm Gold Ltd",
    "symbol": "SAND"
  },
  {
    "name": "Sangoma Technologies Corp",
    "symbol": "SANG"
  },
  {
    "name": "Sanmina",
    "symbol": "SANM"
  },
  {
    "name": "S&W Seed",
    "symbol": "SANW"
  },
  {
    "name": "SAP SE",
    "symbol": "SAP"
  },
  {
    "name": "SAP SE ADRhedged",
    "symbol": "SAPH"
  },
  {
    "name": "Saratoga Investment",
    "symbol": "SAR"
  },
  {
    "name": "Tradr 1X Short Innovation Daily ETF",
    "symbol": "SARK"
  },
  {
    "name": "StandardAero, Inc.",
    "symbol": "SARO"
  },
  {
    "name": "Sandy Spring",
    "symbol": "SASR"
  },
  {
    "name": "SARATOGA INVESTMENT CORP 6% NTS 30/04/27 USD25",
    "symbol": "SAT"
  },
  {
    "name": "Satellogic",
    "symbol": "SATL"
  },
  {
    "name": "SATELLOGIC INC C/WTS 25/01/20227 (TO PUR COM)",
    "symbol": "SATLW"
  },
  {
    "name": "Invesco Alerian Galaxy Crypto Economy ETF",
    "symbol": "SATO"
  },
  {
    "name": "EchoStar",
    "symbol": "SATS"
  },
  {
    "name": "FT Vest U.S. Small Cap Moderate Buffer ETF - August",
    "symbol": "SAUG"
  },
  {
    "name": "Cassava Sciences Inc",
    "symbol": "SAVA"
  },
  {
    "name": "Cassava Sciences Warrants",
    "symbol": "SAVAW"
  },
  {
    "name": "AAM SAWGRASS US LARGE CAP QUALITY GROWTH ETF",
    "symbol": "SAWG"
  },
  {
    "name": "AAM SAWGRASS US SMALL CAP QUALITY GROWTH ETF",
    "symbol": "SAWS"
  },
  {
    "name": "Saratoga Investment Corp",
    "symbol": "SAY"
  },
  {
    "name": "SARATOGA INVESTMENT CORP",
    "symbol": "SAZ"
  },
  {
    "name": "Safe Bulkers",
    "symbol": "SB"
  },
  {
    "name": "SBA Communications Corp",
    "symbol": "SBAC"
  },
  {
    "name": "SIMPLIFY BARRIER INCOME ETF",
    "symbol": "SBAR"
  },
  {
    "name": "ProShares Short SmallCap600",
    "symbol": "SBB"
  },
  {
    "name": "Scorpio Tankers Inc",
    "symbol": "SBBA"
  },
  {
    "name": "SBC Medical Group Holdings Incorporated",
    "symbol": "SBC"
  },
  {
    "name": "Seacoast Banking Corp of Florida",
    "symbol": "SBCF"
  },
  {
    "name": "SBC MEDICAL GROUP HOLDINGS INCORPORATED C/WTS 18/09/2029 (TO PUR COM)",
    "symbol": "SBCWW"
  },
  {
    "name": "Solo Brands, Inc.",
    "symbol": "SBDS"
  },
  {
    "name": "SharpLink Gaming",
    "symbol": "SBET"
  },
  {
    "name": "Splash Beverage Group Inc.",
    "symbol": "SBEV"
  },
  {
    "name": "Splash Beverage Group Inc Warrant",
    "symbol": "SBEV.WS"
  },
  {
    "name": "SB Financial Group Inc",
    "symbol": "SBFG"
  },
  {
    "name": "Sunshine Biopharma Inc.",
    "symbol": "SBFM"
  },
  {
    "name": "Sunshine Biopharma Equity Warrant Warrant",
    "symbol": "SBFMW"
  },
  {
    "name": "SINCLAIR INC",
    "symbol": "SBGI"
  },
  {
    "name": "Sally Beauty",
    "symbol": "SBH"
  },
  {
    "name": "Western Asset Intermediate Municipal Fund",
    "symbol": "SBI"
  },
  {
    "name": "Simplify Government Money Market ETF",
    "symbol": "SBIL"
  },
  {
    "name": "ALPS Medical Breakthroughs ETF",
    "symbol": "SBIO"
  },
  {
    "name": "ProShares Ultra Short Bitcoin ETF",
    "symbol": "SBIT"
  },
  {
    "name": "Star Bulk Carriers",
    "symbol": "SBLK"
  },
  {
    "name": "Star Bulk Carriers Corp",
    "symbol": "SBLKZ"
  },
  {
    "name": "Columbia Short Duration Bond ETF",
    "symbol": "SBND"
  },
  {
    "name": "Sabine Royalty",
    "symbol": "SBR"
  },
  {
    "name": "Sabra Health Care",
    "symbol": "SBRA"
  },
  {
    "name": "Sabesp",
    "symbol": "SBS"
  },
  {
    "name": "Southside Bancshares",
    "symbol": "SBSI"
  },
  {
    "name": "Sibanye",
    "symbol": "SBSW"
  },
  {
    "name": "Sterling Bancorp, Inc.",
    "symbol": "SBT"
  },
  {
    "name": "Starbucks",
    "symbol": "SBUX"
  },
  {
    "name": "SILVERBOX CORP III C/WTS 28/02/2028 (TO PUR COM)",
    "symbol": "SBXC.WS"
  },
  {
    "name": "Silverbox Corp IV",
    "symbol": "SBXD"
  },
  {
    "name": "SilverBox Corp. IV",
    "symbol": "SBXD.U"
  },
  {
    "name": "SILVERBOX CORP IV C/WTS 19/08/2029 (TO PUR COM)",
    "symbol": "SBXD.WS"
  },
  {
    "name": "Scage Future",
    "symbol": "SCAG"
  },
  {
    "name": "SCAGE FUTURE C/ WTS 15/05/2030 (TO PUR COM)",
    "symbol": "SCAGW"
  },
  {
    "name": "INFRACAP SMALL CAP INCOME ETF",
    "symbol": "SCAP"
  },
  {
    "name": "PROSHARES ULTRASHORT CONSUMER DISCRETIONARY",
    "symbol": "SCC"
  },
  {
    "name": "Sachem Capital Corp",
    "symbol": "SCCC"
  },
  {
    "name": "Sachem Capital Corp % Notes due 2026",
    "symbol": "SCCD"
  },
  {
    "name": "Sachem Capital Corp",
    "symbol": "SCCE"
  },
  {
    "name": "Sachem Capital Corp",
    "symbol": "SCCF"
  },
  {
    "name": "Sachem Capital Corp",
    "symbol": "SCCG"
  },
  {
    "name": "Southern Copper Corp",
    "symbol": "SCCO"
  },
  {
    "name": "Schwab Core Bond ETF",
    "symbol": "SCCR"
  },
  {
    "name": "LMP Capital and Income Fund Inc",
    "symbol": "SCD"
  },
  {
    "name": "LMP CAPITAL & INCOME FUND INC COM USD0.001 (S/R 11/07/2025)",
    "symbol": "SCD.RTWI"
  },
  {
    "name": "ETRACS 2x Leveraged US Dividend Factor TR ETN",
    "symbol": "SCDL"
  },
  {
    "name": "JPMorgan Fundamental Data Science Small Core ETF",
    "symbol": "SCDS"
  },
  {
    "name": "BAHL & GAYNOR SMALL CAP DIVIDEND ETF",
    "symbol": "SCDV"
  },
  {
    "name": "SCE TR VII TR PREF SECS",
    "symbol": "SCE.PRM"
  },
  {
    "name": "SCE TR VIII 6.95% TRUST PREFERENCE SECURITIES",
    "symbol": "SCE.PRN"
  },
  {
    "name": "Sterling Capital Enhanced Bond ETF",
    "symbol": "SCEC"
  },
  {
    "name": "Schwab US Small-Cap ETF",
    "symbol": "SCHA"
  },
  {
    "name": "Schwab US Broad Market ETF",
    "symbol": "SCHB"
  },
  {
    "name": "Schwab International Small-Cap Equity ETF",
    "symbol": "SCHC"
  },
  {
    "name": "Schwab US Dividend Equity ETF",
    "symbol": "SCHD"
  },
  {
    "name": "Schwab Emerging Markets Equity ETF",
    "symbol": "SCHE"
  },
  {
    "name": "Schwab International Equity ETF",
    "symbol": "SCHF"
  },
  {
    "name": "Schwab U.S. Large-Cap Growth ETF",
    "symbol": "SCHG"
  },
  {
    "name": "Schwab U.S. REIT ETF",
    "symbol": "SCHH"
  },
  {
    "name": "Schwab 5-10 Year Corporate Bond ETF",
    "symbol": "SCHI"
  },
  {
    "name": "Schwab 1-5 Year Corporate Bond ETF",
    "symbol": "SCHJ"
  },
  {
    "name": "Schwab 1000 Index ETF",
    "symbol": "SCHK"
  },
  {
    "name": "Scholastic",
    "symbol": "SCHL"
  },
  {
    "name": "Schwab U.S. Mid-Cap ETF",
    "symbol": "SCHM"
  },
  {
    "name": "Schwab Short-Term U.S. Treasury ETF",
    "symbol": "SCHO"
  },
  {
    "name": "Schwab U.S. TIPS ETF",
    "symbol": "SCHP"
  },
  {
    "name": "Schwab Long-Term U.S. Treasury ETF",
    "symbol": "SCHQ"
  },
  {
    "name": "Schwab Intermediate-Term U.S. Treasury ETF",
    "symbol": "SCHR"
  },
  {
    "name": "Schwab U.S. Large-Cap Value ETF",
    "symbol": "SCHV"
  },
  {
    "name": "Charles Schwab",
    "symbol": "SCHW"
  },
  {
    "name": "Schwab US Large-Cap ETF",
    "symbol": "SCHX"
  },
  {
    "name": "Schwab International Dividend Equity ETF",
    "symbol": "SCHY"
  },
  {
    "name": "Schwab U.S. Aggregate Bond ETF",
    "symbol": "SCHZ"
  },
  {
    "name": "Service",
    "symbol": "SCI"
  },
  {
    "name": "First Trust Structured Credit Income Opportunities ETF",
    "symbol": "SCIO"
  },
  {
    "name": "iShares MSCI Japan Small-Cap ETF",
    "symbol": "SCJ"
  },
  {
    "name": "Socket Mobile",
    "symbol": "SCKT"
  },
  {
    "name": "Stepan",
    "symbol": "SCL"
  },
  {
    "name": "Scilex Holding Company",
    "symbol": "SCLX"
  },
  {
    "name": "SCILEX HOLDING COMPANY C/WTS 10/11/2027(TO PUR COM)",
    "symbol": "SCLXW"
  },
  {
    "name": "Swan Enhanced Dividend Income ETF",
    "symbol": "SCLZ"
  },
  {
    "name": "Stellus Capital Investment",
    "symbol": "SCM"
  },
  {
    "name": "SCHWAB MUNICIPAL BOND ETF",
    "symbol": "SCMB"
  },
  {
    "name": "Scinai Immunotherapeutics Ltd.",
    "symbol": "SCNI"
  },
  {
    "name": "Scienture Holdings, Inc.",
    "symbol": "SCNX"
  },
  {
    "name": "ProShares UltraShort Bloomberg Crude Oil",
    "symbol": "SCO"
  },
  {
    "name": "comScore",
    "symbol": "SCOR"
  },
  {
    "name": "Scpharmaceuticals Inc.",
    "symbol": "SCPH"
  },
  {
    "name": "Screaming Eagle Acquisition Corp",
    "symbol": "SCRMU"
  },
  {
    "name": "Screaming Eagle Acquisition Equity Warrant Exp 5th Jan 2027 Warrant",
    "symbol": "SCRMW"
  },
  {
    "name": "Scripps Safe",
    "symbol": "SCRP"
  },
  {
    "name": "Steelcase",
    "symbol": "SCS"
  },
  {
    "name": "ScanSource",
    "symbol": "SCSC"
  },
  {
    "name": "Sculptor Capital Management, Inc.",
    "symbol": "SCU"
  },
  {
    "name": "Schwab Ultra-Short Income ETF",
    "symbol": "SCUS"
  },
  {
    "name": "Shoe Carnival",
    "symbol": "SCVL"
  },
  {
    "name": "374Water Inc.",
    "symbol": "SCWO"
  },
  {
    "name": "SCHWAB HIGH YIELD BOND ETF",
    "symbol": "SCYB"
  },
  {
    "name": "SCYNEXIS Inc",
    "symbol": "SCYX"
  },
  {
    "name": "iShares MSCI EAFE Small-Cap ETF",
    "symbol": "SCZ"
  },
  {
    "name": "Sandridge Energy Inc.",
    "symbol": "SD"
  },
  {
    "name": "SUNCAR TECHNOLOGY GROUP INC",
    "symbol": "SDA"
  },
  {
    "name": "SUNCAR TECHNOLOGY GROUP INC C/WTS 08/05/2028 (TO PUR ORD)",
    "symbol": "SDAWW"
  },
  {
    "name": "USCF SummerHaven Dynamic Commodity Strategy No K-1 Fund",
    "symbol": "SDCI"
  },
  {
    "name": "VIRTUS NEWFLEET SHORT DURATION CORE PLUS BOND ETF",
    "symbol": "SDCP"
  },
  {
    "name": "ProShares UltraShort SmallCap 600",
    "symbol": "SDD"
  },
  {
    "name": "Global X MSCI SuperDividend Emerging Markets ETF",
    "symbol": "SDEM"
  },
  {
    "name": "AB Short Duration Income ETF",
    "symbol": "SDFI"
  },
  {
    "name": "iShares MSCI Global Sustainable Development Goals ETF",
    "symbol": "SDG"
  },
  {
    "name": "Schrodinger Inc.",
    "symbol": "SDGR"
  },
  {
    "name": "Smith Douglas Homes Corp.",
    "symbol": "SDHC"
  },
  {
    "name": "SIDDHI ACQUISITION CORP",
    "symbol": "SDHI"
  },
  {
    "name": "Siddhi Acquisition Corp",
    "symbol": "SDHIR"
  },
  {
    "name": "Siddhi Acquisition Corp.",
    "symbol": "SDHIU"
  },
  {
    "name": "PGIM Short Duration High Yield Opportunities Fund",
    "symbol": "SDHY"
  },
  {
    "name": "Stronghold Digital Mining, Inc.",
    "symbol": "SDIG"
  },
  {
    "name": "Global X SuperDividend ETF",
    "symbol": "SDIV"
  },
  {
    "name": "Smart Digital Group Ltd",
    "symbol": "SDM"
  },
  {
    "name": "ALPS Sector Dividend Dogs ETF",
    "symbol": "SDOG"
  },
  {
    "name": "Sadot",
    "symbol": "SDOT"
  },
  {
    "name": "ProShares UltraPro Short Dow30",
    "symbol": "SDOW"
  },
  {
    "name": "ProShares UltraShort Utilities",
    "symbol": "SDP"
  },
  {
    "name": "Superior Drilling",
    "symbol": "SDPI"
  },
  {
    "name": "Seadrill",
    "symbol": "SDRL"
  },
  {
    "name": "ProShares UltraShort S&P500",
    "symbol": "SDS"
  },
  {
    "name": "AMERICAN CENTURY SHORT DURATION STRATEGIC INCOME ETF",
    "symbol": "SDSI"
  },
  {
    "name": "STARDUST POWER INC",
    "symbol": "SDST"
  },
  {
    "name": "STARDUST POWER INC C/WTS EXP 21/06/2029 (TO PUR COM)",
    "symbol": "SDSTW"
  },
  {
    "name": "YIELDMAX S&P 500 0DTE COVERED CALL STRATEGY ETF",
    "symbol": "SDTY"
  },
  {
    "name": "FT Vest SMID Rising Dividend Achievers Target Income ETF",
    "symbol": "SDVD"
  },
  {
    "name": "First Trust SMID Cap Rising Dividend Achievers ETF",
    "symbol": "SDVY"
  },
  {
    "name": "SPDR S&P Dividend ETF",
    "symbol": "SDY"
  },
  {
    "name": "Sea Ltd",
    "symbol": "SE"
  },
  {
    "name": "U.S. Global Sea to Sky Cargo ETF",
    "symbol": "SEA"
  },
  {
    "name": "SEAPEAK LLC 9% BDS PERP USD",
    "symbol": "SEAL-A"
  },
  {
    "name": "SEAPEAK LLC 8.5% CUM RED PERP PFD UNTS FXD FLT SER B",
    "symbol": "SEAL-B"
  },
  {
    "name": "Vivid Seats Inc.",
    "symbol": "SEAT"
  },
  {
    "name": "Vivid Seats Inc. WTS",
    "symbol": "SEATW"
  },
  {
    "name": "Seaboard",
    "symbol": "SEB"
  },
  {
    "name": "NYLI Mackay Securitized Income ETF",
    "symbol": "SECR"
  },
  {
    "name": "Main Sector Rotation ETF",
    "symbol": "SECT"
  },
  {
    "name": "SDCL EDGE Acquisition Corp. Warrant",
    "symbol": "SEDA.WS"
  },
  {
    "name": "SolarEdge",
    "symbol": "SEDG"
  },
  {
    "name": "Sealed Air",
    "symbol": "SEE"
  },
  {
    "name": "Origin Agritech",
    "symbol": "SEED"
  },
  {
    "name": "SEI Select Emerging Markets Equity ETF",
    "symbol": "SEEM"
  },
  {
    "name": "Seer, Inc.",
    "symbol": "SEER"
  },
  {
    "name": "ProShares Short Financials",
    "symbol": "SEF"
  },
  {
    "name": "SEAPORT ENTERTAINMENT GROUP INC",
    "symbol": "SEG"
  },
  {
    "name": "Lottery",
    "symbol": "SEGG"
  },
  {
    "name": "Solaris Energy Infrastructure, Inc.",
    "symbol": "SEI"
  },
  {
    "name": "SEI Investments",
    "symbol": "SEIC"
  },
  {
    "name": "SEI Select International Equity ETF",
    "symbol": "SEIE"
  },
  {
    "name": "SEI Enhanced U.S. Large Cap Momentum Factor ETF",
    "symbol": "SEIM"
  },
  {
    "name": "SEI Enhanced U.S. Large Cap Quality Factor ETF",
    "symbol": "SEIQ"
  },
  {
    "name": "SEI Select Small Cap Etf",
    "symbol": "SEIS"
  },
  {
    "name": "SEI Enhanced U.S. Large Cap Value Factor ETF",
    "symbol": "SEIV"
  },
  {
    "name": "Virtus Seix Senior Loan ETF",
    "symbol": "SEIX"
  },
  {
    "name": "Global Self Storage",
    "symbol": "SELF"
  },
  {
    "name": "SEI Enhanced Low Volatility U.S. Large Cap ETF",
    "symbol": "SELV"
  },
  {
    "name": "SEMILUX INTERNATIONAL LTD",
    "symbol": "SELX"
  },
  {
    "name": "Select Medical",
    "symbol": "SEM"
  },
  {
    "name": "Suncoast Select Growth ETF",
    "symbol": "SEMG"
  },
  {
    "name": "COLUMBIA SELIGMAN SEMICONDUCTOR AND TECHNOLOGY ETF",
    "symbol": "SEMI"
  },
  {
    "name": "SEMrush Holdings, Inc.",
    "symbol": "SEMR"
  },
  {
    "name": "Seneca",
    "symbol": "SENEA"
  },
  {
    "name": "Seneca",
    "symbol": "SENEB"
  },
  {
    "name": "Senseonics",
    "symbol": "SENS"
  },
  {
    "name": "SEP ACQUISITION CORP",
    "symbol": "SEPA"
  },
  {
    "name": "SEP ACQUISITION CORP C/WTS (TO PUR COM)",
    "symbol": "SEPAW"
  },
  {
    "name": "FT Vest U.S. Equity Max Buffer ETF - September",
    "symbol": "SEPM"
  },
  {
    "name": "Septerna, Inc.",
    "symbol": "SEPN"
  },
  {
    "name": "PGIM S&P 500 Buffer 12 ETF - September",
    "symbol": "SEPP"
  },
  {
    "name": "AllianzIM U.S. Large Cap Buffer10 Sep ETF",
    "symbol": "SEPT"
  },
  {
    "name": "AllianzIM U.S. Equity Buffer15 Uncapped Sep ETF",
    "symbol": "SEPU"
  },
  {
    "name": "AllianzIM U.S. Large Cap Buffer20 Sep ETF",
    "symbol": "SEPW"
  },
  {
    "name": "TrueShares Structured Outcome (September) ETF",
    "symbol": "SEPZ"
  },
  {
    "name": "Serina Therapeutics, Inc.",
    "symbol": "SER"
  },
  {
    "name": "Sera Prognostics, Inc.",
    "symbol": "SERA"
  },
  {
    "name": "Serve Robotics Inc.",
    "symbol": "SERV"
  },
  {
    "name": "SES AI Corp",
    "symbol": "SES"
  },
  {
    "name": "SES AI Corp Warrant 2026/10/12 11.5C",
    "symbol": "SES.WS"
  },
  {
    "name": "ProShares Short Ether ETF",
    "symbol": "SETH"
  },
  {
    "name": "Sprott Critical Materials ETF",
    "symbol": "SETM"
  },
  {
    "name": "Seven Hills Realty Trust.",
    "symbol": "SEVN"
  },
  {
    "name": "Sezzle Inc",
    "symbol": "SEZL"
  },
  {
    "name": "Stifel",
    "symbol": "SF"
  },
  {
    "name": "STIFEL FINL CORP",
    "symbol": "SFB"
  },
  {
    "name": "Sound Financial Bancorp, Inc.",
    "symbol": "SFBC"
  },
  {
    "name": "Servisfirst Bancshares",
    "symbol": "SFBS"
  },
  {
    "name": "Samfine Creation Holdings Group Limited",
    "symbol": "SFCH"
  },
  {
    "name": "Smithfield Foods Inc.",
    "symbol": "SFD"
  },
  {
    "name": "FT VEST U.S. SMALL CAP MODERATE BUFFER ETF - FEBRUARY",
    "symbol": "SFEB"
  },
  {
    "name": "Samfine Creation Holdings Group Limited",
    "symbol": "SFHG"
  },
  {
    "name": "Stitch Fix Inc.",
    "symbol": "SFIX"
  },
  {
    "name": "SFL Corp",
    "symbol": "SFL"
  },
  {
    "name": "VICTORYSHARES SMALL CAP FREE CASH FLOW ETF",
    "symbol": "SFLO"
  },
  {
    "name": "INNOVATOR EQUITY MANAGED FLOOR ETF",
    "symbol": "SFLR"
  },
  {
    "name": "Sprouts Farmers",
    "symbol": "SFM"
  },
  {
    "name": "Simmons First National",
    "symbol": "SFNC"
  },
  {
    "name": "Southern First Bancshares",
    "symbol": "SFST"
  },
  {
    "name": "Horizon Managed Risk ETF",
    "symbol": "SFTY"
  },
  {
    "name": "Shengfeng Development Limited",
    "symbol": "SFWL"
  },
  {
    "name": "SoFi Select 500 ETF",
    "symbol": "SFY"
  },
  {
    "name": "SoFi Social 50 ETF",
    "symbol": "SFYF"
  },
  {
    "name": "SoFi Next 500 ETF",
    "symbol": "SFYX"
  },
  {
    "name": "Sweetgreen, Inc.",
    "symbol": "SG"
  },
  {
    "name": "Saga",
    "symbol": "SGA"
  },
  {
    "name": "Safe & Green",
    "symbol": "SGBX"
  },
  {
    "name": "Superior Uniform",
    "symbol": "SGC"
  },
  {
    "name": "SAFE & GREEN DEVELOPMENT CORP",
    "symbol": "SGD"
  },
  {
    "name": "Sprott Junior Gold Miners ETF",
    "symbol": "SGDJ"
  },
  {
    "name": "Sprott Gold Miners ETF",
    "symbol": "SGDM"
  },
  {
    "name": "Strong Global Entertainment, INc.",
    "symbol": "SGE"
  },
  {
    "name": "Signify Health, Inc.",
    "symbol": "SGFY"
  },
  {
    "name": "Super Group",
    "symbol": "SGHC"
  },
  {
    "name": "Sight Sciences, Inc.",
    "symbol": "SGHT"
  },
  {
    "name": "Somnigroup International Inc",
    "symbol": "SGI"
  },
  {
    "name": "SGI U.S. LARGE CAP CORE ETF",
    "symbol": "SGLC"
  },
  {
    "name": "Singularity Future Technology",
    "symbol": "SGLY"
  },
  {
    "name": "Sigmatron",
    "symbol": "SGMA"
  },
  {
    "name": "Sigma Lithium Corporation",
    "symbol": "SGML"
  },
  {
    "name": "Sangamo Therapeutics Inc",
    "symbol": "SGMO"
  },
  {
    "name": "Sagimet Biosciences Inc.",
    "symbol": "SGMT"
  },
  {
    "name": "Signing Day Sports, Inc.",
    "symbol": "SGN"
  },
  {
    "name": "abrdn Physical Gold Shares ETF",
    "symbol": "SGOL"
  },
  {
    "name": "iShares 0-3 Month Treasury Bond ETF",
    "symbol": "SGOV"
  },
  {
    "name": "SPAR Group Inc",
    "symbol": "SGRP"
  },
  {
    "name": "Surgery Partners",
    "symbol": "SGRY"
  },
  {
    "name": "Star Gas Partners LP",
    "symbol": "SGU"
  },
  {
    "name": "Schwab Government Money Market ETF",
    "symbol": "SGVT"
  },
  {
    "name": "ProShares Short S&P 500",
    "symbol": "SH"
  },
  {
    "name": "WisdomTree Yield Enhanced U.S. Short-Term Aggregate Bond Fund",
    "symbol": "SHAG"
  },
  {
    "name": "Shake Shack",
    "symbol": "SHAK"
  },
  {
    "name": "Spree Acquisition Corp. I Ltd.",
    "symbol": "SHAP"
  },
  {
    "name": "Spree Acquisition Corp. I Ltd.",
    "symbol": "SHAP.U"
  },
  {
    "name": "Spree Acquisition Corp. I Ltd. Warrant",
    "symbol": "SHAP.WS"
  },
  {
    "name": "Shore Bancshares",
    "symbol": "SHBI"
  },
  {
    "name": "Sotera Health Company",
    "symbol": "SHC"
  },
  {
    "name": "SOHO HOUSE & CO INC",
    "symbol": "SHCO"
  },
  {
    "name": "Soundwatch Hedged Equity ETF",
    "symbol": "SHDG"
  },
  {
    "name": "SPDR MSCI USA Gender Diversity ETF",
    "symbol": "SHE"
  },
  {
    "name": "The Shell plc ADRhedged",
    "symbol": "SHEH"
  },
  {
    "name": "SHELL PLC SPON ADS EACH REPR 2 ORD SHS",
    "symbol": "SHEL"
  },
  {
    "name": "Shenandoah Telecommunications",
    "symbol": "SHEN"
  },
  {
    "name": "SHF Holdings, Inc.",
    "symbol": "SHFS"
  },
  {
    "name": "SHF Holdings, Inc.",
    "symbol": "SHFSW"
  },
  {
    "name": "Shinhan",
    "symbol": "SHG"
  },
  {
    "name": "Shimmick Corp.",
    "symbol": "SHIM"
  },
  {
    "name": "Seanergy Maritime",
    "symbol": "SHIP"
  },
  {
    "name": "Global X Defense Tech ETF",
    "symbol": "SHLD"
  },
  {
    "name": "Shoals Technologies Group",
    "symbol": "SHLS"
  },
  {
    "name": "SHL TELEMEDICINE LIMITED SPON ADS EACH REP 1 ORD",
    "symbol": "SHLT"
  },
  {
    "name": "Shell Midstream Partners LP",
    "symbol": "SHLX"
  },
  {
    "name": "SPDR Nuveen ICE Short Term Municipal Bond ETF",
    "symbol": "SHM"
  },
  {
    "name": "SCHMID GROUP N.V.",
    "symbol": "SHMD"
  },
  {
    "name": "SCHMID GROUP N.V. C/WTS 25/04/2029 (TO PUR COM)",
    "symbol": "SHMDW"
  },
  {
    "name": "MICROSECTORS GOLD 3X LEVERAGED ETN",
    "symbol": "SHNY"
  },
  {
    "name": "Sunstone Hotel Investors",
    "symbol": "SHO"
  },
  {
    "name": "Sunstone Hotel Investors Inc",
    "symbol": "SHO-I"
  },
  {
    "name": "Strive U.S. Semiconductor ETF",
    "symbol": "SHOC"
  },
  {
    "name": "Steven Madden",
    "symbol": "SHOO"
  },
  {
    "name": "Shopify",
    "symbol": "SHOP"
  },
  {
    "name": "Safety Shot Inc",
    "symbol": "SHOT"
  },
  {
    "name": "Safety Shot Inc",
    "symbol": "SHOTW"
  },
  {
    "name": "Shuttle Pharmaceuticals Inc",
    "symbol": "SHPH"
  },
  {
    "name": "PACER INDUSTRIALS AND LOGISTICS ETF",
    "symbol": "SHPP"
  },
  {
    "name": "SHAPEWAYS HOLDINGS INC C/WTS 29/09/2026 (TO PUR COM)",
    "symbol": "SHPWW"
  },
  {
    "name": "Gotham Short Strategies ETF",
    "symbol": "SHRT"
  },
  {
    "name": "First Trust Bloomberg Shareholder Yield ETF",
    "symbol": "SHRY"
  },
  {
    "name": "Syntax Stratified U.S. Total Market ETF",
    "symbol": "SHUS"
  },
  {
    "name": "iShares Short Treasury Bond ETF",
    "symbol": "SHV"
  },
  {
    "name": "Sherwin-Williams",
    "symbol": "SHW"
  },
  {
    "name": "iShares 1-3 Year Treasury Bond ETF",
    "symbol": "SHY"
  },
  {
    "name": "VanEck Short High Yield Muni ETF",
    "symbol": "SHYD"
  },
  {
    "name": "iShares 0-5 Year High Yield Corporate Bond ETF",
    "symbol": "SHYG"
  },
  {
    "name": "Xtrackers Short Duration High Yield Bond ETF",
    "symbol": "SHYL"
  },
  {
    "name": "iShares High Yield Muni Income Active ETF",
    "symbol": "SHYM"
  },
  {
    "name": "Shoulder Innovations, Inc.",
    "symbol": "SI"
  },
  {
    "name": "SI-BONE, Inc.",
    "symbol": "SIBN"
  },
  {
    "name": "Companhia Siderurgica Nacional",
    "symbol": "SID"
  },
  {
    "name": "Sidus Space Inc.",
    "symbol": "SIDU"
  },
  {
    "name": "Siebert",
    "symbol": "SIEB"
  },
  {
    "name": "SIFCO Industries Inc",
    "symbol": "SIF"
  },
  {
    "name": "Harbor Scientific Alpha Income ETF",
    "symbol": "SIFI"
  },
  {
    "name": "Sify",
    "symbol": "SIFY"
  },
  {
    "name": "Signet Jewelers",
    "symbol": "SIG"
  },
  {
    "name": "SIGA Technologies Inc.",
    "symbol": "SIGA"
  },
  {
    "name": "Selective Insurance",
    "symbol": "SIGI"
  },
  {
    "name": "Selective Insurance Group, Inc.",
    "symbol": "SIGIP"
  },
  {
    "name": "Harbor Scientific Alpha High-Yield ETF",
    "symbol": "SIHY"
  },
  {
    "name": "Sprott Inc",
    "symbol": "SII"
  },
  {
    "name": "ProShares UltraShort Industrials",
    "symbol": "SIJ"
  },
  {
    "name": "Global X Silver Miners ETF",
    "symbol": "SIL"
  },
  {
    "name": "Sila Realty Trust Inc.",
    "symbol": "SILA"
  },
  {
    "name": "Silicom",
    "symbol": "SILC"
  },
  {
    "name": "Amplify Junior Silver Miners ETF",
    "symbol": "SILJ"
  },
  {
    "name": "SILO PHARMA INC.",
    "symbol": "SILO"
  },
  {
    "name": "SilverCrest Metals Inc",
    "symbol": "SILV"
  },
  {
    "name": "Grupo Simec SAB de CV",
    "symbol": "SIM"
  },
  {
    "name": "SIM Acquisition Corp. I",
    "symbol": "SIMA"
  },
  {
    "name": "SIM Acquisition Corp. I",
    "symbol": "SIMAU"
  },
  {
    "name": "SIM ACQUISITION CORP. I WTS 01/06/31 (TO SUB FOR ORD)",
    "symbol": "SIMAW"
  },
  {
    "name": "Silicon Motion Technology",
    "symbol": "SIMO"
  },
  {
    "name": "SPDR S&P Kensho Intelligent Structures ETF",
    "symbol": "SIMS"
  },
  {
    "name": "SINTX Technologies Inc",
    "symbol": "SINT"
  },
  {
    "name": "Touchstone Strategic Income Opportunities ETF",
    "symbol": "SIO"
  },
  {
    "name": "Sionna Therapeutics",
    "symbol": "SION"
  },
  {
    "name": "Sisecam Resources LP",
    "symbol": "SIRE"
  },
  {
    "name": "Sirius XM",
    "symbol": "SIRI"
  },
  {
    "name": "Shineco, Inc.",
    "symbol": "SISI"
  },
  {
    "name": "SITE Centers Corp.",
    "symbol": "SITC"
  },
  {
    "name": "SiteOne Landscape Supply",
    "symbol": "SITE"
  },
  {
    "name": "SiTime Corp",
    "symbol": "SITM"
  },
  {
    "name": "abrdn Physical Silver Shares ETF",
    "symbol": "SIVR"
  },
  {
    "name": "ETC 6 Meridian Mega Cap Equity ETF",
    "symbol": "SIXA"
  },
  {
    "name": "ALLIANZIM U.S. LARGE CAP 6 MONTH BUFFER10 JUN/DEC ETF",
    "symbol": "SIXD"
  },
  {
    "name": "AllianzIM U.S. Large Cap 6 Month Buffer10 Feb/Aug ETF",
    "symbol": "SIXF"
  },
  {
    "name": "DEFIANCE CONNECTIVE TECHNOLOGIES ETF",
    "symbol": "SIXG"
  },
  {
    "name": "ETC 6 Meridian Hedged Equity Index Option Strategy",
    "symbol": "SIXH"
  },
  {
    "name": "AllianzIM U.S. Large Cap 6 Month Buffer10 Jan/Jul ETF",
    "symbol": "SIXJ"
  },
  {
    "name": "ETC 6 Meridian Low Beta Equity Strategy ETF",
    "symbol": "SIXL"
  },
  {
    "name": "AllianzIM U.S. Large Cap 6 Month Buffer10 Apr/Oct ETF",
    "symbol": "SIXO"
  },
  {
    "name": "ALLIANZIM U.S. LARGE CAP 6 MONTH BUFFER10 MAR/SEP ETF",
    "symbol": "SIXP"
  },
  {
    "name": "ETC 6 Meridian Small Cap Equity ETF",
    "symbol": "SIXS"
  },
  {
    "name": "AllianzIM U.S. Large Cap 6 Month Buffer10 May/Nov ETF",
    "symbol": "SIXZ"
  },
  {
    "name": "iShares MSCI USA Size Factor ETF",
    "symbol": "SIZE"
  },
  {
    "name": "Scienjoy Holding Corp.",
    "symbol": "SJ"
  },
  {
    "name": "ProShares Short High Yield",
    "symbol": "SJB"
  },
  {
    "name": "Sanjac Alpha Core Plus Bond Etf",
    "symbol": "SJCP"
  },
  {
    "name": "Sanjac Alpha Low Duration Etf",
    "symbol": "SJLD"
  },
  {
    "name": "JM Smucker",
    "symbol": "SJM"
  },
  {
    "name": "SPDR Bloomberg Short Term High Yield Bond ETF",
    "symbol": "SJNK"
  },
  {
    "name": "San Juan Basin Royalty",
    "symbol": "SJT"
  },
  {
    "name": "Skyline Builders Group Holding",
    "symbol": "SKBL"
  },
  {
    "name": "Skeena Resources Ltd",
    "symbol": "SKE"
  },
  {
    "name": "Cboe SKEW Index",
    "symbol": "SKEW"
  },
  {
    "name": "ProShares UltraShort Financials",
    "symbol": "SKF"
  },
  {
    "name": "SK Growth Opportunities Corporation",
    "symbol": "SKGRU"
  },
  {
    "name": "Skillsoft Corp.",
    "symbol": "SKIL"
  },
  {
    "name": "The Beauty Health Corp.",
    "symbol": "SKIN"
  },
  {
    "name": "SKK Holdings Limited",
    "symbol": "SKK"
  },
  {
    "name": "Skillz Inc",
    "symbol": "SKLZ"
  },
  {
    "name": "SK Telecom",
    "symbol": "SKM"
  },
  {
    "name": "FlexShares Credit-Scored US Corporate Bond Index Fund",
    "symbol": "SKOR"
  },
  {
    "name": "TUTTLE CAPITAL DAILY 2X INVERSE REGIONAL BANKS ETF",
    "symbol": "SKRE"
  },
  {
    "name": "Tanger Factory Outlet Centers",
    "symbol": "SKT"
  },
  {
    "name": "SKYWARD SPECIALTY INS GROUP INC",
    "symbol": "SKWD"
  },
  {
    "name": "Skechers USA",
    "symbol": "SKX"
  },
  {
    "name": "Champion Homes",
    "symbol": "SKY"
  },
  {
    "name": "Skye Bioscience Inc.",
    "symbol": "SKYE"
  },
  {
    "name": "Sky Harbour",
    "symbol": "SKYH"
  },
  {
    "name": "Sky Harbour Warrant",
    "symbol": "SKYH.WS"
  },
  {
    "name": "Sky Quarry Inc",
    "symbol": "SKYQ"
  },
  {
    "name": "SkyWater Technology, Inc.",
    "symbol": "SKYT"
  },
  {
    "name": "ProShares Ultra Nasdaq Cloud Computing ETF",
    "symbol": "SKYU"
  },
  {
    "name": "SkyWest",
    "symbol": "SKYW"
  },
  {
    "name": "SKYX Platforms",
    "symbol": "SKYX"
  },
  {
    "name": "First Trust Cloud Computing ETF",
    "symbol": "SKYY"
  },
  {
    "name": "Silicon Laboratories",
    "symbol": "SLAB"
  },
  {
    "name": "Social Leverage Acquisition Corp I",
    "symbol": "SLAC"
  },
  {
    "name": "SOCIAL LEVERAGE ACQUISITION CORP I UNIT 1 CLA & 1/4 WT EXP",
    "symbol": "SLACU"
  },
  {
    "name": "Social Leverage Acquisition Corp I C/WTS 17/02/2028(TO PUR COM)",
    "symbol": "SLACW"
  },
  {
    "name": "Schlumberger",
    "symbol": "SLB"
  },
  {
    "name": "Select",
    "symbol": "SLCT"
  },
  {
    "name": "Solid Biosciences",
    "symbol": "SLDB"
  },
  {
    "name": "Slide Insurance Holdings Inc.",
    "symbol": "SLDE"
  },
  {
    "name": "Solid Power, Inc",
    "symbol": "SLDP"
  },
  {
    "name": "Solid Power, Inc. 2025/12/22 11.5C",
    "symbol": "SLDPW"
  },
  {
    "name": "Global X Short-Term Treasury Ladder ETF",
    "symbol": "SLDR"
  },
  {
    "name": "Super League Gaming Inc.",
    "symbol": "SLE"
  },
  {
    "name": "Sun Life",
    "symbol": "SLF"
  },
  {
    "name": "SL Green",
    "symbol": "SLG"
  },
  {
    "name": "Smart Logistics Global Limited",
    "symbol": "SLGB"
  },
  {
    "name": "SomaLogic, Inc.",
    "symbol": "SLGC"
  },
  {
    "name": "SomaLogic, Inc. Warrant 2026/08/31 11.5C",
    "symbol": "SLGCW"
  },
  {
    "name": "Sol-Gel Technologies",
    "symbol": "SLGL"
  },
  {
    "name": "Silgan",
    "symbol": "SLGN"
  },
  {
    "name": "Standard Lithium",
    "symbol": "SLI"
  },
  {
    "name": "SLM Corp",
    "symbol": "SLM"
  },
  {
    "name": "SLM Corp",
    "symbol": "SLMBP"
  },
  {
    "name": "Silence Therapeutics Plc",
    "symbol": "SLN"
  },
  {
    "name": "Southland Holdings",
    "symbol": "SLND"
  },
  {
    "name": "SOUTHLAND HOLDINGS INC C/WTS 01/09/2026 (TO PUR COM)",
    "symbol": "SLND.WS"
  },
  {
    "name": "STABILIS SOLUTIONS INC",
    "symbol": "SLNG"
  },
  {
    "name": "Soluna Holdings, Inc.",
    "symbol": "SLNH"
  },
  {
    "name": "Soluna Holdings, Inc.",
    "symbol": "SLNHP"
  },
  {
    "name": "Soleno Therapeutics",
    "symbol": "SLNO"
  },
  {
    "name": "TCW Senior Loan ETF",
    "symbol": "SLNZ"
  },
  {
    "name": "Proshares Ultra Solana ETF",
    "symbol": "SLON"
  },
  {
    "name": "Simulations Plus",
    "symbol": "SLP"
  },
  {
    "name": "iShares 0-5 Year Investment Grade Corporate Bond ETF",
    "symbol": "SLQD"
  },
  {
    "name": "SelectQuote, Inc.",
    "symbol": "SLQT"
  },
  {
    "name": "SLR Investment Corp",
    "symbol": "SLRC"
  },
  {
    "name": "Salarius Pharmaceuticals Inc",
    "symbol": "SLRX"
  },
  {
    "name": "SELLAS Life Sciences Group Inc.",
    "symbol": "SLS"
  },
  {
    "name": "SOLESENCE INC",
    "symbol": "SLSN"
  },
  {
    "name": "SOLARIS RESOURCES INC",
    "symbol": "SLSR"
  },
  {
    "name": "iShares Silver Trust",
    "symbol": "SLV"
  },
  {
    "name": "Sylvamo",
    "symbol": "SLVM"
  },
  {
    "name": "ETRACS Silver Shares Covered Call ETN",
    "symbol": "SLVO"
  },
  {
    "name": "iShares MSCI Global Silver and Metals Miners ETF",
    "symbol": "SLVP"
  },
  {
    "name": "Sprott Silver Miners & Physical Silver ETF",
    "symbol": "SLVR"
  },
  {
    "name": "VanEck Steel ETF",
    "symbol": "SLX"
  },
  {
    "name": "Silexion Therapeutics Corp",
    "symbol": "SLXN"
  },
  {
    "name": "BIOMOTION SCIENCES C/WTS EXP 14/08/2029 (TO PUR COM)",
    "symbol": "SLXNW"
  },
  {
    "name": "SPDR S&P 600 Small Cap Growth ETF",
    "symbol": "SLYG"
  },
  {
    "name": "SPDR S&P 600 Small Cap Value ETF",
    "symbol": "SLYV"
  },
  {
    "name": "SM Energy Co",
    "symbol": "SM"
  },
  {
    "name": "Smartstop Self Storage REIT Inc",
    "symbol": "SMA"
  },
  {
    "name": "AMPLIFY SMALL-MID CAP EQUITY ETF",
    "symbol": "SMAP"
  },
  {
    "name": "Smartsheet",
    "symbol": "SMAR"
  },
  {
    "name": "iShares Large Cap Max Buffer Sep ETF",
    "symbol": "SMAX"
  },
  {
    "name": "FT Vest U.S. Small Cap Moderate Buffer ETF - May",
    "symbol": "SMAY"
  },
  {
    "name": "VanEck Short Muni ETF",
    "symbol": "SMB"
  },
  {
    "name": "Southern Missouri",
    "symbol": "SMBC"
  },
  {
    "name": "SmartFinancial, Inc",
    "symbol": "SMBK"
  },
  {
    "name": "Schwab Mortgage-Backed Securities ETF",
    "symbol": "SMBS"
  },
  {
    "name": "Summit Midstream Corp",
    "symbol": "SMC"
  },
  {
    "name": "THEMES US SMALL CAP CASH FLOW CHAMPIONS ETF",
    "symbol": "SMCF"
  },
  {
    "name": "SUPER MICRO COMPUTER INC",
    "symbol": "SMCI"
  },
  {
    "name": "Graniteshares 2x Long Smci Daily Etf",
    "symbol": "SMCL"
  },
  {
    "name": "HILTON SMALL-MIDCAP OPPORTUNITY ETF",
    "symbol": "SMCO"
  },
  {
    "name": "DEFIANCE DAILY TARGET 2X LONG SMCI ETF",
    "symbol": "SMCX"
  },
  {
    "name": "Yieldmax Smci Option Income Strategy Etf",
    "symbol": "SMCY"
  },
  {
    "name": "DEFIANCE DAILY TARGET 2X SHORT SMCI ETF",
    "symbol": "SMCZ"
  },
  {
    "name": "ProShares UltraPro Short MidCap 400",
    "symbol": "SMDD"
  },
  {
    "name": "ProShares Russell 2000 Dividend Growers ETF",
    "symbol": "SMDV"
  },
  {
    "name": "INTECH S&P SMALL-MID CAP DIVERSIFIED ALPHA ETF",
    "symbol": "SMDX"
  },
  {
    "name": "Sumitomo Mitsui",
    "symbol": "SMFG"
  },
  {
    "name": "Scotts Miracle-Gro Company",
    "symbol": "SMG"
  },
  {
    "name": "VanEck Semiconductor ETF",
    "symbol": "SMH"
  },
  {
    "name": "ETRACS Monthly Pay 2xLeveraged US Small Cap High Dividend ETN Series B",
    "symbol": "SMHB"
  },
  {
    "name": "SEACOR Marine Holdings Inc.",
    "symbol": "SMHI"
  },
  {
    "name": "VanEck Fabless Semiconductor ETF",
    "symbol": "SMHX"
  },
  {
    "name": "SMITH-MIDLAND CORP",
    "symbol": "SMID"
  },
  {
    "name": "AAM Bahl & Gaynor Small/Mid Cap Income Growth ETF",
    "symbol": "SMIG"
  },
  {
    "name": "iShares MSCI India Small-Cap ETF",
    "symbol": "SMIN"
  },
  {
    "name": "Spectral IP, Inc.",
    "symbol": "SMIP"
  },
  {
    "name": "Zacks Small/Mid Cap Core Portfolio ETF",
    "symbol": "SMIZ"
  },
  {
    "name": "iShares U.S. Small Cap Equity Factor ETF",
    "symbol": "SMLF"
  },
  {
    "name": "HARBOR ACTIVE SMALL CAP ETF",
    "symbol": "SMLL"
  },
  {
    "name": "Semler Scientific, Inc.",
    "symbol": "SMLR"
  },
  {
    "name": "SPDR SSGA US Small Cap Low Volatility Index ETF",
    "symbol": "SMLV"
  },
  {
    "name": "iShares Russell 2500 ETF",
    "symbol": "SMMD"
  },
  {
    "name": "Summit Therapeutics PLC",
    "symbol": "SMMT"
  },
  {
    "name": "PIMCO Short Term Municipal Bond Exchange-Traded Fund",
    "symbol": "SMMU"
  },
  {
    "name": "iShares MSCI USA Small-Cap Min Vol Factor ETF",
    "symbol": "SMMV"
  },
  {
    "name": "PROSHARES ULTRASHORT MATERIALS",
    "symbol": "SMN"
  },
  {
    "name": "VanEck Low Carbon Energy ETF",
    "symbol": "SMOG"
  },
  {
    "name": "VanEck Morningstar SMID Moat ETF",
    "symbol": "SMOT"
  },
  {
    "name": "Standard",
    "symbol": "SMP"
  },
  {
    "name": "Simply Good Foods Company",
    "symbol": "SMPL"
  },
  {
    "name": "NuScale Power",
    "symbol": "SMR"
  },
  {
    "name": "NuScale Power Warrant",
    "symbol": "SMR.WS"
  },
  {
    "name": "Bushido Capital US Equity ETF",
    "symbol": "SMRI"
  },
  {
    "name": "SmartRent Inc.",
    "symbol": "SMRT"
  },
  {
    "name": "Smith Micro",
    "symbol": "SMSI"
  },
  {
    "name": "Defiance Daily Target 2X Short MSTR ETF",
    "symbol": "SMST"
  },
  {
    "name": "Semtech",
    "symbol": "SMTC"
  },
  {
    "name": "ALPS | SMITH CORE PLUS BOND ETF",
    "symbol": "SMTH"
  },
  {
    "name": "Sanara MedTech Inc.",
    "symbol": "SMTI"
  },
  {
    "name": "SmartKem, Inc.",
    "symbol": "SMTK"
  },
  {
    "name": "Tradr 2X Long SMR Daily ETF",
    "symbol": "SMU"
  },
  {
    "name": "T-REX 2x Long SMR Daily Target ETF",
    "symbol": "SMUP"
  },
  {
    "name": "Similarweb Ltd.",
    "symbol": "SMWB"
  },
  {
    "name": "Security Matters",
    "symbol": "SMX"
  },
  {
    "name": "SolarMax Technology",
    "symbol": "SMXT"
  },
  {
    "name": "Security Matters Warrant",
    "symbol": "SMXWW"
  },
  {
    "name": "SHARKNINJA INC",
    "symbol": "SN"
  },
  {
    "name": "Snap-on",
    "symbol": "SNA"
  },
  {
    "name": "Snail Inc.",
    "symbol": "SNAL"
  },
  {
    "name": "Snap Inc",
    "symbol": "SNAP"
  },
  {
    "name": "MOHR SECTOR NAV ETF",
    "symbol": "SNAV"
  },
  {
    "name": "Sleep Number Corporation",
    "symbol": "SNBR"
  },
  {
    "name": "Synchronoss Technologies, Inc.",
    "symbol": "SNCR"
  },
  {
    "name": "Synchronoss Technologies, Inc.",
    "symbol": "SNCRL"
  },
  {
    "name": "Sun Country Airlines Holdings, Inc.",
    "symbol": "SNCY"
  },
  {
    "name": "Smart Sand Inc.",
    "symbol": "SND"
  },
  {
    "name": "Senior Living Corp.",
    "symbol": "SNDA"
  },
  {
    "name": "SanDisk Corp.",
    "symbol": "SNDK"
  },
  {
    "name": "SNDL Inc.",
    "symbol": "SNDL"
  },
  {
    "name": "Schneider National Inc.",
    "symbol": "SNDR"
  },
  {
    "name": "Syndax Pharmaceuticals",
    "symbol": "SNDX"
  },
  {
    "name": "Senestech Inc.",
    "symbol": "SNES"
  },
  {
    "name": "StoneX Group Inc.",
    "symbol": "SNEX"
  },
  {
    "name": "Security National",
    "symbol": "SNFCA"
  },
  {
    "name": "Soligenix, Inc.",
    "symbol": "SNGX"
  },
  {
    "name": "Smith & Nephew PLC",
    "symbol": "SNN"
  },
  {
    "name": "Sonoma Pharmaceuticals, Inc.",
    "symbol": "SNOA"
  },
  {
    "name": "T-REX 2X Long SNOW Daily Target ETF",
    "symbol": "SNOU"
  },
  {
    "name": "FT Vest U.S. Small Cap Moderate Buffer ETF - November",
    "symbol": "SNOV"
  },
  {
    "name": "Snowflake",
    "symbol": "SNOW"
  },
  {
    "name": "YieldMax SNOW Option Income Strategy ETF",
    "symbol": "SNOY"
  },
  {
    "name": "Xtrackers S&P Dividend Aristocrats Screened ETF",
    "symbol": "SNPD"
  },
  {
    "name": "Xtrackers S&P 500 Scored & Screened ETF",
    "symbol": "SNPE"
  },
  {
    "name": "Xtrackers S&P 500 Growth Scored & Screened ETF",
    "symbol": "SNPG"
  },
  {
    "name": "Snap One Holdings Corp.",
    "symbol": "SNPO"
  },
  {
    "name": "Synopsys",
    "symbol": "SNPS"
  },
  {
    "name": "Xtrackers S&P 500 Value Scored & Screened ETF",
    "symbol": "SNPV"
  },
  {
    "name": "Sunrise Communications AG",
    "symbol": "SNRE"
  },
  {
    "name": "Sensei Biotherapeutics, Inc.",
    "symbol": "SNSE"
  },
  {
    "name": "Global X Internet of Things ETF",
    "symbol": "SNSR"
  },
  {
    "name": "Senstar Technologies",
    "symbol": "SNT"
  },
  {
    "name": "Sentage Holdings Inc",
    "symbol": "SNTG"
  },
  {
    "name": "MRP SYNTHEQUITY ETF",
    "symbol": "SNTH"
  },
  {
    "name": "Senti Biosciences, Inc.",
    "symbol": "SNTI"
  },
  {
    "name": "Synovus",
    "symbol": "SNV"
  },
  {
    "name": "SANUWAVE Health, Inc.",
    "symbol": "SNWV"
  },
  {
    "name": "Synnex",
    "symbol": "SNX"
  },
  {
    "name": "Sanofi SA",
    "symbol": "SNY"
  },
  {
    "name": "Synergy CHC Corp.",
    "symbol": "SNYR"
  },
  {
    "name": "Southern",
    "symbol": "SO"
  },
  {
    "name": "VOLATO GROUP INC",
    "symbol": "SOAR"
  },
  {
    "name": "VOLATO GROUP INC C/WTS (TO PUR COM CLASS A)",
    "symbol": "SOAR.WS"
  },
  {
    "name": "South Bow Corp",
    "symbol": "SOBO"
  },
  {
    "name": "SOBR SAFE INC.",
    "symbol": "SOBR"
  },
  {
    "name": "Sable Offshore Corp.",
    "symbol": "SOC"
  },
  {
    "name": "SOLARIUS CAPITAL ACQUISITION CORP UNIT 1 COM & 1/2 WT EXP",
    "symbol": "SOCAU"
  },
  {
    "name": "Global X Social Media ETF",
    "symbol": "SOCL"
  },
  {
    "name": "SoFi Technologies Inc.",
    "symbol": "SOFI"
  },
  {
    "name": "Sofi Technologies Inc. Warrant 2025/12/31 11.5C",
    "symbol": "SOFIW"
  },
  {
    "name": "2x Daily Software Platform ETF",
    "symbol": "SOFL"
  },
  {
    "name": "Amplify Samsung SOFR ETF",
    "symbol": "SOFR"
  },
  {
    "name": "DEFIANCE DAILY TARGET 2X LONG SOFI ETF",
    "symbol": "SOFX"
  },
  {
    "name": "Sound Group Inc.",
    "symbol": "SOGP"
  },
  {
    "name": "Sotherly",
    "symbol": "SOHO"
  },
  {
    "name": "Sotherly",
    "symbol": "SOHOB"
  },
  {
    "name": "Sotherly Hotels Inc",
    "symbol": "SOHON"
  },
  {
    "name": "Sotherly Hotels Inc",
    "symbol": "SOHOO"
  },
  {
    "name": "Sohu.com",
    "symbol": "SOHU"
  },
  {
    "name": "Southern Company (The) Series",
    "symbol": "SOJC"
  },
  {
    "name": "Southern Co",
    "symbol": "SOJD"
  },
  {
    "name": "Southern Co",
    "symbol": "SOJE"
  },
  {
    "name": "SOUTHERN CO SER 2025A 6.50% JR SUB NT DUE 15/03/2085",
    "symbol": "SOJF"
  },
  {
    "name": "EMEREN GROUP",
    "symbol": "SOL"
  },
  {
    "name": "SmartETFs Sustainable Energy II ETF",
    "symbol": "SOLR"
  },
  {
    "name": "2X SOLANA ETF",
    "symbol": "SOLT"
  },
  {
    "name": "Solventum",
    "symbol": "SOLV"
  },
  {
    "name": "SOLANA ETF",
    "symbol": "SOLZ"
  },
  {
    "name": "Sonoco",
    "symbol": "SON"
  },
  {
    "name": "Sonder Holdings Inc.",
    "symbol": "SOND"
  },
  {
    "name": "Sonder Holdings Inc.",
    "symbol": "SONDW"
  },
  {
    "name": "Sonim Technologies Inc",
    "symbol": "SONM"
  },
  {
    "name": "Sonnet BioTherapeutics Holdings, Inc.",
    "symbol": "SONN"
  },
  {
    "name": "Sonos Inc",
    "symbol": "SONO"
  },
  {
    "name": "Sony",
    "symbol": "SONY"
  },
  {
    "name": "Society Pass Inc.",
    "symbol": "SOPA"
  },
  {
    "name": "SOPHiA GENETICS SA",
    "symbol": "SOPH"
  },
  {
    "name": "Source Capital Inc",
    "symbol": "SOR"
  },
  {
    "name": "Top Win International Limited",
    "symbol": "SORA"
  },
  {
    "name": "SOS Limited",
    "symbol": "SOS"
  },
  {
    "name": "Sono-Tek Corp.",
    "symbol": "SOTK"
  },
  {
    "name": "Soulpower Acquisition Corp",
    "symbol": "SOUL"
  },
  {
    "name": "SOULPOWER ACQUISITION CORP ORD USD0.0001 CL A (SUB/RT)",
    "symbol": "SOUL.RT"
  },
  {
    "name": "SOULPOWER ACQUISITION CORP UNITS (1 CL A & 1 RT)",
    "symbol": "SOUL.U"
  },
  {
    "name": "SoundHound AI Inc",
    "symbol": "SOUN"
  },
  {
    "name": "SoundHound AI, Inc.",
    "symbol": "SOUNW"
  },
  {
    "name": "Defiance Daily Target 2X Long SOUN ETF",
    "symbol": "SOUX"
  },
  {
    "name": "Sovereigns Capital Flourish Fund",
    "symbol": "SOVF"
  },
  {
    "name": "SOW GOOD INC",
    "symbol": "SOWG"
  },
  {
    "name": "Philadelphia Semiconductor Index",
    "symbol": "SOX"
  },
  {
    "name": "Direxion Daily Semiconductors Bull 3x Shares",
    "symbol": "SOXL"
  },
  {
    "name": "Tradr 2X Long SOXX Monthly ETF",
    "symbol": "SOXM"
  },
  {
    "name": "Invesco PHLX Semiconductor ETF",
    "symbol": "SOXQ"
  },
  {
    "name": "Direxion Daily Semiconductors Bear 3x Shares",
    "symbol": "SOXS"
  },
  {
    "name": "Tradr 2X Long SOXX Weekly ETF",
    "symbol": "SOXW"
  },
  {
    "name": "iShares Semiconductor ETF",
    "symbol": "SOXX"
  },
  {
    "name": "YieldMax Target 12 Semiconductor Option Income ETF",
    "symbol": "SOXY"
  },
  {
    "name": "Teucrium Soybean Fund",
    "symbol": "SOYB"
  },
  {
    "name": "SPDR Portfolio Aggregate Bond ETF",
    "symbol": "SPAB"
  },
  {
    "name": "Safe Pro Group Inc",
    "symbol": "SPAI"
  },
  {
    "name": "THEMES CYBERSECURITY ETF",
    "symbol": "SPAM"
  },
  {
    "name": "HORIZON KINETICS SPAC ACTIVE ETF",
    "symbol": "SPAQ"
  },
  {
    "name": "Spectrum",
    "symbol": "SPB"
  },
  {
    "name": "Simplify U.S. Equity PLUS GBTC ETF",
    "symbol": "SPBC"
  },
  {
    "name": "SPDR Portfolio Corporate Bond ETF",
    "symbol": "SPBO"
  },
  {
    "name": "ALLIANZIM BUFFER15 UNCAPPED ALLOCATION ETF",
    "symbol": "SPBU"
  },
  {
    "name": "AllianzIM Buffer20 Allocation ETF",
    "symbol": "SPBW"
  },
  {
    "name": "AllianzIM 6 Month Buffer10 Allocation ETF",
    "symbol": "SPBX"
  },
  {
    "name": "CrossingBridge Pre-Merger SPAC ETF",
    "symbol": "SPC"
  },
  {
    "name": "SuperCom",
    "symbol": "SPCB"
  },
  {
    "name": "Virgin Galactic",
    "symbol": "SPCE"
  },
  {
    "name": "SPAC and New Issue ETF",
    "symbol": "SPCX"
  },
  {
    "name": "STKd 100% SMCI & 100% NVDA ETF",
    "symbol": "SPCY"
  },
  {
    "name": "RiverNorth Enhanced Pre-Merger SPAC ETF",
    "symbol": "SPCZ"
  },
  {
    "name": "Simplify US Equity PLUS Downside Convexity ETF",
    "symbol": "SPD"
  },
  {
    "name": "SPDR PORTFOLIO S&P SECTOR NEUTRAL DIVIDEND ETF",
    "symbol": "SPDG"
  },
  {
    "name": "Direxion Daily S&P 500 Bear 1x Shares",
    "symbol": "SPDN"
  },
  {
    "name": "AAM S&P 500 High Dividend Value ETF",
    "symbol": "SPDV"
  },
  {
    "name": "SPDR Portfolio Developed World ex-US ETF",
    "symbol": "SPDW"
  },
  {
    "name": "Special Opportunities Fund",
    "symbol": "SPE"
  },
  {
    "name": "Silver Pegasus Acquisition Corp.",
    "symbol": "SPEGU"
  },
  {
    "name": "Spinal Elements Holdings, Inc",
    "symbol": "SPEL"
  },
  {
    "name": "SPDR Portfolio Emerging Markets ETF",
    "symbol": "SPEM"
  },
  {
    "name": "SPDR Portfolio Europe ETF",
    "symbol": "SPEU"
  },
  {
    "name": "Global X SuperIncome Preferred ETF",
    "symbol": "SPFF"
  },
  {
    "name": "South Plains Financial Inc.",
    "symbol": "SPFI"
  },
  {
    "name": "Simon Property",
    "symbol": "SPG"
  },
  {
    "name": "S&P Global",
    "symbol": "SPGI"
  },
  {
    "name": "SPDR Portfolio MSCI Global Stock Market ETF",
    "symbol": "SPGM"
  },
  {
    "name": "Invesco S&P 500 GARP ETF",
    "symbol": "SPGP"
  },
  {
    "name": "Suburban Propane Partners LP",
    "symbol": "SPH"
  },
  {
    "name": "Invesco S&P 500 High Beta ETF",
    "symbol": "SPHB"
  },
  {
    "name": "Invesco S&P 500 High Dividend Low Volatility ETF",
    "symbol": "SPHD"
  },
  {
    "name": "Springview Holdings Ltd.",
    "symbol": "SPHL"
  },
  {
    "name": "Invesco S&P 500 Quality ETF",
    "symbol": "SPHQ"
  },
  {
    "name": "SPHERE ENTERTAINMENT CO",
    "symbol": "SPHR"
  },
  {
    "name": "SPDR Portfolio High Yield Bond ETF",
    "symbol": "SPHY"
  },
  {
    "name": "SPDR Portfolio Intermediate Term Corporate Bond ETF",
    "symbol": "SPIB"
  },
  {
    "name": "SPDR SSGA US Equity Premium Income ETF",
    "symbol": "SPIN"
  },
  {
    "name": "SPDR Portfolio TIPS ETF",
    "symbol": "SPIP"
  },
  {
    "name": "Spire Global Inc.",
    "symbol": "SPIR"
  },
  {
    "name": "Spire Global Inc. Warran 2030/01/01 11.5C",
    "symbol": "SPIR.WS"
  },
  {
    "name": "Spark I Acquisition Corp",
    "symbol": "SPKL"
  },
  {
    "name": "Spark I Acquisition Corp.",
    "symbol": "SPKLU"
  },
  {
    "name": "SPARK I ACQUISITION CORP C/WTS 01/10/2030(TO PUR COM)",
    "symbol": "SPKLW"
  },
  {
    "name": "SPDR Portfolio Long Term Corporate Bond ETF",
    "symbol": "SPLB"
  },
  {
    "name": "SPDR Portfolio S&P 500 ETF",
    "symbol": "SPLG"
  },
  {
    "name": "Invesco S&P 500 Low Volatility ETF",
    "symbol": "SPLV"
  },
  {
    "name": "Sound Point Meridian Capital",
    "symbol": "SPMA"
  },
  {
    "name": "SPDR Portfolio Mortgage Backed Bond ETF",
    "symbol": "SPMB"
  },
  {
    "name": "Sound Point Meridian Capital Inc",
    "symbol": "SPMC"
  },
  {
    "name": "SPDR Portfolio S&P 400 Mid Cap ETF",
    "symbol": "SPMD"
  },
  {
    "name": "Sound Point Meridian Capital, Inc.",
    "symbol": "SPME"
  },
  {
    "name": "Invesco S&P 500 Momentum ETF",
    "symbol": "SPMO"
  },
  {
    "name": "Invesco S&P 500 Minimum Variance ETF",
    "symbol": "SPMV"
  },
  {
    "name": "Sapiens International Corp NV",
    "symbol": "SPNS"
  },
  {
    "name": "SiriusPoint Ltd.",
    "symbol": "SPNT"
  },
  {
    "name": "Spok",
    "symbol": "SPOK"
  },
  {
    "name": "Spotify Technology S.A.",
    "symbol": "SPOT"
  },
  {
    "name": "SIMPPLE Ltd.",
    "symbol": "SPPL"
  },
  {
    "name": "Sprott Physical Platinum and Palladium Trust",
    "symbol": "SPPP"
  },
  {
    "name": "Spirit AeroSystems",
    "symbol": "SPR"
  },
  {
    "name": "SciSparc Ltd.",
    "symbol": "SPRC"
  },
  {
    "name": "SP Funds S&P Global REIT Sharia ETF",
    "symbol": "SPRE"
  },
  {
    "name": "Spark Education Limited",
    "symbol": "SPRK"
  },
  {
    "name": "Spero Therapeutics Inc.",
    "symbol": "SPRO"
  },
  {
    "name": "Support.com",
    "symbol": "SPRT"
  },
  {
    "name": "Spruce Power Holding Corporation",
    "symbol": "SPRU"
  },
  {
    "name": "Spear Alpha ETF",
    "symbol": "SPRX"
  },
  {
    "name": "ARS PHARMACEUTICALS INC",
    "symbol": "SPRY"
  },
  {
    "name": "SPDR Portfolio Short Term Corporate Bond ETF",
    "symbol": "SPSB"
  },
  {
    "name": "SPS Commerce",
    "symbol": "SPSC"
  },
  {
    "name": "SP Funds Dow Jones Global Sukuk ETF",
    "symbol": "SPSK"
  },
  {
    "name": "SPDR Portfolio S&P 600 Small Cap ETF",
    "symbol": "SPSM"
  },
  {
    "name": "Sprout Social, Inc.",
    "symbol": "SPT"
  },
  {
    "name": "SPDR PORTFOLIO TREASURY ETF",
    "symbol": "SPTB"
  },
  {
    "name": "SP FUNDS S&P GLOBAL TECHNOLOGY ETF",
    "symbol": "SPTE"
  },
  {
    "name": "SPDR Portfolio Intermediate Term Treasury ETF",
    "symbol": "SPTI"
  },
  {
    "name": "SPDR Portfolio Long Term Treasury ETF",
    "symbol": "SPTL"
  },
  {
    "name": "SPDR Portfolio S&P 1500 Composite Stock Market ETF",
    "symbol": "SPTM"
  },
  {
    "name": "SpartanNash",
    "symbol": "SPTN"
  },
  {
    "name": "SPDR Portfolio Short Term Treasury ETF",
    "symbol": "SPTS"
  },
  {
    "name": "Simplify US Equity PLUS Upside Convexity ETF",
    "symbol": "SPUC"
  },
  {
    "name": "SP Funds S&P 500 Sharia Industry Exclusions ETF",
    "symbol": "SPUS"
  },
  {
    "name": "Innovator Equity Premium Income - Daily PutWrite ETF",
    "symbol": "SPUT"
  },
  {
    "name": "Direxion Daily S&P 500 Bull 2X Shares",
    "symbol": "SPUU"
  },
  {
    "name": "Invesco S&P 500 Value with Momentum ETF",
    "symbol": "SPVM"
  },
  {
    "name": "Invesco S&P 500 Enhanced Value ETF",
    "symbol": "SPVU"
  },
  {
    "name": "Sportsman’s Warehouse",
    "symbol": "SPWH"
  },
  {
    "name": "SP FUNDS S&P WORLD (EX-US) ETF",
    "symbol": "SPWO"
  },
  {
    "name": "Complete Solaria, Inc.",
    "symbol": "SPWR"
  },
  {
    "name": "COMPLETE SOLARIA INC C/WTS 31/07/2028 (TO PUR COM)",
    "symbol": "SPWRW"
  },
  {
    "name": "ProShares S&P 500 Bond ETF",
    "symbol": "SPXB"
  },
  {
    "name": "SPX Technologies",
    "symbol": "SPXC"
  },
  {
    "name": "Xtrackers S&P 500 Diversified Sector Weight ETF",
    "symbol": "SPXD"
  },
  {
    "name": "ProShares S&P 500 Ex-Energy ETF",
    "symbol": "SPXE"
  },
  {
    "name": "Direxion Daily S&P 500 Bull 3x Shares",
    "symbol": "SPXL"
  },
  {
    "name": "Azoria 500 Meritocracy ETF",
    "symbol": "SPXM"
  },
  {
    "name": "Proshares S&P 500 EX-Financials ETF",
    "symbol": "SPXN"
  },
  {
    "name": "Direxion Daily S&P 500 Bear 3X Shares",
    "symbol": "SPXS"
  },
  {
    "name": "ProShares S&P 500 Ex-Technology ETF",
    "symbol": "SPXT"
  },
  {
    "name": "ProShares UltraPro Short S&P 500",
    "symbol": "SPXU"
  },
  {
    "name": "Proshares S&P 500 EX-Health Care ETF",
    "symbol": "SPXV"
  },
  {
    "name": "Nuveen S&P 500 Dynamic Overwrite Fund",
    "symbol": "SPXX"
  },
  {
    "name": "SPDR S&P 500 ETF Trust",
    "symbol": "SPY"
  },
  {
    "name": "Twin Oak Endure ETF",
    "symbol": "SPYA"
  },
  {
    "name": "Tradr 2X Long SPY Weekly ETF",
    "symbol": "SPYB"
  },
  {
    "name": "Simplify US Equity PLUS Convexity ETF",
    "symbol": "SPYC"
  },
  {
    "name": "SPDR Portfolio S&P 500 High Dividend ETF",
    "symbol": "SPYD"
  },
  {
    "name": "SPDR Portfolio S&P 500 Growth ETF",
    "symbol": "SPYG"
  },
  {
    "name": "NEOS S&P 500 Hedged Equity Income ETF",
    "symbol": "SPYH"
  },
  {
    "name": "NEOS S&P 500 High Income ETF",
    "symbol": "SPYI"
  },
  {
    "name": "Tradr 2X Long SPY Monthly ETF",
    "symbol": "SPYM"
  },
  {
    "name": "Tradr 2X Long SPY Quarterly ETF",
    "symbol": "SPYQ"
  },
  {
    "name": "Defiance S&P 500 Target Income ETF",
    "symbol": "SPYT"
  },
  {
    "name": "MAX S&P 500 4X Leveraged ETN",
    "symbol": "SPYU"
  },
  {
    "name": "SPDR Portfolio S&P 500 Value ETF",
    "symbol": "SPYV"
  },
  {
    "name": "SPDR S&P Fossil Fuel Reserves Free ETF",
    "symbol": "SPYX"
  },
  {
    "name": "LeaderShares Equity Skew ETF",
    "symbol": "SQEW"
  },
  {
    "name": "Presidio Property Trust",
    "symbol": "SQFT"
  },
  {
    "name": "Presidio Property Trust",
    "symbol": "SQFTP"
  },
  {
    "name": "PRESIDIO PPTY TR INC C/WTS (TO PUR COM)",
    "symbol": "SQFTW"
  },
  {
    "name": "Royce Quant Small-Cap Quality Value ETF",
    "symbol": "SQLV"
  },
  {
    "name": "Sociedad Quimica Y Minera De Chile SA",
    "symbol": "SQM"
  },
  {
    "name": "FT Vest U.S. Equity Quarterly Max Buffer ETF",
    "symbol": "SQMX"
  },
  {
    "name": "Sequans Communications SA",
    "symbol": "SQNS"
  },
  {
    "name": "ProShares UltraPro Short QQQ",
    "symbol": "SQQQ"
  },
  {
    "name": "Spire",
    "symbol": "SR"
  },
  {
    "name": "Sportradar Group AG",
    "symbol": "SRAD"
  },
  {
    "name": "SR Bancorp Inc",
    "symbol": "SRBK"
  },
  {
    "name": "Spirit Realty Capital",
    "symbol": "SRC"
  },
  {
    "name": "1st Source",
    "symbol": "SRCE"
  },
  {
    "name": "Surmodics",
    "symbol": "SRDX"
  },
  {
    "name": "Sempra",
    "symbol": "SRE"
  },
  {
    "name": "SEMPRA ENERGY O",
    "symbol": "SREA"
  },
  {
    "name": "Global X SuperDividend REIT ETF",
    "symbol": "SRET"
  },
  {
    "name": "Surf Air Mobility Inc.",
    "symbol": "SRFM"
  },
  {
    "name": "Seritage Growth Properties",
    "symbol": "SRG"
  },
  {
    "name": "SRH U.S. Quality GARP ETF",
    "symbol": "SRHQ"
  },
  {
    "name": "SRH REIT COVERED CALL ETF",
    "symbol": "SRHR"
  },
  {
    "name": "Stoneridge",
    "symbol": "SRI"
  },
  {
    "name": "Scully Royalty",
    "symbol": "SRL"
  },
  {
    "name": "SPDR Blackstone Senior Loan ETF",
    "symbol": "SRLN"
  },
  {
    "name": "CALAMOS ANTETOKOUNMPO GLOBAL SUSTAINABLE EQUITIES ETF",
    "symbol": "SROI"
  },
  {
    "name": "Sarepta Therapeutics",
    "symbol": "SRPT"
  },
  {
    "name": "Scholar Rock Holding Corp",
    "symbol": "SRRK"
  },
  {
    "name": "ProShares UltraShort Real Estate",
    "symbol": "SRS"
  },
  {
    "name": "Sensus Healthcare",
    "symbol": "SRTS"
  },
  {
    "name": "ProShares UltraPro Short Russell 2000",
    "symbol": "SRTY"
  },
  {
    "name": "Cushing MLP Total Return Fund",
    "symbol": "SRV"
  },
  {
    "name": "PACER DATA & INFRASTRUCTURE REAL ESTATE ETF",
    "symbol": "SRVR"
  },
  {
    "name": "SRX Health Solutions, Inc.",
    "symbol": "SRXH"
  },
  {
    "name": "Surrozen, Inc.",
    "symbol": "SRZN"
  },
  {
    "name": "Surrozen, Inc. Warrant",
    "symbol": "SRZNW"
  },
  {
    "name": "South State",
    "symbol": "SSB"
  },
  {
    "name": "Summit State Bank",
    "symbol": "SSBI"
  },
  {
    "name": "Simpson Manufacturing",
    "symbol": "SSD"
  },
  {
    "name": "DAY HAGAN/NED DAVIS RESEARCH SMART SECTOR FIXED INCOME ETF",
    "symbol": "SSFI"
  },
  {
    "name": "ProShares UltraShort Semiconductors",
    "symbol": "SSG"
  },
  {
    "name": "SS Innovations International, Inc.",
    "symbol": "SSII"
  },
  {
    "name": "REX-OSPREY SOL + Staking ETF",
    "symbol": "SSK"
  },
  {
    "name": "Strata Skin Sciences",
    "symbol": "SSKN"
  },
  {
    "name": "Sasol",
    "symbol": "SSL"
  },
  {
    "name": "SS&C Technologies Holdings Inc",
    "symbol": "SSNC"
  },
  {
    "name": "Silver Spring Networks",
    "symbol": "SSNI"
  },
  {
    "name": "ProShares Ultra S&P500",
    "symbol": "SSO"
  },
  {
    "name": "E W Scripps",
    "symbol": "SSP"
  },
  {
    "name": "Silver Spike Acquisition Corp.",
    "symbol": "SSPKU"
  },
  {
    "name": "Janus Henderson US Sustainable Equity ETF",
    "symbol": "SSPX"
  },
  {
    "name": "Stratified LargeCap Index ETF",
    "symbol": "SSPY"
  },
  {
    "name": "SSR Mining Inc",
    "symbol": "SSRM"
  },
  {
    "name": "Sutter Rock Capital Corp.",
    "symbol": "SSSS"
  },
  {
    "name": "SURO CAP CORP 6.00% NOTES DUE 30/12/2026",
    "symbol": "SSSSL"
  },
  {
    "name": "System1",
    "symbol": "SST"
  },
  {
    "name": "System1",
    "symbol": "SST.WS"
  },
  {
    "name": "SOUNDTHINKING INC",
    "symbol": "SSTI"
  },
  {
    "name": "Shutterstock",
    "symbol": "SSTK"
  },
  {
    "name": "Day Hagan Smart Sector ETF",
    "symbol": "SSUS"
  },
  {
    "name": "Day Hagan Smart Sector International ETF",
    "symbol": "SSXU"
  },
  {
    "name": "SunLink Health",
    "symbol": "SSY"
  },
  {
    "name": "Stratasys",
    "symbol": "SSYS"
  },
  {
    "name": "Sensata Technologies Holding N.V.",
    "symbol": "ST"
  },
  {
    "name": "Staar Surgical",
    "symbol": "STAA"
  },
  {
    "name": "Staffing 360 Solutions",
    "symbol": "STAF"
  },
  {
    "name": "Stag Industrial",
    "symbol": "STAG"
  },
  {
    "name": "Scantech AI Systems Inc",
    "symbol": "STAI"
  },
  {
    "name": "Stak Inc",
    "symbol": "STAK"
  },
  {
    "name": "MACQUARIE TAX-FREE USA SHORT TERM ETF",
    "symbol": "STAX"
  },
  {
    "name": "S&T Bancorp Inc",
    "symbol": "STBA"
  },
  {
    "name": "Short-Term Bond ETF",
    "symbol": "STBF"
  },
  {
    "name": "Stewart Information",
    "symbol": "STC"
  },
  {
    "name": "Schwab Crypto Thematic ETF",
    "symbol": "STCE"
  },
  {
    "name": "Steel Connect",
    "symbol": "STCN"
  },
  {
    "name": "STERIS plc",
    "symbol": "STE"
  },
  {
    "name": "Santech Holdings Limited",
    "symbol": "STEC"
  },
  {
    "name": "Stellar Bancorp, Inc.",
    "symbol": "STEL"
  },
  {
    "name": "Stem Inc.",
    "symbol": "STEM"
  },
  {
    "name": "StepStone Group Inc.",
    "symbol": "STEP"
  },
  {
    "name": "SRH Total Return Fund Inc",
    "symbol": "STEW"
  },
  {
    "name": "Star Fashion Culture Holdings Limited",
    "symbol": "STFS"
  },
  {
    "name": "Sunlands Online Education Group",
    "symbol": "STG"
  },
  {
    "name": "Stagwell Inc.",
    "symbol": "STGW"
  },
  {
    "name": "STMicroelectronics NV ADRhedged TM",
    "symbol": "STHH"
  },
  {
    "name": "Star Holdings",
    "symbol": "STHO"
  },
  {
    "name": "Solidion Technology Inc.",
    "symbol": "STI"
  },
  {
    "name": "Neuronetics Inc.",
    "symbol": "STIM"
  },
  {
    "name": "iShares 0-5 Year TIPS Bond ETF",
    "symbol": "STIP"
  },
  {
    "name": "SEMANTIX INC C/WTS 03/08/2027 (TO PUR COM)",
    "symbol": "STIXW"
  },
  {
    "name": "Columbia Seligman Premium Technology Growth Fund",
    "symbol": "STK"
  },
  {
    "name": "Steakholder Foods",
    "symbol": "STKH"
  },
  {
    "name": "SunOpta",
    "symbol": "STKL"
  },
  {
    "name": "One Group Hospitality",
    "symbol": "STKS"
  },
  {
    "name": "Stellantis NV",
    "symbol": "STLA"
  },
  {
    "name": "Steel Dynamics",
    "symbol": "STLD"
  },
  {
    "name": "STMicroelectronics NV",
    "symbol": "STM"
  },
  {
    "name": "Stantec",
    "symbol": "STN"
  },
  {
    "name": "Hennessy Sustainable ETF",
    "symbol": "STNC"
  },
  {
    "name": "StoneCo",
    "symbol": "STNE"
  },
  {
    "name": "Scorpio Tankers",
    "symbol": "STNG"
  },
  {
    "name": "Stoke Therapeutics, Inc.",
    "symbol": "STOK"
  },
  {
    "name": "SPDR DoubleLine Short Duration Total Return Tactical ETF",
    "symbol": "STOT"
  },
  {
    "name": "Horizon Core Equity ETF",
    "symbol": "STOX"
  },
  {
    "name": "PIMCO 1-5 Year U.S. TIPS Index Exchange-Traded Fund",
    "symbol": "STPZ"
  },
  {
    "name": "Sitio Royalties Corp.",
    "symbol": "STR"
  },
  {
    "name": "Strayer Education",
    "symbol": "STRA"
  },
  {
    "name": "MicroStrategy Inc. Perpetual Stretch Preferred",
    "symbol": "STRC"
  },
  {
    "name": "Micro Strategy Perpetual A Preferred",
    "symbol": "STRD"
  },
  {
    "name": "Strategy",
    "symbol": "STRF"
  },
  {
    "name": "MICROSTRATEGY 8.00% SERIES A PERPETUAL STRIKE PFD",
    "symbol": "STRK"
  },
  {
    "name": "Sterling Construction",
    "symbol": "STRL"
  },
  {
    "name": "Streamline Health Solutions",
    "symbol": "STRM"
  },
  {
    "name": "Stran & Company Equity Warrant Exp 1st Nov 2026 Warrant",
    "symbol": "STRNW"
  },
  {
    "name": "Sutro Biopharma Inc",
    "symbol": "STRO"
  },
  {
    "name": "Star Equity Holdings, Inc.",
    "symbol": "STRR"
  },
  {
    "name": "Star Equity Holdings, Inc.",
    "symbol": "STRRP"
  },
  {
    "name": "Stratus Properties",
    "symbol": "STRS"
  },
  {
    "name": "Strattec Security",
    "symbol": "STRT"
  },
  {
    "name": "Strive 500 ETF",
    "symbol": "STRV"
  },
  {
    "name": "Strawberry Fields REIT, Inc.",
    "symbol": "STRW"
  },
  {
    "name": "Starry Group Holdings Inc Warrant 2027/03/29 11.5C",
    "symbol": "STRY.WS"
  },
  {
    "name": "Starz Entertainment Corporation",
    "symbol": "STRZ"
  },
  {
    "name": "Starz",
    "symbol": "STRZA"
  },
  {
    "name": "Starz",
    "symbol": "STRZB"
  },
  {
    "name": "Sharps Technology",
    "symbol": "STSS"
  },
  {
    "name": "SHARPS TECHNOLOGY INC C/WTS (TO PUR COM)",
    "symbol": "STSSW"
  },
  {
    "name": "State",
    "symbol": "STT"
  },
  {
    "name": "Shattuck Labs, Inc.",
    "symbol": "STTK"
  },
  {
    "name": "Stevanato Group S.p.A.",
    "symbol": "STVN"
  },
  {
    "name": "Starwood Property",
    "symbol": "STWD"
  },
  {
    "name": "Seagate Technology PLC",
    "symbol": "STX"
  },
  {
    "name": "STRIVE 1000 DIVIDEND GROWTH ETF",
    "symbol": "STXD"
  },
  {
    "name": "STRIVE EMERGING MARKETS EX-CHINA ETF",
    "symbol": "STXE"
  },
  {
    "name": "STRIVE 1000 GROWTH ETF",
    "symbol": "STXG"
  },
  {
    "name": "STRIVE INTERNATIONAL DEVELOPED MARKETS ETF",
    "symbol": "STXI"
  },
  {
    "name": "Strive Small-Cap ETF",
    "symbol": "STXK"
  },
  {
    "name": "Strive Mid-Cap ETF",
    "symbol": "STXM"
  },
  {
    "name": "Stereotaxis Inc",
    "symbol": "STXS"
  },
  {
    "name": "STRIVE TOTAL RETURN BOND ETF",
    "symbol": "STXT"
  },
  {
    "name": "STRIVE 1000 VALUE ETF",
    "symbol": "STXV"
  },
  {
    "name": "Constellation",
    "symbol": "STZ"
  },
  {
    "name": "Suncor",
    "symbol": "SU"
  },
  {
    "name": "iShares Short-Term National Muni Bond ETF",
    "symbol": "SUB"
  },
  {
    "name": "BioLingus",
    "symbol": "SUBL"
  },
  {
    "name": "SU Group Holdings",
    "symbol": "SUGP"
  },
  {
    "name": "Sun Communities",
    "symbol": "SUI"
  },
  {
    "name": "Sunoco LP",
    "symbol": "SUN"
  },
  {
    "name": "SUNation Energy Inc",
    "symbol": "SUNE"
  },
  {
    "name": "XUHANG HOLDINGS LIMITED",
    "symbol": "SUNH"
  },
  {
    "name": "Sunrise Realty Trust Inc",
    "symbol": "SUNS"
  },
  {
    "name": "PROSHARES SUPPLY CHAIN LOGISTICS ETF",
    "symbol": "SUPL"
  },
  {
    "name": "Supernus Pharmaceuticals",
    "symbol": "SUPN"
  },
  {
    "name": "TCW Transform Supply Chain ETF",
    "symbol": "SUPP"
  },
  {
    "name": "Grupo Supervielle SA",
    "symbol": "SUPV"
  },
  {
    "name": "Super X AI Technology Limited",
    "symbol": "SUPX"
  },
  {
    "name": "AdvisorShares Insiders Advantage ETF",
    "symbol": "SURE"
  },
  {
    "name": "SURGEPAYS INC.",
    "symbol": "SURG"
  },
  {
    "name": "SurgePays, Inc. Warrant",
    "symbol": "SURGW"
  },
  {
    "name": "SIMPLIFY PROPEL OPPORTUNITIES ETF",
    "symbol": "SURI"
  },
  {
    "name": "iShares MSCI USA ESG Select ETF",
    "symbol": "SUSA"
  },
  {
    "name": "iShares ESG Aware 1-5 Year USD Corporate Bond ETF",
    "symbol": "SUSB"
  },
  {
    "name": "iShares ESG Aware USD Corporate Bond ETF",
    "symbol": "SUSC"
  },
  {
    "name": "iShares ESG MSCI USA Leaders ETF",
    "symbol": "SUSL"
  },
  {
    "name": "SOLARBANK CORP",
    "symbol": "SUUN"
  },
  {
    "name": "Suzano Papel e Celulose SA",
    "symbol": "SUZ"
  },
  {
    "name": "Sinovac Biotech",
    "symbol": "SVA"
  },
  {
    "name": "Starboard Value Acquisition Corp.",
    "symbol": "SVACU"
  },
  {
    "name": "iShares US Small Cap Value Factor ETF",
    "symbol": "SVAL"
  },
  {
    "name": "Service Properties Trust",
    "symbol": "SVC"
  },
  {
    "name": "STELLAR V CAPITAL CORP",
    "symbol": "SVCC"
  },
  {
    "name": "Stellar V Capital Corp.",
    "symbol": "SVCCU"
  },
  {
    "name": "STELLAR V CAPITAL CORP C/WTS 1/13/2030 (TO PUR COM)",
    "symbol": "SVCCW"
  },
  {
    "name": "Silvaco Group",
    "symbol": "SVCO"
  },
  {
    "name": "Spring Valley Acquisition Corp II",
    "symbol": "SVII"
  },
  {
    "name": "Spring Valley Acquisition Corp. II",
    "symbol": "SVIIR"
  },
  {
    "name": "Spring Valley Acquisition Corp. II",
    "symbol": "SVIIU"
  },
  {
    "name": "Spring Valley Acquisition II Equity Warrants Exp 12th Oct 2027",
    "symbol": "SVIIW"
  },
  {
    "name": "-1X Short VIX Futures ETF",
    "symbol": "SVIX"
  },
  {
    "name": "Silvercorp Metals Inc",
    "symbol": "SVM"
  },
  {
    "name": "Seven Islands Inc",
    "symbol": "SVNIU"
  },
  {
    "name": "Seven Oaks Acquisition",
    "symbol": "SVOKU"
  },
  {
    "name": "Simplify Volatility Premium ETF",
    "symbol": "SVOL"
  },
  {
    "name": "Savara Inc",
    "symbol": "SVRA"
  },
  {
    "name": "SAVERONE 2014 LTD",
    "symbol": "SVRE"
  },
  {
    "name": "SaverOne 2014 Equity Warrant Exp 4th May 2027 Warrant",
    "symbol": "SVREW"
  },
  {
    "name": "Servotronics",
    "symbol": "SVT"
  },
  {
    "name": "Savers Value Village, Inc.",
    "symbol": "SVV"
  },
  {
    "name": "ProShares Short VIX Short-Term Futures ETF",
    "symbol": "SVXY"
  },
  {
    "name": "Smurfit WestRock PLC",
    "symbol": "SW"
  },
  {
    "name": "Stran & Company, Inc.",
    "symbol": "SWAG"
  },
  {
    "name": "Stran & Company, Inc.",
    "symbol": "SWAGW"
  },
  {
    "name": "Amplify BlackSwan Growth & Treasury Core ETF",
    "symbol": "SWAN"
  },
  {
    "name": "Smith And Wesson Brands Inc",
    "symbol": "SWBI"
  },
  {
    "name": "Stillwater Mining",
    "symbol": "SWC"
  },
  {
    "name": "Switch Inc.",
    "symbol": "SWCH"
  },
  {
    "name": "SolarWinds Corp",
    "symbol": "SWI"
  },
  {
    "name": "Latham Group, Inc.",
    "symbol": "SWIM"
  },
  {
    "name": "Solowin Holdings, Ltd.",
    "symbol": "SWIN"
  },
  {
    "name": "Stanley Black & Decker",
    "symbol": "SWK"
  },
  {
    "name": "SWK Holdings Corp",
    "symbol": "SWKH"
  },
  {
    "name": "SWK HOLDINGS CORPORATION 9% NTS 31/01/27 USD25",
    "symbol": "SWKHL"
  },
  {
    "name": "Skyworks Solutions",
    "symbol": "SWKS"
  },
  {
    "name": "SWP Growth & Income ETF",
    "symbol": "SWP"
  },
  {
    "name": "Clean Energy Special Situations Corp.",
    "symbol": "SWSSU"
  },
  {
    "name": "Swvl Holdings",
    "symbol": "SWVL"
  },
  {
    "name": "Swvl Holdings Warrant 2027/04/01 11.5C",
    "symbol": "SWVLW"
  },
  {
    "name": "Southwest Gas",
    "symbol": "SWX"
  },
  {
    "name": "Total Return Securities Fund",
    "symbol": "SWZ"
  },
  {
    "name": "SunCoke",
    "symbol": "SXC"
  },
  {
    "name": "Standex",
    "symbol": "SXI"
  },
  {
    "name": "ETC 6 Meridian Quality Growth ETF",
    "symbol": "SXQG"
  },
  {
    "name": "Sensient",
    "symbol": "SXT"
  },
  {
    "name": "China SXT Pharmaceuticals",
    "symbol": "SXTC"
  },
  {
    "name": "60 degrees pharmaceuticals, Inc.",
    "symbol": "SXTP"
  },
  {
    "name": "60 Degrees Pharmaceuticals Equity Warrants Exp 16 May 2028 Warrant",
    "symbol": "SXTPW"
  },
  {
    "name": "So Young",
    "symbol": "SY"
  },
  {
    "name": "Stock Yards",
    "symbol": "SYBT"
  },
  {
    "name": "Synlogic, Inc.",
    "symbol": "SYBX"
  },
  {
    "name": "Synchrony",
    "symbol": "SYF"
  },
  {
    "name": "Synchrony Financial",
    "symbol": "SYF-B"
  },
  {
    "name": "AB Short Duration High Yield ETF",
    "symbol": "SYFI"
  },
  {
    "name": "Stryker",
    "symbol": "SYK"
  },
  {
    "name": "Cambria Shareholder Yield ETF",
    "symbol": "SYLD"
  },
  {
    "name": "Symbotic Inc.",
    "symbol": "SYM"
  },
  {
    "name": "Synaptics",
    "symbol": "SYNA"
  },
  {
    "name": "PUTNAM BIOREVOLUTION ETF",
    "symbol": "SYNB"
  },
  {
    "name": "Silynxcom Ltd.",
    "symbol": "SYNX"
  },
  {
    "name": "Sypris Solutions",
    "symbol": "SYPR"
  },
  {
    "name": "SPYRE THERAPEUTICS INC",
    "symbol": "SYRE"
  },
  {
    "name": "Siyata Mobile Inc.",
    "symbol": "SYTA"
  },
  {
    "name": "Siyata Mobile Inc. Warrant",
    "symbol": "SYTAW"
  },
  {
    "name": "Sysco",
    "symbol": "SYY"
  },
  {
    "name": "PROSHARES ULTRASHORT CONSUMER STAPLES",
    "symbol": "SZK"
  },
  {
    "name": "Pacer CFRA-Stovall Equal Weight Seasonal Rotation ETF",
    "symbol": "SZNE"
  },
  {
    "name": "SIZZLE ACQUISITION CORP II",
    "symbol": "SZZL"
  },
  {
    "name": "Sizzle Acquisition Corp II",
    "symbol": "SZZLR"
  },
  {
    "name": "Sizzle Acquisition Corp",
    "symbol": "SZZLU"
  },
  {
    "name": "AT&T Inc",
    "symbol": "T"
  },
  {
    "name": "TransAlta",
    "symbol": "TAC"
  },
  {
    "name": "Titan Acquisition Corp",
    "symbol": "TACH"
  },
  {
    "name": "Titan Acquisition Corp.",
    "symbol": "TACHU"
  },
  {
    "name": "TITAN ACQUISITION CORP C/WTS 16/05/31(TO PUR COM)",
    "symbol": "TACHW"
  },
  {
    "name": "Fairlead Tactical Sector ETF",
    "symbol": "TACK"
  },
  {
    "name": "BERTO ACQUISITION CORP",
    "symbol": "TACO"
  },
  {
    "name": "Berto Acquisition Corp.",
    "symbol": "TACOU"
  },
  {
    "name": "Berto Acquisition Corp",
    "symbol": "TACOW"
  },
  {
    "name": "Transact",
    "symbol": "TACT"
  },
  {
    "name": "AB Tax-Aware Short Duration Municipal ETF",
    "symbol": "TAFI"
  },
  {
    "name": "AB TAX-AWARE LONG MUNICIPAL ETF",
    "symbol": "TAFL"
  },
  {
    "name": "AB TAX-AWARE INTERMEDIATE MUNICIPAL ETF",
    "symbol": "TAFM"
  },
  {
    "name": "T. Rowe Price QM US Bond ETF",
    "symbol": "TAGG"
  },
  {
    "name": "Teucrium Agricultural Fund",
    "symbol": "TAGS"
  },
  {
    "name": "Cambria Tail Risk ETF",
    "symbol": "TAIL"
  },
  {
    "name": "Taitron Components",
    "symbol": "TAIT"
  },
  {
    "name": "Takeda Pharmaceutical Co Ltd",
    "symbol": "TAK"
  },
  {
    "name": "TAL Education Group",
    "symbol": "TAL"
  },
  {
    "name": "Talkspace Inc.",
    "symbol": "TALK"
  },
  {
    "name": "Talkspace Inc. Warrant",
    "symbol": "TALKW"
  },
  {
    "name": "Talos Energy, Inc.",
    "symbol": "TALO"
  },
  {
    "name": "Invesco Solar ETF",
    "symbol": "TAN"
  },
  {
    "name": "Tantech",
    "symbol": "TANH"
  },
  {
    "name": "TravelCenters of America LLC 8.25% Senior Notes due 2028",
    "symbol": "TANNI"
  },
  {
    "name": "TravelCenters of America LLC 8.00% Senior Notes due 2029",
    "symbol": "TANNL"
  },
  {
    "name": "TravelCenters of America LLC 8.00% Senior Notes due 2030",
    "symbol": "TANNZ"
  },
  {
    "name": "Taoping Inc",
    "symbol": "TAOP"
  },
  {
    "name": "Tao Synergies Inc.",
    "symbol": "TAOX"
  },
  {
    "name": "Molson Coors",
    "symbol": "TAP"
  },
  {
    "name": "Molson Coors",
    "symbol": "TAP.A"
  },
  {
    "name": "Innovator Equity Defined Protection ETF -2 Yr to April 2027",
    "symbol": "TAPR"
  },
  {
    "name": "ArTara Therapeutics, Inc.",
    "symbol": "TARA"
  },
  {
    "name": "Tradr 2X Long Innovation ETF",
    "symbol": "TARK"
  },
  {
    "name": "Taro Pharmaceutical",
    "symbol": "TARO"
  },
  {
    "name": "Tarsus Pharmaceuticals, Inc.",
    "symbol": "TARS"
  },
  {
    "name": "TaskUs Inc.",
    "symbol": "TASK"
  },
  {
    "name": "TAT Technologies Ltd",
    "symbol": "TATT"
  },
  {
    "name": "Tavia Acquisition Corp",
    "symbol": "TAVI"
  },
  {
    "name": "Tavia Acquisition Corp",
    "symbol": "TAVIR"
  },
  {
    "name": "TAVIA ACQUISITION CORP UNIT 1 ORD SH & 1 RT 1/10TH ORD SHS",
    "symbol": "TAVIU"
  },
  {
    "name": "Cambria Tax Aware ETF",
    "symbol": "TAX"
  },
  {
    "name": "T. Rowe Price Intermediate Municipal Income ETF",
    "symbol": "TAXE"
  },
  {
    "name": "American Century Diversified Municipal Bond ETF",
    "symbol": "TAXF"
  },
  {
    "name": "BONDBLOXX IRM MA TAX-AWARE ETF",
    "symbol": "TAXM"
  },
  {
    "name": "BondBloxx IR+M Tax-Aware Short Duration ETF",
    "symbol": "TAXX"
  },
  {
    "name": "Taylor Devices",
    "symbol": "TAYD"
  },
  {
    "name": "AT&T Inc.",
    "symbol": "TBB"
  },
  {
    "name": "BBB Foods Inc.",
    "symbol": "TBBB"
  },
  {
    "name": "The Bancorp",
    "symbol": "TBBK"
  },
  {
    "name": "AT&T Inc. 5.625% Global Notes due 2067",
    "symbol": "TBC"
  },
  {
    "name": "Turtle Beach",
    "symbol": "TBCH"
  },
  {
    "name": "ProShares Short 20+ Year Treasury",
    "symbol": "TBF"
  },
  {
    "name": "The Brinsmere Fund Conservative ETF",
    "symbol": "TBFC"
  },
  {
    "name": "The Brinsmere Fund Growth ETF",
    "symbol": "TBFG"
  },
  {
    "name": "TBG DIVIDEND FOCUS ETF",
    "symbol": "TBG"
  },
  {
    "name": "Brag House Holdings Inc.",
    "symbol": "TBH"
  },
  {
    "name": "TrueBlue",
    "symbol": "TBI"
  },
  {
    "name": "US Treasury 3 Month Bill ETF",
    "symbol": "TBIL"
  },
  {
    "name": "Innovator 20+ Year Treasury Bond 9 Buffer ETF - July",
    "symbol": "TBJL"
  },
  {
    "name": "Taboola Com Ltd",
    "symbol": "TBLA"
  },
  {
    "name": "Taboola Com Ltd Warrants",
    "symbol": "TBLAW"
  },
  {
    "name": "Thornburg Income Builder Opportunities Trust",
    "symbol": "TBLD"
  },
  {
    "name": "Invesco Short Term Treasury ETF",
    "symbol": "TBLL"
  },
  {
    "name": "Tortoise Global Water ESG Fund",
    "symbol": "TBLU"
  },
  {
    "name": "Trailblazer Merger Corp I",
    "symbol": "TBMC"
  },
  {
    "name": "Trailblazer Merger Corp I",
    "symbol": "TBMCR"
  },
  {
    "name": "Tamboran Resources Corp.",
    "symbol": "TBN"
  },
  {
    "name": "Theravance Biopharma",
    "symbol": "TBPH"
  },
  {
    "name": "TRUBRIDGE INC",
    "symbol": "TBRG"
  },
  {
    "name": "ProShares UltraShort 20+ Year Treasury",
    "symbol": "TBT"
  },
  {
    "name": "T Rowe Price Ultra Short-Term Bond ETF",
    "symbol": "TBUX"
  },
  {
    "name": "ProShares Short 7-10 Treasury",
    "symbol": "TBX"
  },
  {
    "name": "Token Cat Ltd",
    "symbol": "TC"
  },
  {
    "name": "T. Rowe Price Capital Appreciation Equity ETF",
    "symbol": "TCAF"
  },
  {
    "name": "T. Rowe Price Capital Appreciation Premium Income ETF",
    "symbol": "TCAL"
  },
  {
    "name": "Texas Capital Bancshares",
    "symbol": "TCBI"
  },
  {
    "name": "TEXAS CAP BANCSHARES INC",
    "symbol": "TCBIL"
  },
  {
    "name": "Texas Capital Bancshares, Inc.",
    "symbol": "TCBIO"
  },
  {
    "name": "Texas Capital Bancshares",
    "symbol": "TCBIP"
  },
  {
    "name": "TriCo Bancshares",
    "symbol": "TCBK"
  },
  {
    "name": "Texas Community Bancshares Inc",
    "symbol": "TCBS"
  },
  {
    "name": "Third Coast Bancshares, Inc.",
    "symbol": "TCBX"
  },
  {
    "name": "iShares MSCI China Multisector Tech ETF",
    "symbol": "TCHI"
  },
  {
    "name": "T. Rowe Price Blue Chip Growth ETF",
    "symbol": "TCHP"
  },
  {
    "name": "Transcontinental Realty Investors",
    "symbol": "TCI"
  },
  {
    "name": "Tactile Systems Technology",
    "symbol": "TCMD"
  },
  {
    "name": "Tricon Residential Inc",
    "symbol": "TCN"
  },
  {
    "name": "Trajectory Alpha Acquisition Corp. Warrant",
    "symbol": "TCOA.WS"
  },
  {
    "name": "Trip.com Group Limited",
    "symbol": "TCOM"
  },
  {
    "name": "Thrivent Core Plus Bond ETF",
    "symbol": "TCPB"
  },
  {
    "name": "BlackRock Tcp",
    "symbol": "TCPC"
  },
  {
    "name": "Alaunos Therapeutics",
    "symbol": "TCRT"
  },
  {
    "name": "Tscan Therapeutics, Inc.",
    "symbol": "TCRX"
  },
  {
    "name": "Towle Value ETF",
    "symbol": "TCV"
  },
  {
    "name": "Tucows",
    "symbol": "TCX"
  },
  {
    "name": "Toronto-Dominion Bank",
    "symbol": "TD"
  },
  {
    "name": "TRANSLATIONAL DEVELOPMENT ACQUISITION CORP",
    "symbol": "TDAC"
  },
  {
    "name": "Translational Development Acquisition Corp.",
    "symbol": "TDACU"
  },
  {
    "name": "TRANSLATIONAL DEVELOPMENT ACQUISITION CORP",
    "symbol": "TDACW"
  },
  {
    "name": "Teradata",
    "symbol": "TDC"
  },
  {
    "name": "FT Vest Emerging Markets Buffer ETF - December",
    "symbol": "TDEC"
  },
  {
    "name": "Templeton Dragon Fund Inc",
    "symbol": "TDF"
  },
  {
    "name": "TransDigm",
    "symbol": "TDG"
  },
  {
    "name": "TOUCHSTONE DYNAMIC INTERNATIONAL ETF",
    "symbol": "TDI"
  },
  {
    "name": "Dreamland Limited",
    "symbol": "TDIC"
  },
  {
    "name": "First Trust NASDAQ Technology Dividend Index Fund",
    "symbol": "TDIV"
  },
  {
    "name": "Teladoc Health Inc.",
    "symbol": "TDOC"
  },
  {
    "name": "Telephone and Data",
    "symbol": "TDS"
  },
  {
    "name": "Cabana Target Drawdown 7 ETF",
    "symbol": "TDSB"
  },
  {
    "name": "Cabana Target Drawdown 10 ETF",
    "symbol": "TDSC"
  },
  {
    "name": "FlexShares iBoxx 5 Year Target Duration TIPS Index Fund",
    "symbol": "TDTF"
  },
  {
    "name": "Trident Digital Tech",
    "symbol": "TDTH"
  },
  {
    "name": "FlexShares iBoxx 3 Year Target Duration TIPS Index Fund",
    "symbol": "TDTT"
  },
  {
    "name": "ThredUp Inc.",
    "symbol": "TDUP"
  },
  {
    "name": "ProShares S&P Technology Dividend Aristocrats ETF",
    "symbol": "TDV"
  },
  {
    "name": "T. Rowe Price Dividend Growth ETF",
    "symbol": "TDVG"
  },
  {
    "name": "FT Vest Technology Dividend Target Income ETF",
    "symbol": "TDVI"
  },
  {
    "name": "Tidewater",
    "symbol": "TDW"
  },
  {
    "name": "Teledyne",
    "symbol": "TDY"
  },
  {
    "name": "T1 ENERGY INC",
    "symbol": "TE"
  },
  {
    "name": "T1 ENERGY INC C/WTS 09/07/2026(TO PUR COM)",
    "symbol": "TE.WS"
  },
  {
    "name": "Teads Holding",
    "symbol": "TEAD"
  },
  {
    "name": "Tortoise Essential Assets Income Term Fund",
    "symbol": "TEAF"
  },
  {
    "name": "Atlassian Corporation PLC",
    "symbol": "TEAM"
  },
  {
    "name": "Harbor Transformative Technologies ETF",
    "symbol": "TEC"
  },
  {
    "name": "iShares U.S. Tech Breakthrough Multisector ETF",
    "symbol": "TECB"
  },
  {
    "name": "Bio-Techne",
    "symbol": "TECH"
  },
  {
    "name": "Teck Resources Ltd",
    "symbol": "TECK"
  },
  {
    "name": "Direxion Daily Technology Bull 3X Shares",
    "symbol": "TECL"
  },
  {
    "name": "Direxion Daily Technology Bear 3X Shares",
    "symbol": "TECS"
  },
  {
    "name": "Tectonic Financial, Inc.",
    "symbol": "TECTP"
  },
  {
    "name": "Tectonic Therapeutic, Inc.",
    "symbol": "TECX"
  },
  {
    "name": "Telefonica SA",
    "symbol": "TEF"
  },
  {
    "name": "Templeton Emerging Markets Income Fund",
    "symbol": "TEI"
  },
  {
    "name": "iShares Technology Opportunities Active ETF",
    "symbol": "TEK"
  },
  {
    "name": "SPDR Galaxy Transformative Tech Accelerators ETF",
    "symbol": "TEKX"
  },
  {
    "name": "Lazard Next Gen Technologies ETF",
    "symbol": "TEKY"
  },
  {
    "name": "TE Connectivity",
    "symbol": "TEL"
  },
  {
    "name": "TELA Bio, Inc.",
    "symbol": "TELA"
  },
  {
    "name": "Telomir Pharmaceuticals",
    "symbol": "TELO"
  },
  {
    "name": "Tempus AI",
    "symbol": "TEM"
  },
  {
    "name": "JPMorgan Climate Change Solutions ETF",
    "symbol": "TEMP"
  },
  {
    "name": "Tradr 2X Long TEM Daily ETF",
    "symbol": "TEMT"
  },
  {
    "name": "Touchstone Sands Capital Emerging Markets Ex-China Growth ETF",
    "symbol": "TEMX"
  },
  {
    "name": "Tsakos Energy Navigation",
    "symbol": "TEN"
  },
  {
    "name": "Tenable Holdings Inc.",
    "symbol": "TENB"
  },
  {
    "name": "Tenax Therapeutics",
    "symbol": "TENX"
  },
  {
    "name": "Telecom Argentina SA",
    "symbol": "TEO"
  },
  {
    "name": "T. Rowe Price Equity Income ETF",
    "symbol": "TEQI"
  },
  {
    "name": "Teradyne",
    "symbol": "TER"
  },
  {
    "name": "Terns Pharmaceuticals, Inc.",
    "symbol": "TERN"
  },
  {
    "name": "Simplify Volt TSLA Revolution ETF",
    "symbol": "TESL"
  },
  {
    "name": "Teva Pharmaceutical",
    "symbol": "TEVA"
  },
  {
    "name": "Terex",
    "symbol": "TEX"
  },
  {
    "name": "Ishares Texas Equity ETF",
    "symbol": "TEXN"
  },
  {
    "name": "Truist Financial Corp",
    "symbol": "TFC"
  },
  {
    "name": "TFF Pharmaceuticals",
    "symbol": "TFFP"
  },
  {
    "name": "Fortegra Group",
    "symbol": "TFG"
  },
  {
    "name": "SPDR Nuveen ICE Municipal Bond ETF",
    "symbol": "TFI"
  },
  {
    "name": "TFI International Inc",
    "symbol": "TFII"
  },
  {
    "name": "Triumph Financial, Inc.",
    "symbol": "TFIN"
  },
  {
    "name": "TRIUMPH FINANCIAL INC",
    "symbol": "TFINP"
  },
  {
    "name": "Innovator 20+ Year Treasury Bond 5 Floor ETF - July",
    "symbol": "TFJL"
  },
  {
    "name": "iShares Treasury Floating Rate Bond ETF",
    "symbol": "TFLO"
  },
  {
    "name": "T. ROWE PRICE FLOATING RATE ETF",
    "symbol": "TFLR"
  },
  {
    "name": "T Rowe Price Financials ETF",
    "symbol": "TFNS"
  },
  {
    "name": "Triple Flag Precious Metals",
    "symbol": "TFPM"
  },
  {
    "name": "BLUEPRINT CHESAPEAKE MULTI-ASSET TREND ETF",
    "symbol": "TFPN"
  },
  {
    "name": "Terra Income Fund 6 Inc",
    "symbol": "TFSA"
  },
  {
    "name": "TFS Financial Corp",
    "symbol": "TFSL"
  },
  {
    "name": "Teleflex",
    "symbol": "TFX"
  },
  {
    "name": "Tredegar",
    "symbol": "TG"
  },
  {
    "name": "Target Global Acquisition I Equity Warrant Exp 9th Mar 2026 Warrant",
    "symbol": "TGAAW"
  },
  {
    "name": "Transphorm, Inc.",
    "symbol": "TGAN"
  },
  {
    "name": "Taseko Mines",
    "symbol": "TGB"
  },
  {
    "name": "Generation Essentials Group/The",
    "symbol": "TGE"
  },
  {
    "name": "GENERATION ESSENTIALS GROUP WT EXP (TO PUR COM)",
    "symbol": "TGE.WS"
  },
  {
    "name": "Tecogen Inc",
    "symbol": "TGEN"
  },
  {
    "name": "The Growhub Limited",
    "symbol": "TGHL"
  },
  {
    "name": "Treasure Global Inc.",
    "symbol": "TGL"
  },
  {
    "name": "T Rowe Price Global Equity ETF",
    "symbol": "TGLB"
  },
  {
    "name": "LAFFER|TENGLER Equity Income ETF",
    "symbol": "TGLR"
  },
  {
    "name": "Tecnoglass",
    "symbol": "TGLS"
  },
  {
    "name": "Tegna",
    "symbol": "TGNA"
  },
  {
    "name": "T. Rowe Price Growth ETF",
    "symbol": "TGRT"
  },
  {
    "name": "T. Rowe Price Growth Stock ETF",
    "symbol": "TGRW"
  },
  {
    "name": "Transportadora de Gas del Sur SA",
    "symbol": "TGS"
  },
  {
    "name": "Target",
    "symbol": "TGT"
  },
  {
    "name": "TG Therapeutics",
    "symbol": "TGTX"
  },
  {
    "name": "TG Venture Acquisition Corp.",
    "symbol": "TGVC"
  },
  {
    "name": "TG Venture Acquisition Corp.",
    "symbol": "TGVCU"
  },
  {
    "name": "TG Venture Acquisition Corp. Warrant",
    "symbol": "TGVCW"
  },
  {
    "name": "Target Hospitality Corp.",
    "symbol": "TH"
  },
  {
    "name": "Tharimmune Inc.",
    "symbol": "THAR"
  },
  {
    "name": "Tenet Healthcare",
    "symbol": "THC"
  },
  {
    "name": "TH International Ltd",
    "symbol": "THCH"
  },
  {
    "name": "iShares MSCI Thailand ETF",
    "symbol": "THD"
  },
  {
    "name": "T. Rowe Price Hedged Equity ETF",
    "symbol": "THEQ"
  },
  {
    "name": "First",
    "symbol": "THFF"
  },
  {
    "name": "Hanover Insurance",
    "symbol": "THG"
  },
  {
    "name": "TRYHARD HOLDINGS LIMITED",
    "symbol": "THH"
  },
  {
    "name": "THOR Index Rotation ETF",
    "symbol": "THIR"
  },
  {
    "name": "THOR Equal Weight Low Volatility ETF",
    "symbol": "THLV"
  },
  {
    "name": "International Tower Hill Mines",
    "symbol": "THM"
  },
  {
    "name": "Lazard Equity Megatrends ETF",
    "symbol": "THMZ"
  },
  {
    "name": "ROBO Global Artificial Intelligence ETF",
    "symbol": "THNQ"
  },
  {
    "name": "AMPLIFY WEIGHT LOSS DRUG & TREATMENT ETF",
    "symbol": "THNR"
  },
  {
    "name": "Thor Industries Inc",
    "symbol": "THO"
  },
  {
    "name": "Tekla Healthcare Opportunities Fund",
    "symbol": "THQ"
  },
  {
    "name": "Thermon",
    "symbol": "THR"
  },
  {
    "name": "Third Harmonic Bio, Inc.",
    "symbol": "THRD"
  },
  {
    "name": "Gentherm",
    "symbol": "THRM"
  },
  {
    "name": "iShares U.S. Thematic Rotation Active ETF",
    "symbol": "THRO"
  },
  {
    "name": "Thryv Holdings Inc",
    "symbol": "THRY"
  },
  {
    "name": "Treehouse",
    "symbol": "THS"
  },
  {
    "name": "SOFI ENHANCED YIELD ETF",
    "symbol": "THTA"
  },
  {
    "name": "Theratechnologies Inc.",
    "symbol": "THTX"
  },
  {
    "name": "Tekla World Healthcare Fund",
    "symbol": "THW"
  },
  {
    "name": "Target Hospitality Equity Warrants Exp 15 March 2024",
    "symbol": "THWWW"
  },
  {
    "name": "Toews Agility Shares Dynamic Tactical Income ETF",
    "symbol": "THY"
  },
  {
    "name": "T. ROWE PRICE U.S. HIGH YIELD ETF",
    "symbol": "THYF"
  },
  {
    "name": "Acuren Corp.",
    "symbol": "TIC"
  },
  {
    "name": "T Rowe Price International Equity Research ETF",
    "symbol": "TIER"
  },
  {
    "name": "Millicom International Cellular S.A.",
    "symbol": "TIGO"
  },
  {
    "name": "Tiger Brokers",
    "symbol": "TIGR"
  },
  {
    "name": "AAM Todd International Intrinsic Value ETF",
    "symbol": "TIIV"
  },
  {
    "name": "Instil Bio, Inc.",
    "symbol": "TIL"
  },
  {
    "name": "Interface",
    "symbol": "TILE"
  },
  {
    "name": "Teucrium Agricultural Strategy No K-1 ETF",
    "symbol": "TILL"
  },
  {
    "name": "FlexShares Morningstar US Market Factor Tilt Index Fund",
    "symbol": "TILT"
  },
  {
    "name": "TIM",
    "symbol": "TIMB"
  },
  {
    "name": "Clockwise Core Equity & Innovation ETF",
    "symbol": "TIME"
  },
  {
    "name": "ProShares Smart Materials ETF",
    "symbol": "TINT"
  },
  {
    "name": "ProShares Nanotechnology ETF",
    "symbol": "TINY"
  },
  {
    "name": "iShares TIPS Bond ETF",
    "symbol": "TIP"
  },
  {
    "name": "Tiptree",
    "symbol": "TIPT"
  },
  {
    "name": "SPDR Bloomberg 1-10 Year TIPS ETF",
    "symbol": "TIPX"
  },
  {
    "name": "PIMCO Broad U.S. TIPS Index Exchange-Traded Fund",
    "symbol": "TIPZ"
  },
  {
    "name": "TIAN RUIXIANG HOLDINGS LTD",
    "symbol": "TIRX"
  },
  {
    "name": "Team",
    "symbol": "TISI"
  },
  {
    "name": "Titan Machinery",
    "symbol": "TITN"
  },
  {
    "name": "Tivic Health Systems, Inc.",
    "symbol": "TIVC"
  },
  {
    "name": "TELUS International (Cda) Inc.",
    "symbol": "TIXT"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 2 Yr to January 2027",
    "symbol": "TJAN"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 2 Yr to July 2025",
    "symbol": "TJUL"
  },
  {
    "name": "FT Vest Emerging Markets Buffer ETF - June",
    "symbol": "TJUN"
  },
  {
    "name": "TJX Companies",
    "symbol": "TJX"
  },
  {
    "name": "Teekay",
    "symbol": "TK"
  },
  {
    "name": "Turkcell Iletisim Hizmetleri AS",
    "symbol": "TKC"
  },
  {
    "name": "Tokyo Lifestyle Co., Ltd",
    "symbol": "TKLF"
  },
  {
    "name": "Alpha Teknova, Inc.",
    "symbol": "TKNO"
  },
  {
    "name": "TKO Group Holdings",
    "symbol": "TKO"
  },
  {
    "name": "Timken",
    "symbol": "TKR"
  },
  {
    "name": "Touchstone International Equity ETF",
    "symbol": "TLCI"
  },
  {
    "name": "TANDY LEATHER FACTORY INC",
    "symbol": "TLF"
  },
  {
    "name": "iShares 10-20 Year Treasury Bond ETF",
    "symbol": "TLH"
  },
  {
    "name": "Ten League",
    "symbol": "TLIH"
  },
  {
    "name": "PT Telekomunikasi Indonesia (Persero) Tbk",
    "symbol": "TLK"
  },
  {
    "name": "Talen",
    "symbol": "TLN"
  },
  {
    "name": "Talend SA",
    "symbol": "TLND"
  },
  {
    "name": "Talphera Inc.",
    "symbol": "TLPH"
  },
  {
    "name": "Tilray Inc.",
    "symbol": "TLRY"
  },
  {
    "name": "Telos Corporation",
    "symbol": "TLS"
  },
  {
    "name": "Tiziana Life Sciences PLC",
    "symbol": "TLSA"
  },
  {
    "name": "TriSalus Life Sciences Inc.",
    "symbol": "TLSI"
  },
  {
    "name": "TriSalus Life Sciences Inc.",
    "symbol": "TLSIW"
  },
  {
    "name": "iShares 20+ Year Treasury Bond ETF",
    "symbol": "TLT"
  },
  {
    "name": "FlexShares Morningstar Developed Markets ex-US Factor Tilt Index Fund",
    "symbol": "TLTD"
  },
  {
    "name": "FlexShares Morningstar Emerging Markets Factor Tilt Index Fund",
    "symbol": "TLTE"
  },
  {
    "name": "NEOS Enhanced Income 20+ Year Treasury Bond ETF",
    "symbol": "TLTI"
  },
  {
    "name": "Tradr 2X Long TLT Monthly ETF",
    "symbol": "TLTM"
  },
  {
    "name": "Amplify Bloomberg U.S. Treasury 12% Premium Income ETF",
    "symbol": "TLTP"
  },
  {
    "name": "Tradr 1.75X Long TLT Quarterly ETF",
    "symbol": "TLTQ"
  },
  {
    "name": "iShares 20+ Year Treasury Bond Buywrite Strategy ETF",
    "symbol": "TLTW"
  },
  {
    "name": "Global X Treasury Bond Enhanced Income ETF",
    "symbol": "TLTX"
  },
  {
    "name": "Telix Pharmaceuticals Ltd. (Uplisting)",
    "symbol": "TLX"
  },
  {
    "name": "Tilly's",
    "symbol": "TLYS"
  },
  {
    "name": "Toyota",
    "symbol": "TM"
  },
  {
    "name": "FT VEST EMERGING MARKETS BUFFER ETF - MARCH",
    "symbol": "TMAR"
  },
  {
    "name": "Main Thematic Innovation ETF",
    "symbol": "TMAT"
  },
  {
    "name": "Thornburg Multi Sector Bond ETF",
    "symbol": "TMB"
  },
  {
    "name": "The Metals Company",
    "symbol": "TMC"
  },
  {
    "name": "Treace Medical Concepts, Inc.",
    "symbol": "TMCI"
  },
  {
    "name": "The Metals Company Warrant",
    "symbol": "TMCWW"
  },
  {
    "name": "TMD Energy Limited",
    "symbol": "TMDE"
  },
  {
    "name": "ProShares Russell US Dividend Growers ETF",
    "symbol": "TMDV"
  },
  {
    "name": "TransMedics Group, Inc.",
    "symbol": "TMDX"
  },
  {
    "name": "Tencent Music",
    "symbol": "TME"
  },
  {
    "name": "T. Rowe Price Health Care ETF",
    "symbol": "TMED"
  },
  {
    "name": "Ishares Transition-Enabling Metals Etf",
    "symbol": "TMET"
  },
  {
    "name": "Direxion Daily 20+ Year Treasury Bull 3x Shares",
    "symbol": "TMF"
  },
  {
    "name": "Motley Fool 100 Index ETF",
    "symbol": "TMFC"
  },
  {
    "name": "MOTLEY FOOL CAPITAL EFFICIENCY 100 INDEX ETF",
    "symbol": "TMFE"
  },
  {
    "name": "Motley Fool Global Opportunities ETF",
    "symbol": "TMFG"
  },
  {
    "name": "Motley Fool Mid-Cap Growth ETF",
    "symbol": "TMFM"
  },
  {
    "name": "Motley Fool Small-Cap Growth ETF",
    "symbol": "TMFS"
  },
  {
    "name": "MOTLEY FOOL NEXT INDEX ETF",
    "symbol": "TMFX"
  },
  {
    "name": "Toyota Motor Corporation ADRhedged",
    "symbol": "TMH"
  },
  {
    "name": "Taylor Morrison Home",
    "symbol": "TMHC"
  },
  {
    "name": "Thermo Fisher Scientific",
    "symbol": "TMO"
  },
  {
    "name": "Tompkins",
    "symbol": "TMP"
  },
  {
    "name": "Trilogy Metals",
    "symbol": "TMQ"
  },
  {
    "name": "T. Rowe Price Small-Mid Cap ETF",
    "symbol": "TMSL"
  },
  {
    "name": "TMT ACQUISITION CORP COM USD0.0001 (S/R) 27/03/2028",
    "symbol": "TMTCR"
  },
  {
    "name": "T-Mobile US",
    "symbol": "TMUS"
  },
  {
    "name": "Direxion Daily 20+ Year Treasury Bear 3x Shares",
    "symbol": "TMV"
  },
  {
    "name": "Direxion Daily Small Cap Bull 3x Shares",
    "symbol": "TNA"
  },
  {
    "name": "Tennant",
    "symbol": "TNC"
  },
  {
    "name": "Tandem Diabetes Care",
    "symbol": "TNDM"
  },
  {
    "name": "Trinet",
    "symbol": "TNET"
  },
  {
    "name": "TNF Pharmaceuticals, Inc.",
    "symbol": "TNFA"
  },
  {
    "name": "Tangoe",
    "symbol": "TNGO"
  },
  {
    "name": "Tango Therapeutics Inc.",
    "symbol": "TNGX"
  },
  {
    "name": "Tortoise Energy Fund",
    "symbol": "TNGY"
  },
  {
    "name": "Teekay Tankers",
    "symbol": "TNK"
  },
  {
    "name": "Travel Plus Leisure Co.",
    "symbol": "TNL"
  },
  {
    "name": "TNL Mediagene",
    "symbol": "TNMG"
  },
  {
    "name": "Tenon Medical, Inc.",
    "symbol": "TNON"
  },
  {
    "name": "TENON MEDICAL INC",
    "symbol": "TNONW"
  },
  {
    "name": "Tonix Pharmaceuticals",
    "symbol": "TNXP"
  },
  {
    "name": "Tenaya Therapeutics Inc",
    "symbol": "TNYA"
  },
  {
    "name": "Twin Oak Short Horizon Absolute Return ETF",
    "symbol": "TOAK"
  },
  {
    "name": "Tremblant Global ETF",
    "symbol": "TOGA"
  },
  {
    "name": "The Oncology Institute",
    "symbol": "TOI"
  },
  {
    "name": "THE ONCOLOGY INSTITUTE INC C/WTS (TO PUR COM)",
    "symbol": "TOIIW"
  },
  {
    "name": "iShares MSCI Kokusai ETF",
    "symbol": "TOK"
  },
  {
    "name": "Cambria Cannabis ETF",
    "symbol": "TOKE"
  },
  {
    "name": "Toll Brothers",
    "symbol": "TOL"
  },
  {
    "name": "Tema Durable Quality ETF",
    "symbol": "TOLL"
  },
  {
    "name": "DJ Brookfield Global Infrastructure ETF",
    "symbol": "TOLZ"
  },
  {
    "name": "TOMI Environmental Solutions, Inc.",
    "symbol": "TOMZ"
  },
  {
    "name": "KARTOON STUDIOS INC",
    "symbol": "TOON"
  },
  {
    "name": "Zhong Yang Financial Group Ltd",
    "symbol": "TOP"
  },
  {
    "name": "iShares S&P 500 3% Capped ETF",
    "symbol": "TOPC"
  },
  {
    "name": "Toppoint Holdings Inc.",
    "symbol": "TOPP"
  },
  {
    "name": "TOP Ships",
    "symbol": "TOPS"
  },
  {
    "name": "iShares Top 20 U.S. Stocks ETF",
    "symbol": "TOPT"
  },
  {
    "name": "Toro Corp",
    "symbol": "TORO"
  },
  {
    "name": "Toro Corp",
    "symbol": "TOROV"
  },
  {
    "name": "Toast, Inc.",
    "symbol": "TOST"
  },
  {
    "name": "SPDR DoubleLine Total Return Tactical ETF",
    "symbol": "TOTL"
  },
  {
    "name": "T. Rowe Price Total Return ETF",
    "symbol": "TOTR"
  },
  {
    "name": "Tuniu",
    "symbol": "TOUR"
  },
  {
    "name": "T. Rowe Price International Equity ETF",
    "symbol": "TOUS"
  },
  {
    "name": "JLens 500 Jewish Advocacy US ETF",
    "symbol": "TOV"
  },
  {
    "name": "Theriva Biologics",
    "symbol": "TOVX"
  },
  {
    "name": "Towne Bank",
    "symbol": "TOWN"
  },
  {
    "name": "TOYO CO LTD",
    "symbol": "TOYO"
  },
  {
    "name": "Turning Point",
    "symbol": "TPB"
  },
  {
    "name": "Tutor Perini",
    "symbol": "TPC"
  },
  {
    "name": "Techprecision Corp.",
    "symbol": "TPCS"
  },
  {
    "name": "Trio Petroleum Corp.",
    "symbol": "TPET"
  },
  {
    "name": "TPG, Inc.",
    "symbol": "TPG"
  },
  {
    "name": "Accel Entertainment Inc. Warrants 2022/08/18 11.5C",
    "symbol": "TPGH.WS"
  },
  {
    "name": "TPG OPERATING GROUP II LP 6.95% BDS 15/03/64 USD25",
    "symbol": "TPGXL"
  },
  {
    "name": "TRI Pointe",
    "symbol": "TPH"
  },
  {
    "name": "Timothy Plan High Dividend Stock ETF",
    "symbol": "TPHD"
  },
  {
    "name": "Timothy Plan High Dividend Stock Enhanced ETF",
    "symbol": "TPHE"
  },
  {
    "name": "TPI Composites",
    "symbol": "TPIC"
  },
  {
    "name": "Timothy Plan International ETF",
    "symbol": "TPIF"
  },
  {
    "name": "Texas Pacific Land",
    "symbol": "TPL"
  },
  {
    "name": "Timothy Plan US Large/Mid Cap Core ETF",
    "symbol": "TPLC"
  },
  {
    "name": "Timothy Plan US Large/Mid Cap Core Enhanced ETF",
    "symbol": "TPLE"
  },
  {
    "name": "Thornburg Core Plus Bond ETF",
    "symbol": "TPLS"
  },
  {
    "name": "Direxion Daily Transportation Bull 3X Shares",
    "symbol": "TPOR"
  },
  {
    "name": "Tapestry Inc.",
    "symbol": "TPR"
  },
  {
    "name": "Timothy Plan US Small Cap Core ETF",
    "symbol": "TPSC"
  },
  {
    "name": "Tempest Therapeutics Inc.",
    "symbol": "TPST"
  },
  {
    "name": "Terra Property Trust, Inc",
    "symbol": "TPTA"
  },
  {
    "name": "TriplePoint Venture Growth BDC",
    "symbol": "TPVG"
  },
  {
    "name": "Tortoise North American Pipeline Fund",
    "symbol": "TPYP"
  },
  {
    "name": "Tortoise Essential Energy Fund",
    "symbol": "TPZ"
  },
  {
    "name": "ProShares UltraPro QQQ",
    "symbol": "TQQQ"
  },
  {
    "name": "GraniteShares YieldBOOST QQQ ETF",
    "symbol": "TQQY"
  },
  {
    "name": "Tootsie Roll",
    "symbol": "TR"
  },
  {
    "name": "ReposiTrak",
    "symbol": "TRAK"
  },
  {
    "name": "TRAWS PHARMA",
    "symbol": "TRAW"
  },
  {
    "name": "Tejon Ranch",
    "symbol": "TRC"
  },
  {
    "name": "Entrada Therapeutics, Inc.",
    "symbol": "TRDA"
  },
  {
    "name": "Trecora Resources",
    "symbol": "TREC"
  },
  {
    "name": "LendingTree",
    "symbol": "TREE"
  },
  {
    "name": "DEFIANCE TREASURY ALTERNATIVE YIELD ETF",
    "symbol": "TRES"
  },
  {
    "name": "Trex",
    "symbol": "TREX"
  },
  {
    "name": "PACER DATA AND DIGITAL REVOLUTION ETF",
    "symbol": "TRFK"
  },
  {
    "name": "AAM Transformers ETF",
    "symbol": "TRFM"
  },
  {
    "name": "Targa Resources",
    "symbol": "TRGP"
  },
  {
    "name": "Thomson Reuters",
    "symbol": "TRI"
  },
  {
    "name": "Trinity Biotech PLC",
    "symbol": "TRIB"
  },
  {
    "name": "Trinity Capital Inc.",
    "symbol": "TRIN"
  },
  {
    "name": "TRINITY CAPITAL INC7.875% NTS 30/09/2029",
    "symbol": "TRINI"
  },
  {
    "name": "TRINITY CAPITAL INC 7.00% NOTES DUE 16/01/2025",
    "symbol": "TRINL"
  },
  {
    "name": "TRINITY CAPITAL INC 7.875% NOTES DUE 2029",
    "symbol": "TRINZ"
  },
  {
    "name": "MC TRIO EQUITY BUFFERED ETF",
    "symbol": "TRIO"
  },
  {
    "name": "TripAdvisor",
    "symbol": "TRIP"
  },
  {
    "name": "Trimble Navigation",
    "symbol": "TRMB"
  },
  {
    "name": "Torm PLC",
    "symbol": "TRMD"
  },
  {
    "name": "Trustmark",
    "symbol": "TRMK"
  },
  {
    "name": "Tourmaline Bio",
    "symbol": "TRML"
  },
  {
    "name": "Trinity",
    "symbol": "TRN"
  },
  {
    "name": "Pacer Trendpilot Fund of Funds ETF",
    "symbol": "TRND"
  },
  {
    "name": "Terreno",
    "symbol": "TRNO"
  },
  {
    "name": "Interactive Strength",
    "symbol": "TRNR"
  },
  {
    "name": "Transcat",
    "symbol": "TRNS"
  },
  {
    "name": "Tron Inc.",
    "symbol": "TRON"
  },
  {
    "name": "Corner Growth Acquisition Corp. 2",
    "symbol": "TRONU"
  },
  {
    "name": "Corner Growth Acquisition 2 Equity Warrants Exp 9th April 2026",
    "symbol": "TRONW"
  },
  {
    "name": "TROOPS Inc",
    "symbol": "TROO"
  },
  {
    "name": "T. Rowe Price",
    "symbol": "TROW"
  },
  {
    "name": "Tronox",
    "symbol": "TROX"
  },
  {
    "name": "TC Energy",
    "symbol": "TRP"
  },
  {
    "name": "Hartford AAA CLO ETF",
    "symbol": "TRPA"
  },
  {
    "name": "TriMas",
    "symbol": "TRS"
  },
  {
    "name": "Tungray Technologies Inc",
    "symbol": "TRSG"
  },
  {
    "name": "Trustco Bank Corp N Y",
    "symbol": "TRST"
  },
  {
    "name": "Xtrackers US 0-1 Year Treasury ETF",
    "symbol": "TRSY"
  },
  {
    "name": "Trio-Tech",
    "symbol": "TRT"
  },
  {
    "name": "TortoiseEcofin Acquisition Corp. III Warrant",
    "symbol": "TRTL.WS"
  },
  {
    "name": "TRITON INTL LTD 7.625 % SER F CUM RED PERP PFD SHS",
    "symbol": "TRTN.PRF"
  },
  {
    "name": "TPG Re Finance Trust Inc.",
    "symbol": "TRTX"
  },
  {
    "name": "Cambria Trinity ETF",
    "symbol": "TRTY"
  },
  {
    "name": "TransUnion",
    "symbol": "TRU"
  },
  {
    "name": "TrueCar",
    "symbol": "TRUE"
  },
  {
    "name": "TRUGOLF INC",
    "symbol": "TRUG"
  },
  {
    "name": "Trupanion",
    "symbol": "TRUP"
  },
  {
    "name": "Travelers",
    "symbol": "TRV"
  },
  {
    "name": "Trivago",
    "symbol": "TRVG"
  },
  {
    "name": "Trevi Therapeutics, Inc.",
    "symbol": "TRVI"
  },
  {
    "name": "TRX Gold",
    "symbol": "TRX"
  },
  {
    "name": "Tenaris SA",
    "symbol": "TS"
  },
  {
    "name": "TELESAT CORP",
    "symbol": "TSAT"
  },
  {
    "name": "Timberland",
    "symbol": "TSBK"
  },
  {
    "name": "Turnstone Biologics Corp.",
    "symbol": "TSBX"
  },
  {
    "name": "Tractor Supply",
    "symbol": "TSCO"
  },
  {
    "name": "GraniteShares 2x Short TSLA Daily ETF",
    "symbol": "TSDD"
  },
  {
    "name": "Trinseo SA",
    "symbol": "TSE"
  },
  {
    "name": "Touchstone Securitized Income ETF",
    "symbol": "TSEC"
  },
  {
    "name": "Touchstone Sands Capital Select Growth ETF",
    "symbol": "TSEL"
  },
  {
    "name": "Tower Semiconductor",
    "symbol": "TSEM"
  },
  {
    "name": "FT Vest Emerging Market Buffer ETF - September",
    "symbol": "TSEP"
  },
  {
    "name": "Taysha Gene Therapies, Inc.",
    "symbol": "TSHA"
  },
  {
    "name": "TCW Strategic Income",
    "symbol": "TSI"
  },
  {
    "name": "TS Innovation Acquisitions Corp.",
    "symbol": "TSIAU"
  },
  {
    "name": "REX TSLA Growth & Income ETF",
    "symbol": "TSII"
  },
  {
    "name": "GraniteShares 1.25X Long TSLA Daily ETF",
    "symbol": "TSL"
  },
  {
    "name": "Tesla Motors",
    "symbol": "TSLA"
  },
  {
    "name": "Leverage Shares 2x Long TSLA Daily ETF",
    "symbol": "TSLG"
  },
  {
    "name": "Direxion Daily TSLA Bull 2X Shares",
    "symbol": "TSLL"
  },
  {
    "name": "Kurv Yield Premium Strategy Tesla (TSLA) ETF",
    "symbol": "TSLP"
  },
  {
    "name": "Tradr 2X Short TSLA Daily ETF",
    "symbol": "TSLQ"
  },
  {
    "name": "GraniteShares 2x Long TSLA Daily ETF",
    "symbol": "TSLR"
  },
  {
    "name": "Direxion Daily TSLA Bear 1X Shares",
    "symbol": "TSLS"
  },
  {
    "name": "T-REX 2X LONG TESLA DAILY TARGET ETF",
    "symbol": "TSLT"
  },
  {
    "name": "Roundhill TSLA WeeklyPay ETF",
    "symbol": "TSLW"
  },
  {
    "name": "TPG Specialty Lending",
    "symbol": "TSLX"
  },
  {
    "name": "YIELDMAX TSLA OPTION INCOME STRATEGY ETF",
    "symbol": "TSLY"
  },
  {
    "name": "T-REX 2X INVERSE TESLA DAILY TARGET ETF",
    "symbol": "TSLZ"
  },
  {
    "name": "Taiwan Semiconductor Manufacturing",
    "symbol": "TSM"
  },
  {
    "name": "Thrivent Small-Mid Cap Equity ETF",
    "symbol": "TSME"
  },
  {
    "name": "Leverage Shares 2X Long TSM Daily ETF",
    "symbol": "TSMG"
  },
  {
    "name": "GraniteShares 2x Long TSM Daily ETF",
    "symbol": "TSMU"
  },
  {
    "name": "Direxion Daily TSM Bull 2X Shares",
    "symbol": "TSMX"
  },
  {
    "name": "YIELDMAX TSM OPTION INCOME STRATEGY ETF",
    "symbol": "TSMY"
  },
  {
    "name": "Direxion Daily TSM Bear 1X Shares",
    "symbol": "TSMZ"
  },
  {
    "name": "Tyson",
    "symbol": "TSN"
  },
  {
    "name": "T. Rowe Price U.S. Equity Research ETF",
    "symbol": "TSPA"
  },
  {
    "name": "Twin Oak Active Opportunities ETF",
    "symbol": "TSPX"
  },
  {
    "name": "TappAlpha SPY Growth & Daily Income ETF",
    "symbol": "TSPY"
  },
  {
    "name": "Townsquare Media",
    "symbol": "TSQ"
  },
  {
    "name": "TSR Inc",
    "symbol": "TSRI"
  },
  {
    "name": "TSS, Inc.",
    "symbol": "TSSI"
  },
  {
    "name": "Roundhill TSLA Weeklypay ETF",
    "symbol": "TSW"
  },
  {
    "name": "GraniteShares YieldBOOST TSLA ETF",
    "symbol": "TSYY"
  },
  {
    "name": "Trane Technologies PLC",
    "symbol": "TT"
  },
  {
    "name": "Titan America",
    "symbol": "TTAM"
  },
  {
    "name": "ServiceTitan",
    "symbol": "TTAN"
  },
  {
    "name": "Toro",
    "symbol": "TTC"
  },
  {
    "name": "Trade Desk Inc.",
    "symbol": "TTD"
  },
  {
    "name": "Total SA",
    "symbol": "TTE"
  },
  {
    "name": "TTEC Holdings",
    "symbol": "TTEC"
  },
  {
    "name": "Tetra Tech",
    "symbol": "TTEK"
  },
  {
    "name": "T. Rowe Price Technology ETF",
    "symbol": "TTEQ"
  },
  {
    "name": "TechTarget",
    "symbol": "TTGT"
  },
  {
    "name": "Tetra",
    "symbol": "TTI"
  },
  {
    "name": "TTM Technologies Inc",
    "symbol": "TTMI"
  },
  {
    "name": "Titan Pharmaceuticals",
    "symbol": "TTNP"
  },
  {
    "name": "Tile Shop",
    "symbol": "TTSH"
  },
  {
    "name": "ProShares UltraPro Short 20+ Year Treasury",
    "symbol": "TTT"
  },
  {
    "name": "Take-Two",
    "symbol": "TTWO"
  },
  {
    "name": "Telus Corp",
    "symbol": "TU"
  },
  {
    "name": "SIMPLIFY SHORT TERM TREASURY FUTURES STRATEGY ETF",
    "symbol": "TUA"
  },
  {
    "name": "TubeMogul",
    "symbol": "TUBE"
  },
  {
    "name": "STF Tactical Growth ETF",
    "symbol": "TUG"
  },
  {
    "name": "TradeUP Global Corp. Warrant 2027/12/31 11.5C",
    "symbol": "TUGCW"
  },
  {
    "name": "STF Tactical Growth & Income ETF",
    "symbol": "TUGN"
  },
  {
    "name": "iShares MSCI Turkey ETF",
    "symbol": "TUR"
  },
  {
    "name": "Turbo Energy SA",
    "symbol": "TURB"
  },
  {
    "name": "T Rowe Price Natural Resources Equity ETF",
    "symbol": "TURF"
  },
  {
    "name": "180 Degree Capital Corp.",
    "symbol": "TURN"
  },
  {
    "name": "Thrivent Ultra Short Bond ETF",
    "symbol": "TUSB"
  },
  {
    "name": "Touchstone Ultra Short Income ETF",
    "symbol": "TUSI"
  },
  {
    "name": "Mammoth Energy Services Inc.",
    "symbol": "TUSK"
  },
  {
    "name": "Tuya Inc.",
    "symbol": "TUYA"
  },
  {
    "name": "Grupo Televisa SAB",
    "symbol": "TV"
  },
  {
    "name": "Texas Ventures Acquisition III Corp",
    "symbol": "TVA"
  },
  {
    "name": "Texas Ventures Acquisition III Corp",
    "symbol": "TVACU"
  },
  {
    "name": "TEXAS VENTURES ACQUISITION III CORP C/WTS 23/04/2030 (TO PUR COM)",
    "symbol": "TVACW"
  },
  {
    "name": "THAYER VENTURES ACQUISITION CORPORATION II",
    "symbol": "TVAI"
  },
  {
    "name": "Thayer Ventures Acquisition Corp II",
    "symbol": "TVAIR"
  },
  {
    "name": "THAYER VENTURES ACQUISITION CO",
    "symbol": "TVAIU"
  },
  {
    "name": "T. Rowe Price Value ETF",
    "symbol": "TVAL"
  },
  {
    "name": "Tennessee Valley Authority",
    "symbol": "TVC"
  },
  {
    "name": "Tennessee Valley Authority",
    "symbol": "TVE"
  },
  {
    "name": "Tevogen Bio Holdings",
    "symbol": "TVGN"
  },
  {
    "name": "Tevogen Bio Holdings Inc.",
    "symbol": "TVGNW"
  },
  {
    "name": "Tvardi Therapeutics Inc",
    "symbol": "TVRD"
  },
  {
    "name": "Travere Therapeutics, Inc.",
    "symbol": "TVTX"
  },
  {
    "name": "Tradeweb Markets Inc.",
    "symbol": "TW"
  },
  {
    "name": "TWC Tech Holdings II",
    "symbol": "TWCTU"
  },
  {
    "name": "TWC Tech Holdings II Corp Warrant",
    "symbol": "TWCTW"
  },
  {
    "name": "SoFi Web 3 ETF",
    "symbol": "TWEB"
  },
  {
    "name": "TWFG, Inc.",
    "symbol": "TWFG"
  },
  {
    "name": "Top Wealth Group Holding Limited",
    "symbol": "TWG"
  },
  {
    "name": "Titan",
    "symbol": "TWI"
  },
  {
    "name": "Twin Disc",
    "symbol": "TWIN"
  },
  {
    "name": "Twilio",
    "symbol": "TWLO"
  },
  {
    "name": "ProShares UltraShort Russell 2000",
    "symbol": "TWM"
  },
  {
    "name": "Taiwan Fund Inc",
    "symbol": "TWN"
  },
  {
    "name": "Twin Hospitality Group Inc",
    "symbol": "TWNP"
  },
  {
    "name": "TWO HARBORS INVESTMENT CORP",
    "symbol": "TWO"
  },
  {
    "name": "TWO HARBORS INVESTMENT CORP 8.125% FXD FLTNG RATE CUM RED PFD SER A",
    "symbol": "TWO-A"
  },
  {
    "name": "TWO HARBORS INVESTMENT CORP 7.625% FXD FLOAT RATE CUM RED PFD SER B",
    "symbol": "TWO-B"
  },
  {
    "name": "TWO HARBORS INVESTMENT CORP 7.25% CUM RED FIXED FLTG RATE PREF SER C",
    "symbol": "TWO-C"
  },
  {
    "name": "TWO HARBORS INVESTMENT CORP 9.375% SENIOR NOTES DUE 15/08/2030",
    "symbol": "TWOD"
  },
  {
    "name": "iShares Large Cap Accelerated Outcome ETF",
    "symbol": "TWOX"
  },
  {
    "name": "Twist Bioscience Corp",
    "symbol": "TWST"
  },
  {
    "name": "Ternium SA",
    "symbol": "TX"
  },
  {
    "name": "10x Genomics, Inc.",
    "symbol": "TXG"
  },
  {
    "name": "TherapeuticsMD",
    "symbol": "TXMD"
  },
  {
    "name": "Texas Instruments",
    "symbol": "TXN"
  },
  {
    "name": "TXNM Energy",
    "symbol": "TXNM"
  },
  {
    "name": "TXO PARTNERS L.P",
    "symbol": "TXO"
  },
  {
    "name": "Texas Roadhouse",
    "symbol": "TXRH"
  },
  {
    "name": "TEXAS CAPITAL TEXAS EQUITY INDEX ETF",
    "symbol": "TXS"
  },
  {
    "name": "Texas Small Cap Equity Index ETF",
    "symbol": "TXSS"
  },
  {
    "name": "Textron",
    "symbol": "TXT"
  },
  {
    "name": "Thornburg International Equity ETF",
    "symbol": "TXUE"
  },
  {
    "name": "Thornburg International Growth ETF",
    "symbol": "TXUG"
  },
  {
    "name": "BONDBLOXX IR+M TAX-AWARE INTERMEDIATE DURATION ETF",
    "symbol": "TXXI"
  },
  {
    "name": "Tri-Continental Corporation",
    "symbol": "TY"
  },
  {
    "name": "Simplify Intermediate Term Treasury Futures Strategy ETF",
    "symbol": "TYA"
  },
  {
    "name": "Direxion Daily 7-10 Year Treasury Bull 3X Shares",
    "symbol": "TYD"
  },
  {
    "name": "Tortoise Energy Infrastructure Corporation",
    "symbol": "TYG"
  },
  {
    "name": "TIGO ENERGY INC",
    "symbol": "TYGO"
  },
  {
    "name": "Tyler",
    "symbol": "TYL"
  },
  {
    "name": "CAMBRIA TACTICAL YIELD ETF",
    "symbol": "TYLD"
  },
  {
    "name": "GLOBAL X INFORMATION TECHNOLOGY COVERED CALL & GROWTH ETF",
    "symbol": "TYLG"
  },
  {
    "name": "Direxion Daily 7-10 Year Treasury Bear 3X Shares",
    "symbol": "TYO"
  },
  {
    "name": "Tyra Biosciences, Inc.",
    "symbol": "TYRA"
  },
  {
    "name": "Direxion Daily Small Cap Bear 3X Shares",
    "symbol": "TZA"
  },
  {
    "name": "Travelzoo",
    "symbol": "TZOO"
  },
  {
    "name": "Thumzup Media Corporation",
    "symbol": "TZUP"
  },
  {
    "name": "Unity Software Inc.",
    "symbol": "U"
  },
  {
    "name": "Under Armour",
    "symbol": "UA"
  },
  {
    "name": "Under Armour Class A",
    "symbol": "UAA"
  },
  {
    "name": "iShares MSCI UAE ETF",
    "symbol": "UAE"
  },
  {
    "name": "United Airlines",
    "symbol": "UAL"
  },
  {
    "name": "United States Antimony",
    "symbol": "UAMY"
  },
  {
    "name": "CVR Partners LP",
    "symbol": "UAN"
  },
  {
    "name": "Innovator U.S. Equity Ultra Buffer ETF - April",
    "symbol": "UAPR"
  },
  {
    "name": "Innovator U.S. Equity Ultra Buffer ETF - August",
    "symbol": "UAUG"
  },
  {
    "name": "AgEagle Aerial Systems, Inc.",
    "symbol": "UAVS"
  },
  {
    "name": "United",
    "symbol": "UBCP"
  },
  {
    "name": "Uber",
    "symbol": "UBER"
  },
  {
    "name": "United Security Bancshares",
    "symbol": "UBFO"
  },
  {
    "name": "VictoryShares Core Plus Intermediate Bond ETF",
    "symbol": "UBND"
  },
  {
    "name": "Direxion Daily Robotics, Artificial Intelligence & Automation Index Bull 2x Shares",
    "symbol": "UBOT"
  },
  {
    "name": "ProShares Ultra MSCI Brazil Capped",
    "symbol": "UBR"
  },
  {
    "name": "GraniteShares 2x Long UBER Daily ETF",
    "symbol": "UBRL"
  },
  {
    "name": "UBS Group AG",
    "symbol": "UBS"
  },
  {
    "name": "United Bankshares",
    "symbol": "UBSI"
  },
  {
    "name": "ProShares Ultra 20+ Year Treasury",
    "symbol": "UBT"
  },
  {
    "name": "U-BX Technology Ltd.",
    "symbol": "UBXG"
  },
  {
    "name": "U Power",
    "symbol": "UCAR"
  },
  {
    "name": "United Community Banks",
    "symbol": "UCB"
  },
  {
    "name": "ProShares Ultra Consumer Discretionary",
    "symbol": "UCC"
  },
  {
    "name": "ETRACS CMCI Total Return ETN Series B",
    "symbol": "UCIB"
  },
  {
    "name": "uCloudlink Group",
    "symbol": "UCL"
  },
  {
    "name": "ProShares Ultra Bloomberg Crude Oil",
    "symbol": "UCO"
  },
  {
    "name": "First Trust TCW Unconstrained Plus Bond ETF",
    "symbol": "UCON"
  },
  {
    "name": "VictoryShares Corporate Bond ETF",
    "symbol": "UCRD"
  },
  {
    "name": "Ultra Clean",
    "symbol": "UCTT"
  },
  {
    "name": "ProShares Ultra Nasdaq Cybersecurity ETF",
    "symbol": "UCYB"
  },
  {
    "name": "Innovator U.S. Equity Ultra Buffer ETF - December",
    "symbol": "UDEC"
  },
  {
    "name": "Uscf Dividend Income Fund",
    "symbol": "UDI"
  },
  {
    "name": "Franklin U.S. Core Dividend Tilt Index ETF",
    "symbol": "UDIV"
  },
  {
    "name": "Udemy, Inc.",
    "symbol": "UDMY"
  },
  {
    "name": "Invesco DB US Dollar Index Bearish Fund",
    "symbol": "UDN"
  },
  {
    "name": "ProShares UltraPro Dow30",
    "symbol": "UDOW"
  },
  {
    "name": "UDR Inc",
    "symbol": "UDR"
  },
  {
    "name": "Urban Edge Properties",
    "symbol": "UE"
  },
  {
    "name": "Uranium",
    "symbol": "UEC"
  },
  {
    "name": "Universal Electronics",
    "symbol": "UEIC"
  },
  {
    "name": "VictoryShares Emerging Markets Value Momentum ETF",
    "symbol": "UEVM"
  },
  {
    "name": "United Fire",
    "symbol": "UFCS"
  },
  {
    "name": "Innovator U.S. Equity Ultra Buffer ETF - February",
    "symbol": "UFEB"
  },
  {
    "name": "Uni-Fuels Holdings Ltd",
    "symbol": "UFG"
  },
  {
    "name": "Unifi",
    "symbol": "UFI"
  },
  {
    "name": "US Treasury 5 Year Note ETF",
    "symbol": "UFIV"
  },
  {
    "name": "Procure Space ETF",
    "symbol": "UFO"
  },
  {
    "name": "UFP Industries",
    "symbol": "UFPI"
  },
  {
    "name": "UFP Technologies Inc",
    "symbol": "UFPT"
  },
  {
    "name": "United-Guardian",
    "symbol": "UG"
  },
  {
    "name": "United States Gasoline Fund LP",
    "symbol": "UGA"
  },
  {
    "name": "PROSHARES ULTRA CONSUMER STAPLES",
    "symbol": "UGE"
  },
  {
    "name": "UGI Corp",
    "symbol": "UGI"
  },
  {
    "name": "UGI Corp",
    "symbol": "UGIC"
  },
  {
    "name": "ProShares Ultra Gold",
    "symbol": "UGL"
  },
  {
    "name": "Ultrapar Participacoes SA",
    "symbol": "UGP"
  },
  {
    "name": "urban-gro, Inc.",
    "symbol": "UGRO"
  },
  {
    "name": "U-Haul",
    "symbol": "UHAL"
  },
  {
    "name": "U-Haul",
    "symbol": "UHAL.B"
  },
  {
    "name": "United Homes",
    "symbol": "UHG"
  },
  {
    "name": "UNITED HOMES GROUP INC C/WTS 30/03/2028",
    "symbol": "UHGWW"
  },
  {
    "name": "Universal Health",
    "symbol": "UHS"
  },
  {
    "name": "Universal Health Realty Income",
    "symbol": "UHT"
  },
  {
    "name": "Ubiquiti Inc.",
    "symbol": "UI"
  },
  {
    "name": "Unisys",
    "symbol": "UIS"
  },
  {
    "name": "VictoryShares Core Intermediate Bond ETF",
    "symbol": "UITB"
  },
  {
    "name": "VictoryShares International Value Momentum ETF",
    "symbol": "UIVM"
  },
  {
    "name": "Innovator U.S. Equity Ultra Buffer ETF - January",
    "symbol": "UJAN"
  },
  {
    "name": "ProShares Ultra High Yield",
    "symbol": "UJB"
  },
  {
    "name": "Innovator U.S. Equity Ultra Buffer ETF - July",
    "symbol": "UJUL"
  },
  {
    "name": "Innovator U.S. Equity Ultra Buffer ETF - June",
    "symbol": "UJUN"
  },
  {
    "name": "Ucommune International Ltd.",
    "symbol": "UK"
  },
  {
    "name": "Ucommune International Ltd. Warrant",
    "symbol": "UKOMW"
  },
  {
    "name": "Unilever PLC",
    "symbol": "UL"
  },
  {
    "name": "Ultralife",
    "symbol": "ULBI"
  },
  {
    "name": "Frontier Group Holdings, Inc.",
    "symbol": "ULCC"
  },
  {
    "name": "ProShares Ultra Euro",
    "symbol": "ULE"
  },
  {
    "name": "Universal Logistics",
    "symbol": "ULH"
  },
  {
    "name": "UL Solutions Inc",
    "symbol": "ULS"
  },
  {
    "name": "SPDR SSgA Ultra Short Term Bond ETF",
    "symbol": "ULST"
  },
  {
    "name": "ulta beauty",
    "symbol": "ULTA"
  },
  {
    "name": "IQ Ultra Short Duration ETF",
    "symbol": "ULTR"
  },
  {
    "name": "YIELDMAX ULTRA OPTION INCOME STRATEGY ETF",
    "symbol": "ULTY"
  },
  {
    "name": "VictoryShares US Value Momentum ETF",
    "symbol": "ULVM"
  },
  {
    "name": "URGENTLY INC",
    "symbol": "ULY"
  },
  {
    "name": "Unusual Machines Inc",
    "symbol": "UMAC"
  },
  {
    "name": "Innovator U.S. Equity Ultra Buffer ETF - March",
    "symbol": "UMAR"
  },
  {
    "name": "Innovator U.S. Equity Ultra Buffer ETF - May",
    "symbol": "UMAY"
  },
  {
    "name": "UMB Financial Corp",
    "symbol": "UMBF"
  },
  {
    "name": "UMB FINANCIAL CORP DEP SHS REPSTG 1/400TH PERP PFD SER B WI",
    "symbol": "UMBFO"
  },
  {
    "name": "UMB Financial Corp",
    "symbol": "UMBFP"
  },
  {
    "name": "United Microelectronics",
    "symbol": "UMC"
  },
  {
    "name": "ProShares UltraPro MidCap 400",
    "symbol": "UMDD"
  },
  {
    "name": "UMH Properties",
    "symbol": "UMH"
  },
  {
    "name": "USCF Midstream Energy Income Fund",
    "symbol": "UMI"
  },
  {
    "name": "Wahed Dow Jones Islamic World ETF",
    "symbol": "UMMA"
  },
  {
    "name": "Unilever NV",
    "symbol": "UN"
  },
  {
    "name": "Union Bankshares",
    "symbol": "UNB"
  },
  {
    "name": "Unicycive Therapeutics, Inc.",
    "symbol": "UNCY"
  },
  {
    "name": "UniFirst",
    "symbol": "UNF"
  },
  {
    "name": "United Natural",
    "symbol": "UNFI"
  },
  {
    "name": "Unifoil Holdings, Inc.",
    "symbol": "UNFL"
  },
  {
    "name": "United States Natural Gas Fund LP",
    "symbol": "UNG"
  },
  {
    "name": "UnitedHealth",
    "symbol": "UNH"
  },
  {
    "name": "Leverage Shares 2X Long UNH Daily ETF",
    "symbol": "UNHG"
  },
  {
    "name": "Uniti Group Inc",
    "symbol": "UNIT"
  },
  {
    "name": "WISDOMTREE VOYA YIELD ENHANCED USD UNIVERSAL BOND FUND",
    "symbol": "UNIY"
  },
  {
    "name": "United States 12 Month Natural Gas Fund LP",
    "symbol": "UNL"
  },
  {
    "name": "Unum",
    "symbol": "UNM"
  },
  {
    "name": "Unum Group",
    "symbol": "UNMA"
  },
  {
    "name": "Innovator U.S. Equity Ultra Buffer ETF - November",
    "symbol": "UNOV"
  },
  {
    "name": "Union Pacific",
    "symbol": "UNP"
  },
  {
    "name": "Unity",
    "symbol": "UNTY"
  },
  {
    "name": "Univar Solutions Inc.",
    "symbol": "UNVR"
  },
  {
    "name": "Innovator U.S. Equity Ultra Buffer ETF - October",
    "symbol": "UOCT"
  },
  {
    "name": "MDJM Ltd.",
    "symbol": "UOKA"
  },
  {
    "name": "Urban One",
    "symbol": "UONE"
  },
  {
    "name": "Urban One Inc",
    "symbol": "UONEK"
  },
  {
    "name": "Wheels Up Experience Inc.",
    "symbol": "UP"
  },
  {
    "name": "UPAR Ultra Risk Parity ETF",
    "symbol": "UPAR"
  },
  {
    "name": "UpStream Bio Inc.",
    "symbol": "UPB"
  },
  {
    "name": "Upbound Group",
    "symbol": "UPBD"
  },
  {
    "name": "Universe Pharmaceuticals Inc.",
    "symbol": "UPC"
  },
  {
    "name": "Invesco Bloomberg Analyst Rating Improvers ETF",
    "symbol": "UPGD"
  },
  {
    "name": "XTRACKERS US GREEN INFRASTRUCTURE SELECT EQUITY ETF",
    "symbol": "UPGR"
  },
  {
    "name": "Upland",
    "symbol": "UPLD"
  },
  {
    "name": "ProShares UltraPro S&P 500",
    "symbol": "UPRO"
  },
  {
    "name": "United Parcel Service Inc",
    "symbol": "UPS"
  },
  {
    "name": "Aptus Large Cap Upside ETF",
    "symbol": "UPSD"
  },
  {
    "name": "Upstart Holdings, Inc.",
    "symbol": "UPST"
  },
  {
    "name": "Tradr 2X Long UPST Daily ETF",
    "symbol": "UPSX"
  },
  {
    "name": "ProShares Ultra FTSE Europe",
    "symbol": "UPV"
  },
  {
    "name": "ProShares Ultra Utilities",
    "symbol": "UPW"
  },
  {
    "name": "Upwork Inc.",
    "symbol": "UPWK"
  },
  {
    "name": "Upexi, Inc.",
    "symbol": "UPXI"
  },
  {
    "name": "Global X Uranium ETF",
    "symbol": "URA"
  },
  {
    "name": "Direxion Daily Uranium Industry Bull 2X Shares",
    "symbol": "URAA"
  },
  {
    "name": "Themes Uranium & Nuclear ETF",
    "symbol": "URAN"
  },
  {
    "name": "Urban Outfitters",
    "symbol": "URBN"
  },
  {
    "name": "ProShares Ultra Real Estate",
    "symbol": "URE"
  },
  {
    "name": "Ur-Energy",
    "symbol": "URG"
  },
  {
    "name": "Urogen Pharma Ltd.",
    "symbol": "URGN"
  },
  {
    "name": "United Rentals",
    "symbol": "URI"
  },
  {
    "name": "SPROTT JUNIOR URANIUM MINERS ETF",
    "symbol": "URNJ"
  },
  {
    "name": "Sprott Uranium Miners ETF",
    "symbol": "URNM"
  },
  {
    "name": "Uranium Royalty Corp.",
    "symbol": "UROY"
  },
  {
    "name": "iShares MSCI World ETF",
    "symbol": "URTH"
  },
  {
    "name": "ProShares UltraPro Russell 2000",
    "symbol": "URTY"
  },
  {
    "name": "Liberty All-Star Equity",
    "symbol": "USA"
  },
  {
    "name": "USA Compression Partners LP",
    "symbol": "USAC"
  },
  {
    "name": "Atlas America ETF",
    "symbol": "USAF"
  },
  {
    "name": "Pacer American Energy Independence ETF",
    "symbol": "USAI"
  },
  {
    "name": "USA Rare Earth Inc.",
    "symbol": "USAR"
  },
  {
    "name": "NFLECTION PNT ACQUISITION CORP II C/WTS 31/08/2029(TO PUR ORD)",
    "symbol": "USARW"
  },
  {
    "name": "Americas Silver Corporation",
    "symbol": "USAS"
  },
  {
    "name": "US Gold Corp.",
    "symbol": "USAU"
  },
  {
    "name": "U.S. Bancorp",
    "symbol": "USB"
  },
  {
    "name": "US BANCORP DEP SHS REP 1/1000TH PE PF NON CUM SER O",
    "symbol": "USB-S"
  },
  {
    "name": "XTRACKERS MSCI USA CLIMATE ACTION EQUITY ETF",
    "symbol": "USCA"
  },
  {
    "name": "U.S. Century Bank",
    "symbol": "USCB"
  },
  {
    "name": "United States Commodity Index Fund",
    "symbol": "USCI"
  },
  {
    "name": "ISHARES CLIMATE CONSCIOUS & TRANSITION MSCI USA ETF",
    "symbol": "USCL"
  },
  {
    "name": "roth ch acquisition co",
    "symbol": "USCTW"
  },
  {
    "name": "ProShares Ultra Semiconductors",
    "symbol": "USD"
  },
  {
    "name": "WisdomTree Bloomberg U.S. Dollar Bullish Fund",
    "symbol": "USDU"
  },
  {
    "name": "SGI ENHANCED CORE ETF",
    "symbol": "USDX"
  },
  {
    "name": "USCF Energy Commodity Strategy Absolute Return Fund",
    "symbol": "USE"
  },
  {
    "name": "UNITED MARITIME CORPORATION",
    "symbol": "USEA"
  },
  {
    "name": "US Energy Corp",
    "symbol": "USEG"
  },
  {
    "name": "Innovator U.S. Equity Ultra Buffer ETF - September",
    "symbol": "USEP"
  },
  {
    "name": "UserTesting, INC.",
    "symbol": "USER"
  },
  {
    "name": "US Foods Holding Corp",
    "symbol": "USFD"
  },
  {
    "name": "Brandywine GLOBAL - U.S. Fixed Income ETF",
    "symbol": "USFI"
  },
  {
    "name": "WisdomTree Floating Rate Treasury Fund",
    "symbol": "USFR"
  },
  {
    "name": "USCF Gold Strategy Plus Income Fund",
    "symbol": "USG"
  },
  {
    "name": "U.S. GoldMining Inc.",
    "symbol": "USGO"
  },
  {
    "name": "U.S. GOLDMINING INC",
    "symbol": "USGOW"
  },
  {
    "name": "iShares Broad USD High Yield Corporate Bond ETF",
    "symbol": "USHY"
  },
  {
    "name": "iShares Broad USD Investment Grade Corporate Bond ETF",
    "symbol": "USIG"
  },
  {
    "name": "WisdomTree 7-10 Year Laddered Treasury Fund",
    "symbol": "USIN"
  },
  {
    "name": "Usio, Inc.",
    "symbol": "USIO"
  },
  {
    "name": "United States 12 Month Oil Fund LP",
    "symbol": "USL"
  },
  {
    "name": "United States Lime & Minerals",
    "symbol": "USLM"
  },
  {
    "name": "United States Cellular",
    "symbol": "USM"
  },
  {
    "name": "Principal U.S. Mega-Cap ETF",
    "symbol": "USMC"
  },
  {
    "name": "WisdomTree U.S. Multifactor Fund",
    "symbol": "USMF"
  },
  {
    "name": "ETRACS 2x Leveraged MSCI US Minimum Volatility Factor TR ETN",
    "symbol": "USML"
  },
  {
    "name": "iShares MSCI USA Min Vol Factor ETF",
    "symbol": "USMV"
  },
  {
    "name": "Usana Health Sciences",
    "symbol": "USNA"
  },
  {
    "name": "Amplify Samsung US Natural Gas Infrastructure ETF",
    "symbol": "USNG"
  },
  {
    "name": "Xtrackers Net Zero Pathway Paris Aligned US Equity ETF",
    "symbol": "USNZ"
  },
  {
    "name": "United States Oil Fund LP",
    "symbol": "USO"
  },
  {
    "name": "ETRACS Crude Oil Shares Covered Call ETN",
    "symbol": "USOI"
  },
  {
    "name": "Defiance Oil Enhanced Options Income ETF",
    "symbol": "USOY"
  },
  {
    "name": "US Physical Therapy",
    "symbol": "USPH"
  },
  {
    "name": "Franklin U.S. Equity Index ETF",
    "symbol": "USPX"
  },
  {
    "name": "THEMES US R&D CHAMPIONS ETF",
    "symbol": "USRD"
  },
  {
    "name": "iShares Core U.S. REIT ETF",
    "symbol": "USRT"
  },
  {
    "name": "SEGALL BRYANT & HAMILL SELECT EQUITY ETF",
    "symbol": "USSE"
  },
  {
    "name": "Xtrackers MSCI USA Selection Equity ETF",
    "symbol": "USSG"
  },
  {
    "name": "WisdomTree 1-3 Year Laddered Treasury Fund",
    "symbol": "USSH"
  },
  {
    "name": "ProShares Ultra 7-10 Year Treasury",
    "symbol": "UST"
  },
  {
    "name": "VictoryShares Short-Term Bond ETF",
    "symbol": "USTB"
  },
  {
    "name": "VictoryShares US Small Mid Cap Value Momentum ETF",
    "symbol": "USVM"
  },
  {
    "name": "US TREASURY 7 YEAR NOTE ETF",
    "symbol": "USVN"
  },
  {
    "name": "iShares ESG Advanced MSCI USA ETF",
    "symbol": "USXF"
  },
  {
    "name": "US Treasury 10 Year Note ETF",
    "symbol": "UTEN"
  },
  {
    "name": "Virtus Reaves Utilities ETF",
    "symbol": "UTES"
  },
  {
    "name": "Cohen & Steers Infrastructure Fund",
    "symbol": "UTF"
  },
  {
    "name": "Reaves Utility Income Trust",
    "symbol": "UTG"
  },
  {
    "name": "United Therapeutics",
    "symbol": "UTHR"
  },
  {
    "name": "US Treasury 30 Year Bond ETF",
    "symbol": "UTHY"
  },
  {
    "name": "Universal Technical Institute",
    "symbol": "UTI"
  },
  {
    "name": "Unitil",
    "symbol": "UTL"
  },
  {
    "name": "Utah Medical",
    "symbol": "UTMD"
  },
  {
    "name": "US Treasury 3 Year Note ETF",
    "symbol": "UTRE"
  },
  {
    "name": "UTStarcom",
    "symbol": "UTSI"
  },
  {
    "name": "Direxion Daily Utilities Bull 3X Shares",
    "symbol": "UTSL"
  },
  {
    "name": "US Treasury 2 Year Note ETF",
    "symbol": "UTWO"
  },
  {
    "name": "US Treasury 20 Year Bond ETF",
    "symbol": "UTWY"
  },
  {
    "name": "Utz Brands, Inc.",
    "symbol": "UTZ"
  },
  {
    "name": "Invesco DB US Dollar Index Bullish Fund",
    "symbol": "UUP"
  },
  {
    "name": "Universal Security Instruments",
    "symbol": "UUU"
  },
  {
    "name": "Energy Fuels",
    "symbol": "UUUU"
  },
  {
    "name": "Universal Insurance",
    "symbol": "UVE"
  },
  {
    "name": "2X Long VIX Futures ETF",
    "symbol": "UVIX"
  },
  {
    "name": "Univest Corp of Pennsylvania",
    "symbol": "UVSP"
  },
  {
    "name": "Universal",
    "symbol": "UVV"
  },
  {
    "name": "ProShares Ultra VIX Short-Term Futures ETF",
    "symbol": "UVXY"
  },
  {
    "name": "ProShares Ultra Russell 2000",
    "symbol": "UWM"
  },
  {
    "name": "UWM Holdings Corporation",
    "symbol": "UWMC"
  },
  {
    "name": "UWM Holdings Corporation Warrant",
    "symbol": "UWMC.WS"
  },
  {
    "name": "Roundhill Uranium ETF",
    "symbol": "UX"
  },
  {
    "name": "FT Vest US Equity Uncapped Accelerator ETF - April",
    "symbol": "UXAP"
  },
  {
    "name": "ProShares Ultra Industrials",
    "symbol": "UXI"
  },
  {
    "name": "Uxin",
    "symbol": "UXIN"
  },
  {
    "name": "FT Vest US Equity Uncapped Accelerator ETF - January",
    "symbol": "UXJA"
  },
  {
    "name": "FT Vest US Equity Uncapped Accelerator ETF - July",
    "symbol": "UXJL"
  },
  {
    "name": "FT Vest U.S. Equity Uncapped Accelerator ETF - October",
    "symbol": "UXOC"
  },
  {
    "name": "Proshares Ultra XRP ETF",
    "symbol": "UXRP"
  },
  {
    "name": "ProShares Ultra Financials",
    "symbol": "UYG"
  },
  {
    "name": "Angel Oak Ultrashort Income ETF",
    "symbol": "UYLD"
  },
  {
    "name": "PROSHARES ULTRA MATERIALS",
    "symbol": "UYM"
  },
  {
    "name": "UY SCUTI ACQUISITION CORP",
    "symbol": "UYSC"
  },
  {
    "name": "UY Scuti Acquisition Corp",
    "symbol": "UYSCR"
  },
  {
    "name": "UY Scuti Acquisition Corp.",
    "symbol": "UYSCU"
  },
  {
    "name": "United States Cellular Corp",
    "symbol": "UZD"
  },
  {
    "name": "United States Cellular Corp",
    "symbol": "UZE"
  },
  {
    "name": "US Cellular Corp",
    "symbol": "UZF"
  },
  {
    "name": "Visa",
    "symbol": "V"
  },
  {
    "name": "Virginia National Bankshares Corporation",
    "symbol": "VABK"
  },
  {
    "name": "Virtus Newfleet ABS/MBS ETF",
    "symbol": "VABS"
  },
  {
    "name": "Marriott Vacations",
    "symbol": "VAC"
  },
  {
    "name": "Voyager Acquisition Corp",
    "symbol": "VACH"
  },
  {
    "name": "VOYAGER ACQUISITION CORP UNIT 1 COM & 1/2 WT EXP",
    "symbol": "VACHU"
  },
  {
    "name": "VOYAGER ACQUISITION CORP C/WTS 16/05/2031 (TO PUR ORD)",
    "symbol": "VACHW"
  },
  {
    "name": "Valaris Ltd",
    "symbol": "VAL"
  },
  {
    "name": "Valaris Ltd Warrant 2028/04/28 138.88C",
    "symbol": "VAL.WS"
  },
  {
    "name": "Vale SA",
    "symbol": "VALE"
  },
  {
    "name": "Valneva SE",
    "symbol": "VALN"
  },
  {
    "name": "American Century U.S. Quality Value ETF",
    "symbol": "VALQ"
  },
  {
    "name": "Value Line",
    "symbol": "VALU"
  },
  {
    "name": "Cambria Value and Momentum ETF",
    "symbol": "VAMO"
  },
  {
    "name": "Vivani Medical, Inc.",
    "symbol": "VANI"
  },
  {
    "name": "CEA Industries Inc.",
    "symbol": "VAPE"
  },
  {
    "name": "CEA INDUSTRIES INC C/WTS 11/02/2027 (TO PUR COM)",
    "symbol": "VAPEW"
  },
  {
    "name": "Vector Acquisition Corporation II",
    "symbol": "VAQC"
  },
  {
    "name": "Innovate Corp.",
    "symbol": "VATE"
  },
  {
    "name": "Vanguard Materials ETF",
    "symbol": "VAW"
  },
  {
    "name": "Vanguard Small-Cap ETF",
    "symbol": "VB"
  },
  {
    "name": "Invesco Bond Fund",
    "symbol": "VBF"
  },
  {
    "name": "Village Bank and",
    "symbol": "VBFC"
  },
  {
    "name": "VANGUARD 0-3 MONTH TREASURY BILL ETF",
    "symbol": "VBIL"
  },
  {
    "name": "ViewBix Inc.",
    "symbol": "VBIX"
  },
  {
    "name": "Vanguard Small-Cap Growth ETF",
    "symbol": "VBK"
  },
  {
    "name": "VIDENT U.S. BOND STRATEGY ETF",
    "symbol": "VBND"
  },
  {
    "name": "VersaBank",
    "symbol": "VBNK"
  },
  {
    "name": "Vanguard Small-Cap Value ETF",
    "symbol": "VBR"
  },
  {
    "name": "Veritex",
    "symbol": "VBTX"
  },
  {
    "name": "Visteon",
    "symbol": "VC"
  },
  {
    "name": "Vanguard ESG U.S. Corporate Bond ETF",
    "symbol": "VCEB"
  },
  {
    "name": "Vericel",
    "symbol": "VCEL"
  },
  {
    "name": "Vine Hill Capital Investment Corp",
    "symbol": "VCIC"
  },
  {
    "name": "Vine Hill Capital Investment Corp",
    "symbol": "VCICU"
  },
  {
    "name": "VINE HILL CAP INVT CORP C/WTS 01/07/2031 (TO PUR COM)",
    "symbol": "VCICW"
  },
  {
    "name": "VCI Global Ltd.",
    "symbol": "VCIG"
  },
  {
    "name": "Vanguard Intermediate-Term Corporate Bond ETF",
    "symbol": "VCIT"
  },
  {
    "name": "Virtus Duff & Phelps Clean Energy ETF",
    "symbol": "VCLN"
  },
  {
    "name": "Vanguard Long-Term Corporate Bond ETF",
    "symbol": "VCLT"
  },
  {
    "name": "Vanguard Consumer Discretionary ETF",
    "symbol": "VCR"
  },
  {
    "name": "Vocera",
    "symbol": "VCRA"
  },
  {
    "name": "VANGUARD CORE BOND ETF",
    "symbol": "VCRB"
  },
  {
    "name": "Vanguard Core Tax-Exempt Bond ETF",
    "symbol": "VCRM"
  },
  {
    "name": "Vanguard Short-Term Corporate Bond ETF",
    "symbol": "VCSH"
  },
  {
    "name": "Victory Capital Holdings Inc.",
    "symbol": "VCTR"
  },
  {
    "name": "Invesco California Value Municipal Income Trust",
    "symbol": "VCV"
  },
  {
    "name": "10X Capital Venture Acquisition Corp",
    "symbol": "VCVCU"
  },
  {
    "name": "10X Capital Venture Acquisition Corp. III Warrant",
    "symbol": "VCXB.WS"
  },
  {
    "name": "Veracyte",
    "symbol": "VCYT"
  },
  {
    "name": "Vanguard Consumer Staples ETF",
    "symbol": "VDC"
  },
  {
    "name": "Vanguard Energy ETF",
    "symbol": "VDE"
  },
  {
    "name": "Verdant Earth Technologies Ltd",
    "symbol": "VDNT"
  },
  {
    "name": "Vanguard FTSE Developed Markets ETF",
    "symbol": "VEA"
  },
  {
    "name": "Veeco Instruments",
    "symbol": "VECO"
  },
  {
    "name": "Veea Inc.",
    "symbol": "VEEA"
  },
  {
    "name": "Veea Inc.",
    "symbol": "VEEAW"
  },
  {
    "name": "Twin Vee Powercats Co",
    "symbol": "VEEE"
  },
  {
    "name": "Veeva",
    "symbol": "VEEV"
  },
  {
    "name": "AdvisorShares STAR Global Buy-Write ETF",
    "symbol": "VEGA"
  },
  {
    "name": "iShares MSCI Agriculture Producers ETF",
    "symbol": "VEGI"
  },
  {
    "name": "U.S. Vegan Climate ETF",
    "symbol": "VEGN"
  },
  {
    "name": "Velocity Financial, LLC",
    "symbol": "VEL"
  },
  {
    "name": "Velocity Merger Corp.",
    "symbol": "VEMCU"
  },
  {
    "name": "VIRTUS STONE HARBOR EMERGING MARKETS HIGH YIELD BOND ETF",
    "symbol": "VEMY"
  },
  {
    "name": "Venu Holding Corp. (Notes Live, Inc.)",
    "symbol": "VENU"
  },
  {
    "name": "VEON Ltd",
    "symbol": "VEON"
  },
  {
    "name": "Vera Therapeutics, Inc.",
    "symbol": "VERA"
  },
  {
    "name": "Verb Technology Co., Inc.",
    "symbol": "VERB"
  },
  {
    "name": "VERB TECHNOLOGY COMPANY INC C/WTS 09/04/2024 (TO PUR COM)",
    "symbol": "VERBW"
  },
  {
    "name": "Veritone Inc.",
    "symbol": "VERI"
  },
  {
    "name": "Venus Concept Inc.",
    "symbol": "VERO"
  },
  {
    "name": "PROSHARES METAVERSE ETF",
    "symbol": "VERS"
  },
  {
    "name": "Veru Inc.",
    "symbol": "VERU"
  },
  {
    "name": "Verve Therapeutics",
    "symbol": "VERV"
  },
  {
    "name": "Vertex, Inc.",
    "symbol": "VERX"
  },
  {
    "name": "Vermilion",
    "symbol": "VET"
  },
  {
    "name": "ACADEMY VETERAN IMPACT ETF",
    "symbol": "VETZ"
  },
  {
    "name": "Vanguard FTSE All-World ex-US ETF",
    "symbol": "VEU"
  },
  {
    "name": "VF Corp",
    "symbol": "VFC"
  },
  {
    "name": "Village Farms International Inc",
    "symbol": "VFF"
  },
  {
    "name": "Vanguard Financials ETF",
    "symbol": "VFH"
  },
  {
    "name": "ABRDN NATIONAL MUNICIPAL INCOME FD",
    "symbol": "VFL"
  },
  {
    "name": "VictoryShares Free Cash Flow ETF",
    "symbol": "VFLO"
  },
  {
    "name": "Vanguard US Multifactor ETF",
    "symbol": "VFMF"
  },
  {
    "name": "Vanguard U.S. Momentum Factor ETF",
    "symbol": "VFMO"
  },
  {
    "name": "Vanguard U.S. Minimum Volatility ETF",
    "symbol": "VFMV"
  },
  {
    "name": "Vanguard U.S. Quality Factor ETF",
    "symbol": "VFQY"
  },
  {
    "name": "VinFast Auto",
    "symbol": "VFS"
  },
  {
    "name": "VinFast Auto/WTS 16/07/2026 (TO PUR COM)",
    "symbol": "VFSWW"
  },
  {
    "name": "Vanguard U.S. Value Factor",
    "symbol": "VFVA"
  },
  {
    "name": "Venture Global, Inc.",
    "symbol": "VG"
  },
  {
    "name": "Verde Clean Fuels",
    "symbol": "VGAS"
  },
  {
    "name": "Verde Clean Fuels Inc C/WTS 14/02/2028 (TO PUR COM)",
    "symbol": "VGASW"
  },
  {
    "name": "Virtus Global Multi-Sector Income Fund",
    "symbol": "VGI"
  },
  {
    "name": "Vanguard Intermediate-Term Treasury ETF",
    "symbol": "VGIT"
  },
  {
    "name": "Vanguard FTSE Europe ETF",
    "symbol": "VGK"
  },
  {
    "name": "Vanguard Long-Term Treasury ETF",
    "symbol": "VGLT"
  },
  {
    "name": "Invesco Trust for Investment Grade Municipals",
    "symbol": "VGM"
  },
  {
    "name": "Vanguard Multi-Sector Income Bond ETF",
    "symbol": "VGMS"
  },
  {
    "name": "Vector",
    "symbol": "VGR"
  },
  {
    "name": "Vanguard Short-Term Treasury ETF",
    "symbol": "VGSH"
  },
  {
    "name": "VERT GLOBAL SUSTAINABLE REAL ESTATE ETF",
    "symbol": "VGSR"
  },
  {
    "name": "Vanguard Information Technology ETF",
    "symbol": "VGT"
  },
  {
    "name": "VANGUARD ULTRA-SHORT TREASURY ETF",
    "symbol": "VGUS"
  },
  {
    "name": "Vanguard Government Securities Active ETF",
    "symbol": "VGVT"
  },
  {
    "name": "Vista",
    "symbol": "VGZ"
  },
  {
    "name": "VirnetX",
    "symbol": "VHC"
  },
  {
    "name": "Vine Hill Capital Investment Corp.",
    "symbol": "VHCIU"
  },
  {
    "name": "Valhi",
    "symbol": "VHI"
  },
  {
    "name": "Vanguard Health Care ETF",
    "symbol": "VHT"
  },
  {
    "name": "Via Renewables, Inc.",
    "symbol": "VIA"
  },
  {
    "name": "Via Renewables, Inc.",
    "symbol": "VIASP"
  },
  {
    "name": "Viavi Solutions",
    "symbol": "VIAV"
  },
  {
    "name": "AdvisorShares Vice ETF",
    "symbol": "VICE"
  },
  {
    "name": "Vici Properties",
    "symbol": "VICI"
  },
  {
    "name": "Vicor",
    "symbol": "VICR"
  },
  {
    "name": "VIDENT INTERNATIONAL EQUITY STRATEGY ETF",
    "symbol": "VIDI"
  },
  {
    "name": "View Inc. Warrant",
    "symbol": "VIEWW"
  },
  {
    "name": "Vanguard Dividend Appreciation ETF",
    "symbol": "VIG"
  },
  {
    "name": "Vanguard International Dividend Appreciation ETF",
    "symbol": "VIGI"
  },
  {
    "name": "Vigil Neuroscience, Inc.",
    "symbol": "VIGL"
  },
  {
    "name": "Viking Holdings Ltd.",
    "symbol": "VIK"
  },
  {
    "name": "Vinci Partners Investments Ltd.",
    "symbol": "VINP"
  },
  {
    "name": "Vanguard S&P Small-Cap 600 Growth ETF",
    "symbol": "VIOG"
  },
  {
    "name": "Vanguard S&P Small-Cap 600 ETF",
    "symbol": "VIOO"
  },
  {
    "name": "Viomi Technology Co.",
    "symbol": "VIOT"
  },
  {
    "name": "Vanguard S&P Small-Cap 600 Value ETF",
    "symbol": "VIOV"
  },
  {
    "name": "Vipshop",
    "symbol": "VIPS"
  },
  {
    "name": "Vir Biotechnology, Inc.",
    "symbol": "VIR"
  },
  {
    "name": "Virco Manufacturing",
    "symbol": "VIRC"
  },
  {
    "name": "Virtu",
    "symbol": "VIRT"
  },
  {
    "name": "Vanguard Industrials ETF",
    "symbol": "VIS"
  },
  {
    "name": "Vista Energy",
    "symbol": "VIST"
  },
  {
    "name": "Vital Farms, Inc.",
    "symbol": "VITL"
  },
  {
    "name": "Telefonica Brasil SA",
    "symbol": "VIV"
  },
  {
    "name": "Vivakor, Inc.",
    "symbol": "VIVK"
  },
  {
    "name": "VivoSim Lab, Inc.",
    "symbol": "VIVS"
  },
  {
    "name": "Cboe Volatility Index",
    "symbol": "VIX"
  },
  {
    "name": "ProShares VIX Mid-Term Futures ETF",
    "symbol": "VIXM"
  },
  {
    "name": "ProShares VIX Short-Term Futures ETF",
    "symbol": "VIXY"
  },
  {
    "name": "Invesco Advantage Municipal Income Trust II",
    "symbol": "VKI"
  },
  {
    "name": "Invesco Municipal Trust",
    "symbol": "VKQ"
  },
  {
    "name": "Viking Therapeutics",
    "symbol": "VKTX"
  },
  {
    "name": "Volcon Inc",
    "symbol": "VLCN"
  },
  {
    "name": "Velo3D WTS 2025/12/01 11.5C",
    "symbol": "VLD.WS"
  },
  {
    "name": "Village Super",
    "symbol": "VLGEA"
  },
  {
    "name": "Harbor AlphaEdge Large Cap Value ETF",
    "symbol": "VLLU"
  },
  {
    "name": "Valens Semiconductor Ltd.",
    "symbol": "VLN"
  },
  {
    "name": "Valens Semiconductor Ltd. C/WTS 30/09/2026 (TO PUR COM)",
    "symbol": "VLN.WS"
  },
  {
    "name": "Valero",
    "symbol": "VLO"
  },
  {
    "name": "Controladora Vuela Compania de Aviacion SAB de CV",
    "symbol": "VLRS"
  },
  {
    "name": "Invesco High Income Trust II",
    "symbol": "VLT"
  },
  {
    "name": "Volta",
    "symbol": "VLTA"
  },
  {
    "name": "Tortoise Acquisition II Corp Warrants 2026/08/26 11.5C",
    "symbol": "VLTA.WS"
  },
  {
    "name": "Veralto Corporation",
    "symbol": "VLTO"
  },
  {
    "name": "SPDR S&P 1500 Value Tilt ETF",
    "symbol": "VLU"
  },
  {
    "name": "iShares MSCI USA Value Factor ETF",
    "symbol": "VLUE"
  },
  {
    "name": "Valley National",
    "symbol": "VLY"
  },
  {
    "name": "VALLEY NATIONAL BANCORP FIXED RATE RESET PERP PFD SER C",
    "symbol": "VLYPN"
  },
  {
    "name": "Valley National Bancorp",
    "symbol": "VLYPO"
  },
  {
    "name": "Valley National Bancorp",
    "symbol": "VLYPP"
  },
  {
    "name": "Vision Marine Technologies Inc.",
    "symbol": "VMAR"
  },
  {
    "name": "HARTFORD US VALUE ETF",
    "symbol": "VMAX"
  },
  {
    "name": "Vanguard Mortgage-Backed Securities ETF",
    "symbol": "VMBS"
  },
  {
    "name": "Vulcan Materials",
    "symbol": "VMC"
  },
  {
    "name": "Valuence Merger Corp. I Warrant",
    "symbol": "VMCAW"
  },
  {
    "name": "Viemed Healthcare, Inc.",
    "symbol": "VMD"
  },
  {
    "name": "Vimeo Inc.",
    "symbol": "VMEO"
  },
  {
    "name": "Valmont",
    "symbol": "VMI"
  },
  {
    "name": "Invesco Municipal Opportunity Trust",
    "symbol": "VMO"
  },
  {
    "name": "VMware",
    "symbol": "VMW"
  },
  {
    "name": "Global X MSCI Vietnam ETF",
    "symbol": "VNAM"
  },
  {
    "name": "Vince",
    "symbol": "VNCE"
  },
  {
    "name": "Vanda Pharmaceuticals",
    "symbol": "VNDA"
  },
  {
    "name": "Veoneer, Inc.",
    "symbol": "VNE"
  },
  {
    "name": "VNET Group",
    "symbol": "VNET"
  },
  {
    "name": "Vontobel International Equity Active ETF",
    "symbol": "VNIE"
  },
  {
    "name": "Janus Henderson Short Duration Income ETF",
    "symbol": "VNLA"
  },
  {
    "name": "VanEck Vietnam ETF",
    "symbol": "VNM"
  },
  {
    "name": "VENDOME ACQUISITION CORPORATION I",
    "symbol": "VNMEU"
  },
  {
    "name": "Vornado",
    "symbol": "VNO"
  },
  {
    "name": "Vornado Realty Trust",
    "symbol": "VNO-N"
  },
  {
    "name": "Viper Energy Partners LP",
    "symbol": "VNOM"
  },
  {
    "name": "Vanguard Real Estate ETF",
    "symbol": "VNQ"
  },
  {
    "name": "Vanguard Global ex-U.S. Real Estate ETF",
    "symbol": "VNQI"
  },
  {
    "name": "VolitionRX",
    "symbol": "VNRX"
  },
  {
    "name": "Natixis Vaughan Nelson Select ETF",
    "symbol": "VNSE"
  },
  {
    "name": "Vontier Corporation",
    "symbol": "VNT"
  },
  {
    "name": "Vantage Corp. (Singapore)",
    "symbol": "VNTG"
  },
  {
    "name": "Vanguard Mid-Cap ETF",
    "symbol": "VO"
  },
  {
    "name": "VOC Energy Trust",
    "symbol": "VOC"
  },
  {
    "name": "Vodafone Group PLC",
    "symbol": "VOD"
  },
  {
    "name": "Vanguard Mid-Cap Value ETF",
    "symbol": "VOE"
  },
  {
    "name": "DWS NASDAQ 100 Volatility Target",
    "symbol": "VOLNDX"
  },
  {
    "name": "TEMA ELECTRIFICATION ETF",
    "symbol": "VOLT"
  },
  {
    "name": "Vanguard Russell 1000 ETF",
    "symbol": "VONE"
  },
  {
    "name": "Vanguard Russell 1000 Growth ETF",
    "symbol": "VONG"
  },
  {
    "name": "Vanguard Russell 1000 Value ETF",
    "symbol": "VONV"
  },
  {
    "name": "Vanguard S&P 500 ETF",
    "symbol": "VOO"
  },
  {
    "name": "Vanguard S&P 500 Growth ETF",
    "symbol": "VOOG"
  },
  {
    "name": "Vanguard S&P 500 Value ETF",
    "symbol": "VOOV"
  },
  {
    "name": "Vor Biopharma Inc.",
    "symbol": "VOR"
  },
  {
    "name": "Virgin Orbit Holdings Inc. Warrant 2026/12/29 11.5C",
    "symbol": "VORBW"
  },
  {
    "name": "Vanguard Mid-Cap Growth ETF",
    "symbol": "VOT"
  },
  {
    "name": "TCW Transform 500 ETF",
    "symbol": "VOTE"
  },
  {
    "name": "Vanguard Communication Services ETF",
    "symbol": "VOX"
  },
  {
    "name": "Vox Royalty Corp",
    "symbol": "VOXR"
  },
  {
    "name": "Voya",
    "symbol": "VOYA"
  },
  {
    "name": "Voyager Technologies, Inc.",
    "symbol": "VOYG"
  },
  {
    "name": "Virtus Private Credit Strategy ETF",
    "symbol": "VPC"
  },
  {
    "name": "Vishay Precision",
    "symbol": "VPG"
  },
  {
    "name": "Vanguard FTSE Pacific ETF",
    "symbol": "VPL"
  },
  {
    "name": "Vanguard Core-Plus Bond ETF",
    "symbol": "VPLS"
  },
  {
    "name": "Vanguard Utilities ETF",
    "symbol": "VPU"
  },
  {
    "name": "Invesco Pennsylvania Value Municipal Income Trust",
    "symbol": "VPV"
  },
  {
    "name": "Vera Bradley",
    "symbol": "VRA"
  },
  {
    "name": "Virtus Real Asset Income ETF",
    "symbol": "VRAI"
  },
  {
    "name": "Glimpse Group Inc",
    "symbol": "VRAR"
  },
  {
    "name": "Virax Biolabs Group Limited",
    "symbol": "VRAX"
  },
  {
    "name": "Verrica Pharmaceuticals Inc.",
    "symbol": "VRCA"
  },
  {
    "name": "Viridian Therapeutics, Inc.",
    "symbol": "VRDN"
  },
  {
    "name": "Veris Residential",
    "symbol": "VRE"
  },
  {
    "name": "Varex Imaging Corporation",
    "symbol": "VREX"
  },
  {
    "name": "Invesco Variable Rate Investment Grade ETF",
    "symbol": "VRIG"
  },
  {
    "name": "Vroom, Inc.",
    "symbol": "VRM"
  },
  {
    "name": "VerifyMe, Inc.",
    "symbol": "VRME"
  },
  {
    "name": "VerifyMe Inc",
    "symbol": "VRMEW"
  },
  {
    "name": "Verona Pharma plc",
    "symbol": "VRNA"
  },
  {
    "name": "Varonis",
    "symbol": "VRNS"
  },
  {
    "name": "Verint",
    "symbol": "VRNT"
  },
  {
    "name": "Invesco Variable Rate Preferred ETF",
    "symbol": "VRP"
  },
  {
    "name": "Verra Mobility Corporation",
    "symbol": "VRRM"
  },
  {
    "name": "Verso",
    "symbol": "VRS"
  },
  {
    "name": "Verisk Analytics",
    "symbol": "VRSK"
  },
  {
    "name": "VeriSign",
    "symbol": "VRSN"
  },
  {
    "name": "Vertiv Holdings LLC",
    "symbol": "VRT"
  },
  {
    "name": "GRANITESHARES 2X LONG VRT DAILY ETF",
    "symbol": "VRTL"
  },
  {
    "name": "Virtus Investment Partners",
    "symbol": "VRTS"
  },
  {
    "name": "Veritiv",
    "symbol": "VRTV"
  },
  {
    "name": "Vertex Pharmaceuticals",
    "symbol": "VRTX"
  },
  {
    "name": "Versus Systems Inc.",
    "symbol": "VS"
  },
  {
    "name": "TCTM Kids IT Education Inc.",
    "symbol": "VSA"
  },
  {
    "name": "Vision Sensing Acquisition Corp",
    "symbol": "VSAC"
  },
  {
    "name": "Vision Sensing Acquisition Equity Warrants Exp 21 Oct 2026 Warrant",
    "symbol": "VSACW"
  },
  {
    "name": "VERSES AI INC.",
    "symbol": "VSAI"
  },
  {
    "name": "Viasat",
    "symbol": "VSAT"
  },
  {
    "name": "Victoria's Secret & Co",
    "symbol": "VSCO"
  },
  {
    "name": "VictoryShares Dividend Accelerator ETF",
    "symbol": "VSDA"
  },
  {
    "name": "Vanguard Short Duration Bond ETF",
    "symbol": "VSDB"
  },
  {
    "name": "Vanguard Short Duration Tax-Exempt Bond ETF",
    "symbol": "VSDM"
  },
  {
    "name": "VSE Corp",
    "symbol": "VSEC"
  },
  {
    "name": "VSee Health, Inc.",
    "symbol": "VSEE"
  },
  {
    "name": "VSEE HEALTH INC C/WTS 24/04/2029 (TO PUR COM)",
    "symbol": "VSEEW"
  },
  {
    "name": "Vanguard ESG International Stock ETF",
    "symbol": "VSGX"
  },
  {
    "name": "Vishay Intertechnology",
    "symbol": "VSH"
  },
  {
    "name": "VIRTUS NEWFLEET SHORT DURATION HIGH YIELD BOND ETF",
    "symbol": "VSHY"
  },
  {
    "name": "Applied Finance Valuation Large Cap ETF",
    "symbol": "VSLU"
  },
  {
    "name": "VS Media Holdings Ltd.",
    "symbol": "VSME"
  },
  {
    "name": "VictoryShares US Multi-Factor Minimum Volatility ETF",
    "symbol": "VSMV"
  },
  {
    "name": "Vanguard FTSE All-World ex-US Small-Cap ETF",
    "symbol": "VSS"
  },
  {
    "name": "VERSUS SYSTEMS INC C/WTS 15/01/2025(TO PUR COM)",
    "symbol": "VSSYW"
  },
  {
    "name": "Vistra Energy Corp.",
    "symbol": "VST"
  },
  {
    "name": "Vasta Platform Limited",
    "symbol": "VSTA"
  },
  {
    "name": "VAST RENEWABLES LIMITED C/WTS 01/07/2028 (TO PUR COM)",
    "symbol": "VSTEW"
  },
  {
    "name": "Defiance Daily Target 2X Long VST ETF",
    "symbol": "VSTL"
  },
  {
    "name": "Verastem",
    "symbol": "VSTM"
  },
  {
    "name": "Vestis Corporation",
    "symbol": "VSTS"
  },
  {
    "name": "Vanguard Total World Stock ETF",
    "symbol": "VT"
  },
  {
    "name": "Vittoria Limited",
    "symbol": "VTA"
  },
  {
    "name": "Catheter Precision Inc.",
    "symbol": "VTAK"
  },
  {
    "name": "Vanguard Total Corporate Bond ETF",
    "symbol": "VTC"
  },
  {
    "name": "Vanguard Tax-Exempt Bond ETF",
    "symbol": "VTEB"
  },
  {
    "name": "Vanguard California Tax-Exempt Bond ETF",
    "symbol": "VTEC"
  },
  {
    "name": "Vanguard Intermediate-Term Tax-Exempt Bond ETF",
    "symbol": "VTEI"
  },
  {
    "name": "Vanguard Long-Term Tax-Exempt Bond ETF",
    "symbol": "VTEL"
  },
  {
    "name": "VANGUARD SHORT-TERM TAX-EXEMPT BOND ETF",
    "symbol": "VTES"
  },
  {
    "name": "VTEX",
    "symbol": "VTEX"
  },
  {
    "name": "Vanguard Total Treasury ETF",
    "symbol": "VTG"
  },
  {
    "name": "VistaGen Therapeutics",
    "symbol": "VTGN"
  },
  {
    "name": "Vanguard Russell 3000 ETF",
    "symbol": "VTHR"
  },
  {
    "name": "Vanguard Total Stock Market ETF",
    "symbol": "VTI"
  },
  {
    "name": "Vanguard Short-Term Inflation-Protected Securities ETF",
    "symbol": "VTIP"
  },
  {
    "name": "VITAL ENERGY INC",
    "symbol": "VTLE"
  },
  {
    "name": "Vesta Real Estate Corp.",
    "symbol": "VTMX"
  },
  {
    "name": "Invesco Trust for New York Investment Grade Municipals",
    "symbol": "VTN"
  },
  {
    "name": "Bristow Group Inc.",
    "symbol": "VTOL"
  },
  {
    "name": "Vanguard Total Inflation-Protected Securities ETF",
    "symbol": "VTP"
  },
  {
    "name": "Ventas",
    "symbol": "VTR"
  },
  {
    "name": "Vitro Biopharma",
    "symbol": "VTRO"
  },
  {
    "name": "Viatris Inc.",
    "symbol": "VTRS"
  },
  {
    "name": "Vitesse Energy",
    "symbol": "VTS"
  },
  {
    "name": "VirTra, Inc.",
    "symbol": "VTSI"
  },
  {
    "name": "Vanguard Value ETF",
    "symbol": "VTV"
  },
  {
    "name": "vTv Therapeutics",
    "symbol": "VTVT"
  },
  {
    "name": "Vanguard Russell 2000 Growth ETF",
    "symbol": "VTWG"
  },
  {
    "name": "Vanguard Russell 2000 ETF",
    "symbol": "VTWO"
  },
  {
    "name": "Vanguard Russell 2000 Value ETF",
    "symbol": "VTWV"
  },
  {
    "name": "Ventyx Biosciences, Inc.",
    "symbol": "VTYX"
  },
  {
    "name": "Vanguard Growth ETF",
    "symbol": "VUG"
  },
  {
    "name": "Vanguard Ultra-Short Bond ETF",
    "symbol": "VUSB"
  },
  {
    "name": "Vident U.S. Equity Strategy ETF",
    "symbol": "VUSE"
  },
  {
    "name": "Vuzix",
    "symbol": "VUZI"
  },
  {
    "name": "Vanguard Large-Cap ETF",
    "symbol": "VV"
  },
  {
    "name": "VIX Volatility Index",
    "symbol": "VVIX"
  },
  {
    "name": "Vivint Smart Home Corp.",
    "symbol": "VVNT"
  },
  {
    "name": "Vivos Therapeutics",
    "symbol": "VVOS"
  },
  {
    "name": "VivoPower",
    "symbol": "VVPR"
  },
  {
    "name": "Invesco Senior Income Trust",
    "symbol": "VVR"
  },
  {
    "name": "Valvoline Inc",
    "symbol": "VVV"
  },
  {
    "name": "V2X, Inc",
    "symbol": "VVX"
  },
  {
    "name": "Visionwave Holdings Inc",
    "symbol": "VWAV"
  },
  {
    "name": "VISIONWAVE HOLDINGS INC C/WTS 14/07/2030(TO PUR COM)",
    "symbol": "VWAVW"
  },
  {
    "name": "VINTAGE WINE ESTATES INC C/WTS 16/08/2027 (TO PUR COM)",
    "symbol": "VWEWW"
  },
  {
    "name": "Virtus WMC International Dividend ETF",
    "symbol": "VWID"
  },
  {
    "name": "Vanguard FTSE Emerging Markets ETF",
    "symbol": "VWO"
  },
  {
    "name": "Vanguard Emerging Markets Government Bond ETF",
    "symbol": "VWOB"
  },
  {
    "name": "Vanguard Extended Market ETF",
    "symbol": "VXF"
  },
  {
    "name": "NASDAQ 100 Volatility",
    "symbol": "VXN"
  },
  {
    "name": "Vanguard Total International Stock ETF",
    "symbol": "VXUS"
  },
  {
    "name": "iPath Series B S&P 500 VIX Short-Term Futures ETN",
    "symbol": "VXX"
  },
  {
    "name": "iPath Series B S&P 500 VIX Mid-Term Futures ETN",
    "symbol": "VXZ"
  },
  {
    "name": "Voyager Therapeutics",
    "symbol": "VYGR"
  },
  {
    "name": "INVERSE VIX SHORT-TERM FUTURES ETNS DUE MARCH 22, 2045",
    "symbol": "VYLD"
  },
  {
    "name": "Vanguard High Dividend Yield ETF",
    "symbol": "VYM"
  },
  {
    "name": "Vanguard International High Dividend Yield ETF",
    "symbol": "VYMI"
  },
  {
    "name": "VYNE Therapeutics Inc.",
    "symbol": "VYNE"
  },
  {
    "name": "NCR Voyix Corporation",
    "symbol": "VYX"
  },
  {
    "name": "Verizon",
    "symbol": "VZ"
  },
  {
    "name": "Vizio Holding Corp.",
    "symbol": "VZIO"
  },
  {
    "name": "Vizsla Silver Corp",
    "symbol": "VZLA"
  },
  {
    "name": "Wayfair",
    "symbol": "W"
  },
  {
    "name": "Westinghouse Air Brake",
    "symbol": "WAB"
  },
  {
    "name": "Westamerica",
    "symbol": "WABC"
  },
  {
    "name": "Western Asset Bond ETF",
    "symbol": "WABF"
  },
  {
    "name": "WaFd",
    "symbol": "WAFD"
  },
  {
    "name": "Washington Federal Inc",
    "symbol": "WAFDP"
  },
  {
    "name": "WAH FU EDUCATION GROUP LTD ",
    "symbol": "WAFU"
  },
  {
    "name": "Top KingWin Ltd.",
    "symbol": "WAI"
  },
  {
    "name": "Western Alliance",
    "symbol": "WAL"
  },
  {
    "name": "Waldencast Acquisition Corp",
    "symbol": "WALD"
  },
  {
    "name": "Waldencast Acquisition Corp. Warrant",
    "symbol": "WALDW"
  },
  {
    "name": "Direxion Daily Consumer Discretionary Bull 3x Shares",
    "symbol": "WANT"
  },
  {
    "name": "U.S. Global Technology and Aerospace & Defense ETF",
    "symbol": "WAR"
  },
  {
    "name": "Warrior Technologies Acquisition Company",
    "symbol": "WARR"
  },
  {
    "name": "Warrior Technologies Acquisition Company",
    "symbol": "WARR.U"
  },
  {
    "name": "Washington",
    "symbol": "WASH"
  },
  {
    "name": "Waters",
    "symbol": "WAT"
  },
  {
    "name": "Energous",
    "symbol": "WATT"
  },
  {
    "name": "Eco Wave Power Global AB (publ)",
    "symbol": "WAVE"
  },
  {
    "name": "Waystar Holding Corp.",
    "symbol": "WAY"
  },
  {
    "name": "Weibo",
    "symbol": "WB"
  },
  {
    "name": "Walgreens Boots Alliance",
    "symbol": "WBA"
  },
  {
    "name": "Warner Bros. Discovery",
    "symbol": "WBD"
  },
  {
    "name": "WBI BullBear Value 3000 ETF",
    "symbol": "WBIF"
  },
  {
    "name": "WBI BullBear Yield 3000 ETF",
    "symbol": "WBIG"
  },
  {
    "name": "WBI BullBear Quality 3000 ETF",
    "symbol": "WBIL"
  },
  {
    "name": "WBI Power Factor High Dividend ETF",
    "symbol": "WBIY"
  },
  {
    "name": "WebMD Health",
    "symbol": "WBMD"
  },
  {
    "name": "Western Asset Total Return ETF",
    "symbol": "WBND"
  },
  {
    "name": "Webster",
    "symbol": "WBS"
  },
  {
    "name": "WEBTOON Entertainment Inc.",
    "symbol": "WBTN"
  },
  {
    "name": "WEBUY GLOBAL LTD.",
    "symbol": "WBUY"
  },
  {
    "name": "Wallbox Inc.",
    "symbol": "WBX"
  },
  {
    "name": "Wallbox Inc. WTS 2026/12/31 11.5C",
    "symbol": "WBX.WS"
  },
  {
    "name": "WisdomTree Cybersecurity Fund",
    "symbol": "WCBR"
  },
  {
    "name": "Wesco International Inc",
    "symbol": "WCC"
  },
  {
    "name": "HYPATIA WOMEN CEO ETF",
    "symbol": "WCEO"
  },
  {
    "name": "WisdomTree Cloud Computing Fund",
    "symbol": "WCLD"
  },
  {
    "name": "First Trust WCM Developing World Equity ETF",
    "symbol": "WCME"
  },
  {
    "name": "First Trust WCM International Equity ETF",
    "symbol": "WCMI"
  },
  {
    "name": "Waste Connections",
    "symbol": "WCN"
  },
  {
    "name": "Wellchange Holdings",
    "symbol": "WCT"
  },
  {
    "name": "Walker & Dunlop",
    "symbol": "WD"
  },
  {
    "name": "Workday",
    "symbol": "WDAY"
  },
  {
    "name": "Western Digital",
    "symbol": "WDC"
  },
  {
    "name": "Western Digital Corp",
    "symbol": "WDCVV"
  },
  {
    "name": "WisdomTree Europe Defense Fund",
    "symbol": "WDEF"
  },
  {
    "name": "WD-40",
    "symbol": "WDFC"
  },
  {
    "name": "Waterdrop Inc.",
    "symbol": "WDH"
  },
  {
    "name": "Western Asset Diversified Income Fund",
    "symbol": "WDI"
  },
  {
    "name": "SPDR S&P Global Dividend ETF",
    "symbol": "WDIV"
  },
  {
    "name": "WisdomTree BioRevolution Fund",
    "symbol": "WDNA"
  },
  {
    "name": "Woodside Energy Group Ltd",
    "symbol": "WDS"
  },
  {
    "name": "Defiance S&P 500 Enhanced Options & 0DTE Income ETF",
    "symbol": "WDTE"
  },
  {
    "name": "Western Asset Premier Bond Fund",
    "symbol": "WEA"
  },
  {
    "name": "Teucrium Wheat Fund",
    "symbol": "WEAT"
  },
  {
    "name": "Weave Communications, Inc",
    "symbol": "WEAV"
  },
  {
    "name": "Direxion Daily Dow Jones Internet Bull 3x Shares",
    "symbol": "WEBL"
  },
  {
    "name": "Direxion Daily Dow Jones Internet Bear 3x Shares",
    "symbol": "WEBS"
  },
  {
    "name": "WEC Energy Group Inc",
    "symbol": "WEC"
  },
  {
    "name": "Roundhill Cannabis ETF",
    "symbol": "WEED"
  },
  {
    "name": "Westwood Salient Enhanced Energy Income ETF",
    "symbol": "WEEI"
  },
  {
    "name": "Roundhill Weekly T-Bill ETF",
    "symbol": "WEEK"
  },
  {
    "name": "Peerless Option Income Wheel Etf",
    "symbol": "WEEL"
  },
  {
    "name": "Integrated Wellness Acquisition Corp C/WTS 31/10/2028 (TO PUR COM CLASS A)",
    "symbol": "WEL.WS"
  },
  {
    "name": "WELLTOWER OP LLC",
    "symbol": "WELL"
  },
  {
    "name": "Wendy's",
    "symbol": "WEN"
  },
  {
    "name": "ANEW MEDICAL INC C/WTS 21/06/2029 (TO PUR COM)",
    "symbol": "WENAW"
  },
  {
    "name": "WEN ACQUISITION CORP",
    "symbol": "WENN"
  },
  {
    "name": "WEN Acquisition Corp.",
    "symbol": "WENNU"
  },
  {
    "name": "WEN ACQUISITION CORP C/WTS 16/05/2025(TO PUR COM)",
    "symbol": "WENNW"
  },
  {
    "name": "Werner Enterprises",
    "symbol": "WERN"
  },
  {
    "name": "Western Midstream Operating, LP.",
    "symbol": "WES"
  },
  {
    "name": "Westrock Coffee",
    "symbol": "WEST"
  },
  {
    "name": "Westrock Coffee Warrant",
    "symbol": "WESTW"
  },
  {
    "name": "Wetouch Technology",
    "symbol": "WETH"
  },
  {
    "name": "Webus International Limited",
    "symbol": "WETO"
  },
  {
    "name": "WEX Inc",
    "symbol": "WEX"
  },
  {
    "name": "Weyco",
    "symbol": "WEYS"
  },
  {
    "name": "Woori Bank",
    "symbol": "WF"
  },
  {
    "name": "Wells Fargo",
    "symbol": "WFC"
  },
  {
    "name": "WHERE FOOD COMES FROM INC",
    "symbol": "WFCF"
  },
  {
    "name": "WF Holding Ltd.",
    "symbol": "WFF"
  },
  {
    "name": "West Fraser Timber Co Ltd",
    "symbol": "WFG"
  },
  {
    "name": "Direxion Work From Home ETF",
    "symbol": "WFH"
  },
  {
    "name": "Weatherford International PLC",
    "symbol": "WFRD"
  },
  {
    "name": "Valkyrie Bitcoin Miners ETF",
    "symbol": "WGMI"
  },
  {
    "name": "Winnebago",
    "symbol": "WGO"
  },
  {
    "name": "Wellgistics Health Inc.",
    "symbol": "WGRX"
  },
  {
    "name": "GeneDx Holdings",
    "symbol": "WGS"
  },
  {
    "name": "GENEDX HOLDINGS CORP C/WTS 22/07/2026 (TO PUR COM)",
    "symbol": "WGSWW"
  },
  {
    "name": "Wyndham Hotels & Resorts Inc",
    "symbol": "WH"
  },
  {
    "name": "Cactus Inc.",
    "symbol": "WHD"
  },
  {
    "name": "WhiteHorse Finance",
    "symbol": "WHF"
  },
  {
    "name": "WHITEHORSE FINANCE INC 7.875% NOTES 15/09/2028 USD 25",
    "symbol": "WHFCL"
  },
  {
    "name": "Westwood",
    "symbol": "WHG"
  },
  {
    "name": "Wheeler Real Estate Investment",
    "symbol": "WHLR"
  },
  {
    "name": "Wheeler Real Estate Investment Trust, Inc. Series D Cumulative Preferred Stock",
    "symbol": "WHLRD"
  },
  {
    "name": "Wheeler Real Estate Investment Trust Inc",
    "symbol": "WHLRL"
  },
  {
    "name": "Wheeler Real Estate Investment",
    "symbol": "WHLRP"
  },
  {
    "name": "Whirlpool",
    "symbol": "WHR"
  },
  {
    "name": "2X WHEAT ETF",
    "symbol": "WHTX"
  },
  {
    "name": "Whitehawk Therapeutics, Inc.",
    "symbol": "WHWK"
  },
  {
    "name": "WESTERN ASSET INFLATION-LINKED",
    "symbol": "WIA"
  },
  {
    "name": "G. Willi-Food",
    "symbol": "WILC"
  },
  {
    "name": "VistaShares Animal Spirits Daily 2X Strategy ETF",
    "symbol": "WILD"
  },
  {
    "name": "WiMi Hologram Cloud",
    "symbol": "WIMI"
  },
  {
    "name": "Garden Stage Ltd.",
    "symbol": "WIN"
  },
  {
    "name": "Winmark",
    "symbol": "WINA"
  },
  {
    "name": "Western Asset Short Duration Income ETF",
    "symbol": "WINC"
  },
  {
    "name": "Wingstop",
    "symbol": "WING"
  },
  {
    "name": "Harbor Long-Term Growers ETF",
    "symbol": "WINN"
  },
  {
    "name": "Windtree Therapeutics, Inc.",
    "symbol": "WINT"
  },
  {
    "name": "SPDR FTSE International Government Inflation-Protected Bond ETF",
    "symbol": "WIP"
  },
  {
    "name": "THEMES GENERATIVE ARTIFICIAL INTELLIGENCE ETF",
    "symbol": "WISE"
  },
  {
    "name": "Wipro Limited",
    "symbol": "WIT"
  },
  {
    "name": "Western Asset/Claymore Inflation-Linked Opportunities & Income Fund",
    "symbol": "WIW"
  },
  {
    "name": "Wix.com",
    "symbol": "WIX"
  },
  {
    "name": "Workiva",
    "symbol": "WK"
  },
  {
    "name": "World Kinect",
    "symbol": "WKC"
  },
  {
    "name": "Wisekey International Holding AG",
    "symbol": "WKEY"
  },
  {
    "name": "Workhorse",
    "symbol": "WKHS"
  },
  {
    "name": "Worksport Ltd",
    "symbol": "WKSP"
  },
  {
    "name": "WORKSPORT LTD C/WTS 06/08/2024 (TO PUR COM)",
    "symbol": "WKSPW"
  },
  {
    "name": "Willow Lane Acquisition Corp",
    "symbol": "WLAC"
  },
  {
    "name": "Willow Lane Acquisition Corp.",
    "symbol": "WLACU"
  },
  {
    "name": "WILLOW LANE ACQUISITION CORP C/WTS 29/10/2029 (TO PUR ORD)",
    "symbol": "WLACW"
  },
  {
    "name": "Willdan",
    "symbol": "WLDN"
  },
  {
    "name": "Affinity World Leaders Equity ETF",
    "symbol": "WLDR"
  },
  {
    "name": "Wearable Devices Ltd.",
    "symbol": "WLDS"
  },
  {
    "name": "WEARABLE DEVICES LTD C/WTS 29/04/2027(TO PUR COM)",
    "symbol": "WLDSW"
  },
  {
    "name": "Willis Lease Finance",
    "symbol": "WLFC"
  },
  {
    "name": "Wang & Lee Group",
    "symbol": "WLGS"
  },
  {
    "name": "Westlake Chemical",
    "symbol": "WLK"
  },
  {
    "name": "Westlake Chemical Partners LP",
    "symbol": "WLKP"
  },
  {
    "name": "WealthTrust DBS Long Term Growth ETF",
    "symbol": "WLTG"
  },
  {
    "name": "John Wiley & Sons",
    "symbol": "WLY"
  },
  {
    "name": "John Wiley & Sons Inc.",
    "symbol": "WLYB"
  },
  {
    "name": "Waste Management",
    "symbol": "WM"
  },
  {
    "name": "Williams",
    "symbol": "WMB"
  },
  {
    "name": "Warner Music Group Corp.",
    "symbol": "WMG"
  },
  {
    "name": "Weis Markets",
    "symbol": "WMK"
  },
  {
    "name": "William Penn Bancorp Inc",
    "symbol": "WMPN"
  },
  {
    "name": "Advanced Drainage",
    "symbol": "WMS"
  },
  {
    "name": "Wal-Mart",
    "symbol": "WMT"
  },
  {
    "name": "Wabash National",
    "symbol": "WNC"
  },
  {
    "name": "Global X Wind Energy ETF",
    "symbol": "WNDY"
  },
  {
    "name": "Western New England Bancorp Inc",
    "symbol": "WNEB"
  },
  {
    "name": "WNS (Holdings)",
    "symbol": "WNS"
  },
  {
    "name": "YieldMax MSTR Short Option Income Strategy ETF",
    "symbol": "WNTR"
  },
  {
    "name": "Meiwu Technology Company Limited",
    "symbol": "WNW"
  },
  {
    "name": "WORK Medical Technology Group, Ltd.",
    "symbol": "WOK"
  },
  {
    "name": "Wolfspeed Inc.",
    "symbol": "WOLF"
  },
  {
    "name": "Impact Shares YWCA Womens Empowerment ETF",
    "symbol": "WOMN"
  },
  {
    "name": "iShares Global Timber & Forestry ETF",
    "symbol": "WOOD"
  },
  {
    "name": "Petco Health and Wellness Company, Inc.",
    "symbol": "WOOF"
  },
  {
    "name": "Worthington",
    "symbol": "WOR"
  },
  {
    "name": "Scworx Corp",
    "symbol": "WORX"
  },
  {
    "name": "Wideopenwest Inc.",
    "symbol": "WOW"
  },
  {
    "name": "W.P. Carey",
    "symbol": "WPC"
  },
  {
    "name": "Wheaton Precious Metals",
    "symbol": "WPM"
  },
  {
    "name": "WPP PLC",
    "symbol": "WPP"
  },
  {
    "name": "Westport Fuel",
    "symbol": "WPRT"
  },
  {
    "name": "Wrap Technologies Inc.",
    "symbol": "WRAP"
  },
  {
    "name": "WR Berkley",
    "symbol": "WRB"
  },
  {
    "name": "Warby Parker Inc.",
    "symbol": "WRBY"
  },
  {
    "name": "WeRide Inc.",
    "symbol": "WRD"
  },
  {
    "name": "World Acceptance",
    "symbol": "WRLD"
  },
  {
    "name": "Western",
    "symbol": "WRN"
  },
  {
    "name": "NYLI Global Equity R&D Leaders ETF",
    "symbol": "WRND"
  },
  {
    "name": "Warrantee Inc.",
    "symbol": "WRNT"
  },
  {
    "name": "WORTHINGTON STEEL INC",
    "symbol": "WS"
  },
  {
    "name": "Wesbanco",
    "symbol": "WSBC"
  },
  {
    "name": "Wesbanco Inc",
    "symbol": "WSBCP"
  },
  {
    "name": "Waterstone",
    "symbol": "WSBF"
  },
  {
    "name": "Winchester Bancorp Inc",
    "symbol": "WSBK"
  },
  {
    "name": "WillScot Corporation",
    "symbol": "WSC"
  },
  {
    "name": "WSFS Financial Corp",
    "symbol": "WSFS"
  },
  {
    "name": "Williams-Sonoma",
    "symbol": "WSM"
  },
  {
    "name": "Williamsville Sears Management, Inc.",
    "symbol": "WSML"
  },
  {
    "name": "Watsco",
    "symbol": "WSO"
  },
  {
    "name": "Watsco",
    "symbol": "WSO.B"
  },
  {
    "name": "Whitestone",
    "symbol": "WSR"
  },
  {
    "name": "West Pharmaceutical",
    "symbol": "WST"
  },
  {
    "name": "WisdomTree Investments",
    "symbol": "WT"
  },
  {
    "name": "WisdomTree Artificial Intelligence and Innovation Fund",
    "symbol": "WTAI"
  },
  {
    "name": "West Bancorporation Inc",
    "symbol": "WTBA"
  },
  {
    "name": "WISDOMTREE BIANCO TOTAL RETURN FUND",
    "symbol": "WTBN"
  },
  {
    "name": "Waton Financial Limited",
    "symbol": "WTF"
  },
  {
    "name": "Wintrust",
    "symbol": "WTFC"
  },
  {
    "name": "Wintrust",
    "symbol": "WTFCM"
  },
  {
    "name": "WINTRUST FINANCIAL CORP DEP SHS REPSTG 1/1000TH PERP PFD SER F",
    "symbol": "WTFCN"
  },
  {
    "name": "Wintrust Financial Corp",
    "symbol": "WTFCP"
  },
  {
    "name": "Wintergreen Acquisition Corp",
    "symbol": "WTG"
  },
  {
    "name": "Wintergreen Acquisition Corp",
    "symbol": "WTGUR"
  },
  {
    "name": "Wintergreen Acquisition Corp.",
    "symbol": "WTGUU"
  },
  {
    "name": "W&T Offshore",
    "symbol": "WTI"
  },
  {
    "name": "MICROSECTORS ENERGY -3X INVERSE LEVERAGED ETN",
    "symbol": "WTID"
  },
  {
    "name": "WisdomTree Inflation Plus Fund",
    "symbol": "WTIP"
  },
  {
    "name": "MICROSECTORS ENERGY 3X LEVERAGED ETN",
    "symbol": "WTIU"
  },
  {
    "name": "White Mountains Insurance",
    "symbol": "WTM"
  },
  {
    "name": "WisdomTree Managed Futures Strategy Fund",
    "symbol": "WTMF"
  },
  {
    "name": "WisdomTree Core Laddered Municipal Fund",
    "symbol": "WTMU"
  },
  {
    "name": "WisdomTree High Income Laddered Municipal Fund",
    "symbol": "WTMY"
  },
  {
    "name": "UTime Limited",
    "symbol": "WTO"
  },
  {
    "name": "WisdomTree Equity Premium Income Fund",
    "symbol": "WTPI"
  },
  {
    "name": "WisdomTree New Economy Real Estate Fund",
    "symbol": "WTRE"
  },
  {
    "name": "Essential Utilities, Inc.",
    "symbol": "WTRG"
  },
  {
    "name": "Watts Water",
    "symbol": "WTS"
  },
  {
    "name": "Wireless Telecom",
    "symbol": "WTT"
  },
  {
    "name": "SELECT WATER SOLUTIONS INC",
    "symbol": "WTTR"
  },
  {
    "name": "WisdomTree U.S. Value Fund",
    "symbol": "WTV"
  },
  {
    "name": "Willis Towers Watson Public Limited Company",
    "symbol": "WTW"
  },
  {
    "name": "Western Union",
    "symbol": "WU"
  },
  {
    "name": "AXS Esoterica NextG Economy ETF",
    "symbol": "WUGI"
  },
  {
    "name": "TeraWulf Inc.",
    "symbol": "WULF"
  },
  {
    "name": "WAVE Life Sciences",
    "symbol": "WVE"
  },
  {
    "name": "Willamette Valley Vineyards",
    "symbol": "WVVI"
  },
  {
    "name": "Willamette Valley Vineyards",
    "symbol": "WVVIP"
  },
  {
    "name": "WW International, Inc.",
    "symbol": "WW"
  },
  {
    "name": "Woodward",
    "symbol": "WWD"
  },
  {
    "name": "Inspire International ETF",
    "symbol": "WWJD"
  },
  {
    "name": "Westwater Resources Inc",
    "symbol": "WWR"
  },
  {
    "name": "Wolverine World Wide",
    "symbol": "WWW"
  },
  {
    "name": "Teucrium 2x Daily Wheat ETF",
    "symbol": "WXET"
  },
  {
    "name": "WF International",
    "symbol": "WXM"
  },
  {
    "name": "Wuxin Technology Holdings, Inc.",
    "symbol": "WXT"
  },
  {
    "name": "Weyerhaeuser",
    "symbol": "WY"
  },
  {
    "name": "Wing Yip Food Holdings Group Limited",
    "symbol": "WYHG"
  },
  {
    "name": "Wynn",
    "symbol": "WYNN"
  },
  {
    "name": "WidePoint",
    "symbol": "WYY"
  },
  {
    "name": "OPPORTUNISTIC TRADER ETF",
    "symbol": "WZRD"
  },
  {
    "name": "U.S. Steel",
    "symbol": "X"
  },
  {
    "name": "Longevity Health Holdings, Inc.",
    "symbol": "XAGE"
  },
  {
    "name": "Longevity Health Holdings, Inc.",
    "symbol": "XAGEW"
  },
  {
    "name": "Beyond Air, Inc.",
    "symbol": "XAIR"
  },
  {
    "name": "Xtrackers Artificial Intelligence and Big Data ETF",
    "symbol": "XAIX"
  },
  {
    "name": "FT Vest U.S. Equity Enhance & Moderate Buffer ETF - April",
    "symbol": "XAPR"
  },
  {
    "name": "SPDR S&P Aerospace & Defense ETF",
    "symbol": "XAR"
  },
  {
    "name": "FT Vest U.S. Equity Enhance & Moderate Buffer ETF - August",
    "symbol": "XAUG"
  },
  {
    "name": "BondBloxx B Rated USD High Yield Corporate Bond ETF",
    "symbol": "XB"
  },
  {
    "name": "Innovator U.S. Equity Accelerated 9 Buffer ETF - April",
    "symbol": "XBAP"
  },
  {
    "name": "BondBloxx BB Rated USD High Yield Corporate Bond ETF",
    "symbol": "XBB"
  },
  {
    "name": "Spdr S&P Biotech Etf",
    "symbol": "XBI"
  },
  {
    "name": "US Treasury 6 Month Bill ETF",
    "symbol": "XBIL"
  },
  {
    "name": "Xenetic Biosciences Inc",
    "symbol": "XBIO"
  },
  {
    "name": "Xenetic Biosciences Equity Warrants Exp 19 Jul 2024",
    "symbol": "XBIOW"
  },
  {
    "name": "XBiotech",
    "symbol": "XBIT"
  },
  {
    "name": "Innovator U.S. Equity Accelerated 9 Buffer ETF - January",
    "symbol": "XBJA"
  },
  {
    "name": "Innovator U.S. Equity Accelerated 9 Buffer ETF - JULY",
    "symbol": "XBJL"
  },
  {
    "name": "Innovator U.S. Equity Accelerated 9 Buffer ETF - October",
    "symbol": "XBOC"
  },
  {
    "name": "XBP Europe Holdings, Inc.",
    "symbol": "XBP"
  },
  {
    "name": "XBP EUROPE HLDGS INC C/WTS (TO PUR COM)",
    "symbol": "XBPEW"
  },
  {
    "name": "GraniteShares YieldBOOST Bitcoin ETF",
    "symbol": "XBTY"
  },
  {
    "name": "WisdomTree Emerging Markets ex-China Fund",
    "symbol": "XC"
  },
  {
    "name": "BondBloxx CCC Rated USD High Yield Corporate Bond ETF",
    "symbol": "XCCC"
  },
  {
    "name": "Columbia EM Core ex-China ETF",
    "symbol": "XCEM"
  },
  {
    "name": "XCHG Limited",
    "symbol": "XCH"
  },
  {
    "name": "Global X S&P 500 Collar 95-110 ETF",
    "symbol": "XCLR"
  },
  {
    "name": "Spdr S&P Emerging Markets EX-China Etf",
    "symbol": "XCNY"
  },
  {
    "name": "FUNDX ETF",
    "symbol": "XCOR"
  },
  {
    "name": "Exicure, Inc.",
    "symbol": "XCUR"
  },
  {
    "name": "Franklin Exponential Data ETF",
    "symbol": "XDAT"
  },
  {
    "name": "FT Vest U.S. Equity Enhance & Moderate Buffer ETF - December",
    "symbol": "XDEC"
  },
  {
    "name": "Roundhill S&P 500 No Dividend Target ETF",
    "symbol": "XDIV"
  },
  {
    "name": "Innovator U.S. Equity Accelerated ETF - October",
    "symbol": "XDOC"
  },
  {
    "name": "Innovator Growth Accelerated ETF - Quarterly",
    "symbol": "XDQQ"
  },
  {
    "name": "Innovator U.S. Equity Accelerated ETF - Quarterly",
    "symbol": "XDSQ"
  },
  {
    "name": "Roundhill S&P 500 0DTE Covered Call Strategy ETF",
    "symbol": "XDTE"
  },
  {
    "name": "Cimarex",
    "symbol": "XEC"
  },
  {
    "name": "Xcel Energy",
    "symbol": "XEL"
  },
  {
    "name": "Xcel",
    "symbol": "XELB"
  },
  {
    "name": "BondBloxx JP Morgan USD Emerging Markets 1-10 Year Bond ETF",
    "symbol": "XEMD"
  },
  {
    "name": "Xenon Pharmaceuticals",
    "symbol": "XENE"
  },
  {
    "name": "Xeris Pharmaceuticals Inc",
    "symbol": "XERS"
  },
  {
    "name": "SPDR S&P Oil & Gas Equipment & Services ETF",
    "symbol": "XES"
  },
  {
    "name": "FT VEST U.S. EQUITY ENHANCE & MODERATE BUFFER ETF - FEBRUARY",
    "symbol": "XFEB"
  },
  {
    "name": "Bondbloxx Bloomberg Five Year Target Duration US Treasury ETF",
    "symbol": "XFIV"
  },
  {
    "name": "F/m Opportunistic Income ETF",
    "symbol": "XFIX"
  },
  {
    "name": "XAI Octagon Floating Rate & Alternative Income Term Trust",
    "symbol": "XFLT"
  },
  {
    "name": "FundX Flexible ETF",
    "symbol": "XFLX"
  },
  {
    "name": "X4 Pharmaceuticals Inc",
    "symbol": "XFOR"
  },
  {
    "name": "GenEmbryomics Limited",
    "symbol": "XGEN"
  },
  {
    "name": "Exagen",
    "symbol": "XGN"
  },
  {
    "name": "SPDR S&P Homebuilders ETF",
    "symbol": "XHB"
  },
  {
    "name": "SPDR S&P Health Care Equipment ETF",
    "symbol": "XHE"
  },
  {
    "name": "XChange TEC",
    "symbol": "XHG"
  },
  {
    "name": "TEN Holdings, Inc.",
    "symbol": "XHLD"
  },
  {
    "name": "Bondbloxx Bloomberg Six Month Target Duration US Treasury ETF",
    "symbol": "XHLF"
  },
  {
    "name": "Xenia",
    "symbol": "XHR"
  },
  {
    "name": "SPDR S&P Health Care Services ETF",
    "symbol": "XHS"
  },
  {
    "name": "BondBloxx USD High Yield Bond Consumer Cyclicals Sector ETF",
    "symbol": "XHYC"
  },
  {
    "name": "BondBloxx USD High Yield Bond Consumer Non-Cyclicals Sector ETF",
    "symbol": "XHYD"
  },
  {
    "name": "BondBloxx USD High Yield Bond Energy Sector ETF",
    "symbol": "XHYE"
  },
  {
    "name": "BondBloxx USD High Yield Bond Financial & REIT Sector ETF",
    "symbol": "XHYF"
  },
  {
    "name": "BondBloxx USD High Yield Bond Healthcare Sector ETF",
    "symbol": "XHYH"
  },
  {
    "name": "BondBloxx USD High Yield Bond Industrial Sector ETF",
    "symbol": "XHYI"
  },
  {
    "name": "BondBloxx USD High Yield Bond Telecom, Media & Technology Sector ETF",
    "symbol": "XHYT"
  },
  {
    "name": "FT Vest U.S. Equity Buffer & Premium Income ETF - December",
    "symbol": "XIDE"
  },
  {
    "name": "Franklin International Dividend Multiplier Index ETF",
    "symbol": "XIDV"
  },
  {
    "name": "XPLR Infrastructure, LP",
    "symbol": "XIFR"
  },
  {
    "name": "FT Vest U.S. Equity Buffer & Premium Income ETF - June",
    "symbol": "XIJN"
  },
  {
    "name": "Ximalaya",
    "symbol": "XIMA"
  },
  {
    "name": "FT Vest U.S. Equity Buffer & Premium Income ETF - March",
    "symbol": "XIMR"
  },
  {
    "name": "Xinyuan Real Estate",
    "symbol": "XIN"
  },
  {
    "name": "FT Vest U.S. Equity Buffer & Premium Income ETF - September",
    "symbol": "XISE"
  },
  {
    "name": "SPDR FactSet Innovative Technology ETF",
    "symbol": "XITK"
  },
  {
    "name": "FT Vest U.S. Equity Enhance & Moderate Buffer ETF - January",
    "symbol": "XJAN"
  },
  {
    "name": "XJET, Ltd.",
    "symbol": "XJET"
  },
  {
    "name": "iShares ESG Select Screened S&P Mid-Cap ETF",
    "symbol": "XJH"
  },
  {
    "name": "iShares ESG Select Screened S&P Small-Cap ETF",
    "symbol": "XJR"
  },
  {
    "name": "FT Vest U.S. Equity Enhance & Moderate Buffer ETF - July",
    "symbol": "XJUL"
  },
  {
    "name": "FT Vest U.S. Equity Enhance & Moderate Buffer ETF - June",
    "symbol": "XJUN"
  },
  {
    "name": "Materials Select Sector SPDR Fund",
    "symbol": "XLB"
  },
  {
    "name": "Communication Services Select Sector SPDR Fund",
    "symbol": "XLC"
  },
  {
    "name": "Energy Select Sector SPDR Fund",
    "symbol": "XLE"
  },
  {
    "name": "Financial Select Sector SPDR Fund",
    "symbol": "XLF"
  },
  {
    "name": "Invesco S&P 500 Top 50 ETF",
    "symbol": "XLG"
  },
  {
    "name": "Industrial Select Sector SPDR Fund",
    "symbol": "XLI"
  },
  {
    "name": "Technology Select Sector SPDR Fund",
    "symbol": "XLK"
  },
  {
    "name": "XILIO THERAPEUTICS, INC.",
    "symbol": "XLO"
  },
  {
    "name": "Consumer Staples Select Sector SPDR Fund",
    "symbol": "XLP"
  },
  {
    "name": "Real Estate Select Sector SPDR Fund",
    "symbol": "XLRE"
  },
  {
    "name": "SPDR SSGA US Sector Rotation ETF",
    "symbol": "XLSR"
  },
  {
    "name": "Utilities Select Sector SPDR Fund",
    "symbol": "XLU"
  },
  {
    "name": "Health Care Select Sector SPDR Fund",
    "symbol": "XLV"
  },
  {
    "name": "Consumer Discretionary Select Sector SPDR Fund",
    "symbol": "XLY"
  },
  {
    "name": "Defiance Large Cap ex-Mag 7 ETF",
    "symbol": "XMAG"
  },
  {
    "name": "FT Vest U.S. Equity Enhance & Moderate Buffer ETF - March",
    "symbol": "XMAR"
  },
  {
    "name": "FT Vest U.S. Equity Enhance & Moderate Buffer ETF - May",
    "symbol": "XMAY"
  },
  {
    "name": "SPDR S&P Metals & Mining ETF",
    "symbol": "XME"
  },
  {
    "name": "Invesco S&P MidCap Quality ETF",
    "symbol": "XMHQ"
  },
  {
    "name": "Invesco S&P MidCap Low Volatility ETF",
    "symbol": "XMLV"
  },
  {
    "name": "Invesco S&P MidCap Momentum ETF",
    "symbol": "XMMO"
  },
  {
    "name": "VanEck CEF Muni Income ETF",
    "symbol": "XMPT"
  },
  {
    "name": "Xometry, Inc.",
    "symbol": "XMTR"
  },
  {
    "name": "Invesco S&P MidCap Value with Momentum ETF",
    "symbol": "XMVM"
  },
  {
    "name": "FUNDX AGGRESSIVE ETF",
    "symbol": "XNAV"
  },
  {
    "name": "Xencor",
    "symbol": "XNCR"
  },
  {
    "name": "Xunlei",
    "symbol": "XNET"
  },
  {
    "name": "FT Vest U.S. Equity Enhance & Moderate Buffer ETF - November",
    "symbol": "XNOV"
  },
  {
    "name": "SPDR NYSE Technology ETF",
    "symbol": "XNTK"
  },
  {
    "name": "FT Vest U.S. Equity Enhance & Moderate Buffer ETF - October",
    "symbol": "XOCT"
  },
  {
    "name": "iShares S&P 500 ex S&P 100 ETF",
    "symbol": "XOEF"
  },
  {
    "name": "Extraction Oil & Gas Inc Warrant 2025/01/20 107.64C",
    "symbol": "XOGAW"
  },
  {
    "name": "Extraction Oil & Gas Inc Warrant 2026/01/20 122.32C",
    "symbol": "XOGWT"
  },
  {
    "name": "Exxon Mobil",
    "symbol": "XOM"
  },
  {
    "name": "XOMA Corp",
    "symbol": "XOMA"
  },
  {
    "name": "XOMA Corp",
    "symbol": "XOMAO"
  },
  {
    "name": "XOMA Corp",
    "symbol": "XOMAP"
  },
  {
    "name": "YIELDMAX XOM OPTION INCOME STRATEGY ETF",
    "symbol": "XOMO"
  },
  {
    "name": "Direxion Daily XOM Bull 2X Shares",
    "symbol": "XOMX"
  },
  {
    "name": "Direxion Daily XOM Bear 1X Shares",
    "symbol": "XOMZ"
  },
  {
    "name": "BondBloxx Bloomberg One Year Target Duration US Treasury ETF",
    "symbol": "XONE"
  },
  {
    "name": "Spdr S&P Oil & Gas Exploration & Production Etf",
    "symbol": "XOP"
  },
  {
    "name": "XOS Inc.",
    "symbol": "XOS"
  },
  {
    "name": "XOS Inc. Warrant",
    "symbol": "XOSWW"
  },
  {
    "name": "ERShares Private-Public Crossover ETF",
    "symbol": "XOVR"
  },
  {
    "name": "XP Inc.",
    "symbol": "XP"
  },
  {
    "name": "Roundhill S&P 500 Target 20 Managed Distribution ETF",
    "symbol": "XPAY"
  },
  {
    "name": "XPEL, Inc.",
    "symbol": "XPEL"
  },
  {
    "name": "Xperi Inc",
    "symbol": "XPER"
  },
  {
    "name": "XPeng Inc.",
    "symbol": "XPEV"
  },
  {
    "name": "Spdr S&P Pharmaceuticals Etf",
    "symbol": "XPH"
  },
  {
    "name": "Solitario Exploration & Royalty",
    "symbol": "XPL"
  },
  {
    "name": "First Trust Expanded Technology ETF",
    "symbol": "XPND"
  },
  {
    "name": "XPO Logistics",
    "symbol": "XPO"
  },
  {
    "name": "Xponential Fitness, Inc.",
    "symbol": "XPOF"
  },
  {
    "name": "Expion360 Inc.",
    "symbol": "XPON"
  },
  {
    "name": "ProShares Ultra FTSE China 50",
    "symbol": "XPP"
  },
  {
    "name": "Expro Group Holdings N.V.",
    "symbol": "XPRO"
  },
  {
    "name": "Dentsply Sirona",
    "symbol": "XRAY"
  },
  {
    "name": "Invesco S&P 500 ex-Rate Sensitive Low Volatility ETF",
    "symbol": "XRLV"
  },
  {
    "name": "FundX Conservative ETF",
    "symbol": "XRLX"
  },
  {
    "name": "Global X S&P 500 Risk Managed Income ETF",
    "symbol": "XRMI"
  },
  {
    "name": "XRP ETF",
    "symbol": "XRPI"
  },
  {
    "name": "2x XRP ETF",
    "symbol": "XRPT"
  },
  {
    "name": "SPDR S&P Retail ETF",
    "symbol": "XRT"
  },
  {
    "name": "XORTX Therapeutics Inc.",
    "symbol": "XRTX"
  },
  {
    "name": "Xerox",
    "symbol": "XRX"
  },
  {
    "name": "SPDR S&P Semiconductor ETF",
    "symbol": "XSD"
  },
  {
    "name": "FT Vest U.S. Equity Enhance & Moderate Buffer ETF - September",
    "symbol": "XSEP"
  },
  {
    "name": "Invesco S&P SmallCap High Dividend Low Volatility ETF",
    "symbol": "XSHD"
  },
  {
    "name": "Invesco S&P SmallCap Quality ETF",
    "symbol": "XSHQ"
  },
  {
    "name": "Invesco S&P SmallCap Low Volatility ETF",
    "symbol": "XSLV"
  },
  {
    "name": "Invesco S&P SmallCap Momentum ETF",
    "symbol": "XSMO"
  },
  {
    "name": "WisdomTree Emerging Markets ex-State-Owned Enterprises Fund",
    "symbol": "XSOE"
  },
  {
    "name": "Invesco S&P SmallCap Value with Momentum ETF",
    "symbol": "XSVM"
  },
  {
    "name": "Bondbloxx Bloomberg Seven Year Target Duration US Treasury ETF",
    "symbol": "XSVN"
  },
  {
    "name": "SPDR S&P Software & Services ETF",
    "symbol": "XSW"
  },
  {
    "name": "iShares Exponential Technologies ETF",
    "symbol": "XT"
  },
  {
    "name": "Innovator U.S. Equity Accelerated Plus ETF - April",
    "symbol": "XTAP"
  },
  {
    "name": "Bondbloxx Bloomberg Ten Year Target Duration US Treasury ETF",
    "symbol": "XTEN"
  },
  {
    "name": "XTI Aerospace, Inc.",
    "symbol": "XTIA"
  },
  {
    "name": "Innovator U.S. Equity Accelerated Plus ETF - January",
    "symbol": "XTJA"
  },
  {
    "name": "Innovator U.S. Equity Accelerated PLUS ETF - JULY",
    "symbol": "XTJL"
  },
  {
    "name": "X3 Holdings Co Ltd.",
    "symbol": "XTKG"
  },
  {
    "name": "SPDR S&P Telecom ETF",
    "symbol": "XTL"
  },
  {
    "name": "XTL Biopharmaceuticals",
    "symbol": "XTLB"
  },
  {
    "name": "SPDR S&P Transportation ETF",
    "symbol": "XTN"
  },
  {
    "name": "Xtant Medical",
    "symbol": "XTNT"
  },
  {
    "name": "Innovator U.S. Equity Accelerated Plus ETF - October",
    "symbol": "XTOC"
  },
  {
    "name": "Global X S&P 500 Tail Risk ETF",
    "symbol": "XTR"
  },
  {
    "name": "Bondbloxx Bloomberg Three Year Target Duration US Treasury ETF",
    "symbol": "XTRE"
  },
  {
    "name": "Bondbloxx Bloomberg Two Year Target Duration US Treasury ETF",
    "symbol": "XTWO"
  },
  {
    "name": "Bondbloxx Bloomberg Twenty Year Target Duration US Treasury ETF",
    "symbol": "XTWY"
  },
  {
    "name": "Franklin US Dividend Multiplier Index ETF",
    "symbol": "XUDV"
  },
  {
    "name": "Innovator Uncapped Accelerated U.S. Equity ETF",
    "symbol": "XUSP"
  },
  {
    "name": "SIMPLIFY TARGET 15 DISTRIBUTION ETF",
    "symbol": "XV"
  },
  {
    "name": "Acruence Active Hedge U.S. Equity ETF",
    "symbol": "XVOL"
  },
  {
    "name": "iShares ESG Select Screened S&P 500 ETF",
    "symbol": "XVV"
  },
  {
    "name": "XWELL, Inc.",
    "symbol": "XWEL"
  },
  {
    "name": "Direxion Daily MSCI Emerging Markets ex China Bull 2X Shares",
    "symbol": "XXCH"
  },
  {
    "name": "22nd Century",
    "symbol": "XXII"
  },
  {
    "name": "Teucrium 2x Long Daily XRP ETF",
    "symbol": "XXRP"
  },
  {
    "name": "X Financial",
    "symbol": "XYF"
  },
  {
    "name": "Xylem",
    "symbol": "XYL"
  },
  {
    "name": "Global X S&P 500 Covered Call ETF",
    "symbol": "XYLD"
  },
  {
    "name": "S&P 500 Covered Call & Growth ETF",
    "symbol": "XYLG"
  },
  {
    "name": "Xylo Technologies",
    "symbol": "XYLO"
  },
  {
    "name": "Block, Inc.",
    "symbol": "XYZ"
  },
  {
    "name": "Leverage Shares 2X Long XYZ Daily ETF",
    "symbol": "XYZG"
  },
  {
    "name": "YIELDMAX XYZ OPTION INCOME STRATEGY ETF",
    "symbol": "XYZY"
  },
  {
    "name": "Alleghany",
    "symbol": "Y"
  },
  {
    "name": "Youxin Technology Ltd",
    "symbol": "YAAS"
  },
  {
    "name": "Yalla Group",
    "symbol": "YALA"
  },
  {
    "name": "God Bless America ETF",
    "symbol": "YALL"
  },
  {
    "name": "Direxion Daily FTSE China Bear 3X Shares",
    "symbol": "YANG"
  },
  {
    "name": "Yuanbao Inc.",
    "symbol": "YB"
  },
  {
    "name": "YieldMax Bitcoin Option Income ETF",
    "symbol": "YBIT"
  },
  {
    "name": "Roundhill Bitcoin Covered Call Strategy ETF",
    "symbol": "YBTC"
  },
  {
    "name": "cbdMD, Inc.",
    "symbol": "YCBD"
  },
  {
    "name": "ProShares Ultra Yen",
    "symbol": "YCL"
  },
  {
    "name": "ProShares UltraShort Yen",
    "symbol": "YCS"
  },
  {
    "name": "FT Vest International Equity Moderate Buffer ETF - December",
    "symbol": "YDEC"
  },
  {
    "name": "AB ULTRA SHORT INCOME ETF",
    "symbol": "YEAR"
  },
  {
    "name": "Yelp",
    "symbol": "YELP"
  },
  {
    "name": "Roundhill Ether Covered Call Strategy ETF",
    "symbol": "YETH"
  },
  {
    "name": "YETI Holdings Inc.",
    "symbol": "YETI"
  },
  {
    "name": "Yext Inc.",
    "symbol": "YEXT"
  },
  {
    "name": "Indexperts Yield Focused Fixed Income ETF",
    "symbol": "YFFI"
  },
  {
    "name": "Yields For You Income Strategy A ETF",
    "symbol": "YFYA"
  },
  {
    "name": "Simplify Gold Strategy PLUS Income ETF",
    "symbol": "YGLD"
  },
  {
    "name": "MingZhu Logistics Holdings Ltd",
    "symbol": "YGMZ"
  },
  {
    "name": "LQR House Inc.",
    "symbol": "YHC"
  },
  {
    "name": "Yunhong CTI Ltd.",
    "symbol": "YHGJ"
  },
  {
    "name": "YHN Acquisition I Ltd",
    "symbol": "YHNA"
  },
  {
    "name": "YHN Acquisition I Ltd",
    "symbol": "YHNAR"
  },
  {
    "name": "YHN Acquisition I Corp.",
    "symbol": "YHNAU"
  },
  {
    "name": "111 Inc.",
    "symbol": "YI"
  },
  {
    "name": "Planet Image International Limited",
    "symbol": "YIBO"
  },
  {
    "name": "Direxion Daily FTSE China Bull 3X Shares",
    "symbol": "YINN"
  },
  {
    "name": "Yunji",
    "symbol": "YJ"
  },
  {
    "name": "FT Vest International Equity Moderate Buffer ETF - June",
    "symbol": "YJUN"
  },
  {
    "name": "Principal Active High Yield ETF",
    "symbol": "YLD"
  },
  {
    "name": "ClearBridge Dividend Strategy ESG ETF",
    "symbol": "YLDE"
  },
  {
    "name": "Y-mAbs Therapeutics, Inc.",
    "symbol": "YMAB"
  },
  {
    "name": "YieldMax Magnificent 7 Fund of Option Income ETF",
    "symbol": "YMAG"
  },
  {
    "name": "FT Vest International Equity Moderate Buffer ETF - March",
    "symbol": "YMAR"
  },
  {
    "name": "J-Star Holding Co., Ltd.",
    "symbol": "YMAT"
  },
  {
    "name": "YieldMax Universe Fund of Option Income ETF",
    "symbol": "YMAX"
  },
  {
    "name": "FULL TRUCK ALLIANC SPON ADS EACH REP 20 ORD SHS CL A",
    "symbol": "YMM"
  },
  {
    "name": "Yimutian Inc.",
    "symbol": "YMT"
  },
  {
    "name": "Horizon Digital Frontier ETF",
    "symbol": "YNOT"
  },
  {
    "name": "YOKE CORE ETF",
    "symbol": "YOKE"
  },
  {
    "name": "AdvisorShares Pure Cannabis ETF",
    "symbol": "YOLO"
  },
  {
    "name": "Yorkville Acquisition Corp",
    "symbol": "YORK"
  },
  {
    "name": "Yorkville Acquisition Corp.",
    "symbol": "YORKU"
  },
  {
    "name": "YORKVILLE ACQUISITION CORP. C/WTS 06/06/2030 (TO PUR COM)",
    "symbol": "YORKW"
  },
  {
    "name": "York Water",
    "symbol": "YORW"
  },
  {
    "name": "Yoshiharu Global Co.",
    "symbol": "YOSH"
  },
  {
    "name": "Clear Secure, Inc.",
    "symbol": "YOU"
  },
  {
    "name": "Youlife Group Inc",
    "symbol": "YOUL"
  },
  {
    "name": "YPF SA",
    "symbol": "YPF"
  },
  {
    "name": "Arrow Reverse Cap 500 ETF.",
    "symbol": "YPS"
  },
  {
    "name": "17 Education & Technology Group Inc.",
    "symbol": "YQ"
  },
  {
    "name": "TIDAL TRUST II YIELDMAX SHORT N100 OPT INCM STRTGY ETF",
    "symbol": "YQQQ"
  },
  {
    "name": "Yiren Digital",
    "symbol": "YRD"
  },
  {
    "name": "FT Vest International Equity Buffer ETF - September",
    "symbol": "YSEP"
  },
  {
    "name": "Yatsen Holding Limited",
    "symbol": "YSG"
  },
  {
    "name": "GraniteShares YieldBOOST SPY ETF",
    "symbol": "YSPY"
  },
  {
    "name": "YSX Tech. Co, Ltd",
    "symbol": "YSXT"
  },
  {
    "name": "Yatra Online, Inc.",
    "symbol": "YTRA"
  },
  {
    "name": "Yum",
    "symbol": "YUM"
  },
  {
    "name": "Yum China Holdings, Inc.",
    "symbol": "YUMC"
  },
  {
    "name": "ProShares Short FTSE China 50",
    "symbol": "YXI"
  },
  {
    "name": "YX Asset Recovery Ltd",
    "symbol": "YXR"
  },
  {
    "name": "YXT.COM GROUP HOLDING LIMITED",
    "symbol": "YXT"
  },
  {
    "name": "Connexa Sports Technologies Inc.",
    "symbol": "YYAI"
  },
  {
    "name": "YY Group Holding Limited",
    "symbol": "YYGH"
  },
  {
    "name": "Amplify High Income ETF",
    "symbol": "YYY"
  },
  {
    "name": "Zillow",
    "symbol": "Z"
  },
  {
    "name": "INNOVATOR U.S. EQUITY 10 BUFFER ETF - QUARTERLY",
    "symbol": "ZALT"
  },
  {
    "name": "Global X U.S. Electrification ETF",
    "symbol": "ZAP"
  },
  {
    "name": "ZAPP ELECTRIC VEHICLES GROUP LTD C/WTS 28/04/2028 (TO PUR ORD)",
    "symbol": "ZAPPW"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 1 Yr April",
    "symbol": "ZAPR"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 1 Yr August",
    "symbol": "ZAUG"
  },
  {
    "name": "ATIF Holdings Limited",
    "symbol": "ZBAI"
  },
  {
    "name": "Zhibao Technology Inc.",
    "symbol": "ZBAO"
  },
  {
    "name": "Zimmer Biomet",
    "symbol": "ZBH"
  },
  {
    "name": "Zenas BioPharma Inc.",
    "symbol": "ZBIO"
  },
  {
    "name": "Zebra",
    "symbol": "ZBRA"
  },
  {
    "name": "Zhongchao Inc",
    "symbol": "ZCMD"
  },
  {
    "name": "Ziff Davis, Inc",
    "symbol": "ZD"
  },
  {
    "name": "Primega Group Holdings Limited",
    "symbol": "ZDAI"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 1 Yr December",
    "symbol": "ZDEK"
  },
  {
    "name": "Zedge",
    "symbol": "ZDGE"
  },
  {
    "name": "ZIFF DAVIS INC",
    "symbol": "ZDVSV"
  },
  {
    "name": "Zacks Earnings Consistent Portfolio ETF",
    "symbol": "ZECP"
  },
  {
    "name": "ZenaTech, Inc.",
    "symbol": "ZENA"
  },
  {
    "name": "Zenvia Inc.",
    "symbol": "ZENV"
  },
  {
    "name": "Zeo Energy",
    "symbol": "ZEO"
  },
  {
    "name": "ZEO ENERGY CORP C/WTS 14/03/2029 (TO PUR COM)",
    "symbol": "ZEOWW"
  },
  {
    "name": "Zepp Health Corporation",
    "symbol": "ZEPP"
  },
  {
    "name": "Zeta Global Holdings Corp.",
    "symbol": "ZETA"
  },
  {
    "name": "Olympic Steel",
    "symbol": "ZEUS"
  },
  {
    "name": "Lightning eMotors, Inc. Warrant  2027/07/02 11.5C",
    "symbol": "ZEV.WS"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 1 Yr February",
    "symbol": "ZFEB"
  },
  {
    "name": "Zillow",
    "symbol": "ZG"
  },
  {
    "name": "Zentra Group Company Limited",
    "symbol": "ZGM"
  },
  {
    "name": "Ermenegildo Zegna NV",
    "symbol": "ZGN"
  },
  {
    "name": "Zhihu",
    "symbol": "ZH"
  },
  {
    "name": "ZEGA Buy and Hedge ETF",
    "symbol": "ZHDG"
  },
  {
    "name": "The Acquirers Fund",
    "symbol": "ZIG"
  },
  {
    "name": "ZIM Integrated Shipping Services Ltd.",
    "symbol": "ZIM"
  },
  {
    "name": "ZimVie Inc.",
    "symbol": "ZIMV"
  },
  {
    "name": "Zions",
    "symbol": "ZION"
  },
  {
    "name": "Zions 6.95% Fixed to Floating Rate Subordinated Notes",
    "symbol": "ZIONL"
  },
  {
    "name": "Zions Bancorporation NA",
    "symbol": "ZIONO"
  },
  {
    "name": "Zions Bancorporation NA",
    "symbol": "ZIONP"
  },
  {
    "name": "ZipRecruiter Inc.",
    "symbol": "ZIP"
  },
  {
    "name": "STKd 100% UBER & 100% TSLA ETF",
    "symbol": "ZIPP"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 1 Yr January",
    "symbol": "ZJAN"
  },
  {
    "name": "ZJK Industrial Co. Ltd.",
    "symbol": "ZJK"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 1 Yr July",
    "symbol": "ZJUL"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 1 Yr June",
    "symbol": "ZJUN"
  },
  {
    "name": "Jin Medical International Ltd.",
    "symbol": "ZJYL"
  },
  {
    "name": "ZEEKR",
    "symbol": "ZK"
  },
  {
    "name": "ZKH Group Ltd.",
    "symbol": "ZKH"
  },
  {
    "name": "Zk International Group Co. Ltd.",
    "symbol": "ZKIN"
  },
  {
    "name": "Zai Lab Ltd",
    "symbol": "ZLAB"
  },
  {
    "name": "Zalatoris II Acquisition Corp.",
    "symbol": "ZLSWW"
  },
  {
    "name": "Zoom",
    "symbol": "ZM"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 1 Yr March",
    "symbol": "ZMAR"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 1 Yr May",
    "symbol": "ZMAY"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 1 Yr Nov",
    "symbol": "ZNOV"
  },
  {
    "name": "Zentalis Pharmaceuticals, LLC",
    "symbol": "ZNTL"
  },
  {
    "name": "Innovator Equity Defined Protection ETF - 1 Yr October",
    "symbol": "ZOCT"
  },
  {
    "name": "Zoe's Kitchen",
    "symbol": "ZOES"
  },
  {
    "name": "CleanCore Solutions",
    "symbol": "ZONE"
  },
  {
    "name": "Zooz Power Ltd",
    "symbol": "ZOOZ"
  },
  {
    "name": "ZOOZ POWER LTD C/WTS 05/04/2029 (TO PUR COM)",
    "symbol": "ZOOZW"
  },
  {
    "name": "PIMCO 25+ Year Zero Coupon U.S. Treasury Index Exchange-Traded Fund",
    "symbol": "ZROZ"
  },
  {
    "name": "ZEROSPO",
    "symbol": "ZRSP"
  },
  {
    "name": "Zscaler Inc.",
    "symbol": "ZS"
  },
  {
    "name": "USCF SUSTAINABLE BATTERY METALS STRATEGY FUND",
    "symbol": "ZSB"
  },
  {
    "name": "USCF SUSTAINABLE COMMODITY STRATEGY FUND",
    "symbol": "ZSC"
  },
  {
    "name": "Innovator Equity Defined Protection ETF1 Yr September",
    "symbol": "ZSEP"
  },
  {
    "name": "ProShares UltraShort Silver",
    "symbol": "ZSL"
  },
  {
    "name": "zSpace, Inc.",
    "symbol": "ZSPC"
  },
  {
    "name": "X-SQUARE MUNICIPAL INCOME TAX FREE ETF",
    "symbol": "ZTAX"
  },
  {
    "name": "Zentek Ltd",
    "symbol": "ZTEK"
  },
  {
    "name": "F/M 10-YEAR INVESTMENT GRADE CORPORATE BOND ETF",
    "symbol": "ZTEN"
  },
  {
    "name": "ZTO Express Inc.",
    "symbol": "ZTO"
  },
  {
    "name": "F/M High Yield 100 ETF",
    "symbol": "ZTOP"
  },
  {
    "name": "Virtus Total Return Fund Inc.",
    "symbol": "ZTR"
  },
  {
    "name": "F/M 3-YEAR INVESTMENT GRADE CORPORATE BOND ETF",
    "symbol": "ZTRE"
  },
  {
    "name": "Zoetis",
    "symbol": "ZTS"
  },
  {
    "name": "F/M 2-YEAR INVESTMENT GRADE CORPORATE BOND ETF",
    "symbol": "ZTWO"
  },
  {
    "name": "Zumiez",
    "symbol": "ZUMZ"
  },
  {
    "name": "Zuora",
    "symbol": "ZUO"
  },
  {
    "name": "Zura Bio",
    "symbol": "ZURA"
  },
  {
    "name": "ZURA BIO LIMITED C/WTS 20/03/2028 (TO PUR ORD)",
    "symbol": "ZURAW"
  },
  {
    "name": "Zevia PBC",
    "symbol": "ZVIA"
  },
  {
    "name": "VOLATILITY PREMIUM PLUS ETF",
    "symbol": "ZVOL"
  },
  {
    "name": "Zevra Therapeutics",
    "symbol": "ZVRA"
  },
  {
    "name": "NYSE ARCA test stock",
    "symbol": "ZVV"
  },
  {
    "name": "NASDAQ Test Symbol",
    "symbol": "ZVZZT"
  },
  {
    "name": "Zurn Water Solutions",
    "symbol": "ZWS"
  },
  {
    "name": "Zhong Yuan Bio-Technology Holdings Ltd",
    "symbol": "ZYB"
  },
  {
    "name": "Zhengye Biotechnology Holding Limited",
    "symbol": "ZYBT"
  },
  {
    "name": "ZYMEWORKS INC (US)",
    "symbol": "ZYME"
  },
  {
    "name": "Zynex, Inc.",
    "symbol": "ZYXI"
  },
  {
    "name": "Cyber Hornet S&P 500 and Bitcoin 75/25 Strategy ETF",
    "symbol": "ZZZ"
  }
]



def get_symbols() -> List[Dict[str,str]]:
    return stock_list
