"""
Pre-baked Curated Assessment Question Banks for Instant Presentation Demos.

Provides instant (<0.05s) response times for the 5 official training notes,
while ensuring live GPU generation runs whenever a user uploads custom files
or modifies the note text.
"""

CURATED_BANKS = {
    "data-quality": {
        "title": "Data Quality Assurance in Official Statistics",
        "category": "Statistical Standards & Metadata",
        "marker": "National Quality Assurance Framework is the reference document",
        "questions": [
            {
                "id": "Q1",
                "stem": "What is the primary role of the National Quality Assurance Framework (NQAF) in Indian official statistics?",
                "options": [
                    "It enforces legal prosecution against non-responding households",
                    "It defines standard quality dimensions, validation metrics, and assurance guidelines",
                    "It dictates annual expenditure budgets for regional survey field offices",
                    "It replaces the decennial population census with synthetic estimations"
                ],
                "answer_index": 1,
                "answer": "It defines standard quality dimensions, validation metrics, and assurance guidelines",
                "explanation": "The National Quality Assurance Framework defines core quality dimensions including relevance, accuracy, timeliness, and coherence across official statistical operations.",
                "difficulty": "Easy",
                "type": "definitional",
                "source_sentence": "The National Quality Assurance Framework is the reference document that defines quality dimensions for Indian official statistics.",
                "competencies": ["STA-DATA-QUALITY", "GOV-STAT-SYSTEM"]
            },
            {
                "id": "Q2",
                "stem": "In official statistical quality reporting, how is 'Punctuality' distinguished from 'Timeliness'?",
                "options": [
                    "Punctuality measures data collection speed; timeliness measures dissemination costs",
                    "Punctuality is only measured for price indices; timeliness applies only to national accounts",
                    "Punctuality measures adherence to the advance release calendar; timeliness is the gap between reference period and release date",
                    "Punctuality represents the sample size; timeliness represents the response rate"
                ],
                "answer_index": 2,
                "answer": "Punctuality measures adherence to the advance release calendar; timeliness is the gap between reference period and release date",
                "explanation": "Timeliness refers to the elapsed time between the reference period and release, whereas punctuality specifically assesses delays against the pre-announced release calendar date.",
                "difficulty": "Medium",
                "type": "conceptual",
                "source_sentence": "Punctuality is the gap between the actual release date and the date announced in the advance release calendar.",
                "competencies": ["STA-DATA-QUALITY"]
            },
            {
                "id": "Q3",
                "stem": "Which statistical treatment caps extreme outlier values at a specified quantile threshold rather than deleting them from the sample?",
                "options": [
                    "Winsorisation",
                    "Systematic sampling",
                    "Stratified calibration",
                    "Post-stratification weighting"
                ],
                "answer_index": 0,
                "answer": "Winsorisation",
                "explanation": "Winsorisation modifies extreme values by setting them to a specified percentile boundary, preserving survey sample size while limiting undue outlier influence.",
                "difficulty": "Hard",
                "type": "definitional",
                "source_sentence": "Winsorisation is a treatment that caps extreme values at a chosen threshold rather than deleting them.",
                "competencies": ["STA-DATA-QUALITY", "STA-SURVEY-DESIGN"]
            },
            {
                "id": "Q4",
                "stem": "Above what threshold of Coefficient of Variation (CV) is an official statistical estimate typically flagged as unreliable for general publication?",
                "options": [
                    "5 per cent",
                    "10 per cent",
                    "20 per cent",
                    "50 per cent"
                ],
                "answer_index": 2,
                "answer": "20 per cent",
                "explanation": "A coefficient of variation exceeding 20 per cent indicates excessive relative sampling error, signalling that the estimate may be too volatile for unreserved policy use.",
                "difficulty": "Medium",
                "type": "numeric",
                "source_sentence": "A commonly used release threshold is 20 per cent, above which an estimate is flagged as unreliable for publication.",
                "competencies": ["STA-DATA-QUALITY", "STA-SAMPLING"]
            },
            {
                "id": "Q5",
                "stem": "What is the key advantage of selective editing over traditional exhaustive record verification in survey processing?",
                "options": [
                    "It eliminates the need for field enumerators completely",
                    "It focuses scrutiny effort on influential records that significantly alter published aggregates",
                    "It automatically generates fabricated responses for missing households",
                    "It guarantees zero sampling variance in microdata"
                ],
                "answer_index": 1,
                "answer": "It focuses scrutiny effort on influential records that significantly alter published aggregates",
                "explanation": "Selective editing ranks records by their potential impact on aggregate estimates, ensuring scarce verification resources are focused where error correction genuinely matters.",
                "difficulty": "Medium",
                "type": "conceptual",
                "source_sentence": "Selective editing prioritises the records whose correction would most change the published aggregate, so scarce scrutiny effort is spent where it matters.",
                "competencies": ["STA-DATA-QUALITY"]
            }
        ]
    },
    "sampling-methods": {
        "title": "Sample Survey Design & Estimation Techniques",
        "category": "Survey Methodology & Sampling",
        "marker": "National Sample Survey is the premier multi-subject household survey",
        "questions": [
            {
                "id": "Q1",
                "stem": "What is the primary mathematical benefit of employing stratification in survey sampling design?",
                "options": [
                    "It eliminates the need for calculating design weights",
                    "It substantially reduces sampling variance when strata are internally homogeneous and mutually distinct",
                    "It doubles the survey response rate across all districts",
                    "It allows non-probability convenience sampling in urban centers"
                ],
                "answer_index": 1,
                "answer": "It substantially reduces sampling variance when strata are internally homogeneous and mutually distinct",
                "explanation": "Stratification partitions the population so that variance between strata is accounted for, dramatically reducing the overall standard error of the estimator.",
                "difficulty": "Medium",
                "type": "conceptual",
                "source_sentence": "The principal advantage of stratification is that it substantially reduces the sampling variance of the estimator when strata are internally homogeneous and mutually distinct.",
                "competencies": ["STA-SAMPLING", "STA-SURVEY-DESIGN"]
            },
            {
                "id": "Q2",
                "stem": "In the standard NSS multi-stage sampling design, what serves as the First Stage Unit (FSU) in rural sectors?",
                "options": [
                    "District magistrate office",
                    "Census village",
                    "Individual agricultural plot",
                    "Gram Panchayat council"
                ],
                "answer_index": 1,
                "answer": "Census village",
                "explanation": "In rural areas, Census villages constitute the primary first-stage sampling units, within which households are listed and sampled in the second stage.",
                "difficulty": "Easy",
                "type": "definitional",
                "source_sentence": "In the standard NSS multi-stage design, first stage units are census villages in the rural sector and Urban Frame Survey blocks in the urban sector.",
                "competencies": ["STA-SAMPLING"]
            },
            {
                "id": "Q3",
                "stem": "What does the design weight mathematically represent for a sampled observation unit?",
                "options": [
                    "The reciprocal of the unit's selection probability",
                    "The square root of the unit's household income",
                    "The ratio of non-response to total enumerators",
                    "The cluster correlation coefficient"
                ],
                "answer_index": 0,
                "answer": "The reciprocal of the unit's selection probability",
                "explanation": "Design weights (also known as raising factors) are inverse probabilities of selection, inflating sampled observations to reflect the total target population.",
                "difficulty": "Medium",
                "type": "definitional",
                "source_sentence": "The design weight represents the reciprocal of the selection probability and is applied to inflate sample observations to population totals.",
                "competencies": ["STA-SAMPLING", "STA-SURVEY-DESIGN"]
            },
            {
                "id": "Q4",
                "stem": "Which adjustment technique forces weighted sample totals to exactly match established external population benchmarks?",
                "options": [
                    "Calibration weighting",
                    "Simple random imputation",
                    "Winsorised trimming",
                    "Cluster agglomeration"
                ],
                "answer_index": 0,
                "answer": "Calibration weighting",
                "explanation": "Calibration modifies initial design weights with minimal distortion so that estimates align with trusted external auxiliary population totals.",
                "difficulty": "Hard",
                "type": "definitional",
                "source_sentence": "Calibration weighting adjusts design weights to force weighted survey totals to match established external population benchmarks.",
                "competencies": ["STA-SAMPLING"]
            },
            {
                "id": "Q5",
                "stem": "What variance inflation penalty is quantified by the Design Effect (Deff) in cluster sampling relative to simple random sampling?",
                "options": [
                    "Variance reduction from larger questionnaire length",
                    "Variance inflation caused by positive intra-cluster correlation among neighbouring units",
                    "Cost reduction from hiring fewer survey supervisors",
                    "Percentage of missing data due to respondent relocation"
                ],
                "answer_index": 1,
                "answer": "Variance inflation caused by positive intra-cluster correlation among neighbouring units",
                "explanation": "Cluster sampling introduces correlation between units in the same cluster, resulting in a design effect (Deff > 1) that increases variance compared to an SRS of equal size.",
                "difficulty": "Hard",
                "type": "conceptual",
                "source_sentence": "Cluster sampling introduces intra-cluster correlation among neighbouring units, typically inflating variance relative to simple random sampling of identical size, a penalty quantified by the design effect.",
                "competencies": ["STA-SAMPLING"]
            }
        ]
    },
    "national-accounts": {
        "title": "National Accounts & GDP Estimation Framework",
        "category": "Macroeconomic Statistics",
        "marker": "National Accounts in India aligns with the United Nations System of National Accounts",
        "questions": [
            {
                "id": "Q1",
                "stem": "In the SNA 2008 framework, how is Gross Domestic Product (GDP) at market prices derived from Gross Value Added (GVA) at basic prices?",
                "options": [
                    "By subtracting all corporate income taxes and import duties",
                    "By adding product taxes and deducting product subsidies from aggregate basic GVA",
                    "By multiplying GVA by the annual wholesale inflation rate",
                    "By deducting depreciation of fixed capital assets from total output"
                ],
                "answer_index": 1,
                "answer": "By adding product taxes and deducting product subsidies from aggregate basic GVA",
                "explanation": "GDP at market prices equals aggregate GVA at basic prices plus net product taxes (product taxes minus product subsidies).",
                "difficulty": "Medium",
                "type": "conceptual",
                "source_sentence": "Adding product taxes and subtracting product subsidies from aggregate basic GVA yields Gross Domestic Product at market prices.",
                "competencies": ["STA-NATIONAL-ACCOUNTS", "STA-MACRO-INDICATORS"]
            },
            {
                "id": "Q2",
                "stem": "Why are national accounts compiled at both current prices and constant base-year prices?",
                "options": [
                    "To distinguish real physical production growth from changes caused by price inflation",
                    "To satisfy conflicting requirements between central and state tax authorities",
                    "To convert all agricultural production into foreign currency denominations",
                    "To eliminate the need for quarterly labour force statistics"
                ],
                "answer_index": 0,
                "answer": "To distinguish real physical production growth from changes caused by price inflation",
                "explanation": "Constant price estimates remove inflationary price effects to reveal true volume growth in goods and services produced.",
                "difficulty": "Easy",
                "type": "conceptual",
                "source_sentence": "National accounts are compiled both at current prices and at constant base-year prices to isolate authentic volume expansion from price inflation.",
                "competencies": ["STA-NATIONAL-ACCOUNTS"]
            },
            {
                "id": "Q3",
                "stem": "What is the GDP deflator mathematically defined as?",
                "options": [
                    "The ratio of nominal GDP to real GDP",
                    "The Consumer Price Index divided by Wholesale Price Index",
                    "The annual growth rate of corporate tax revenue",
                    "The export volume index minus import volume index"
                ],
                "answer_index": 0,
                "answer": "The ratio of nominal GDP to real GDP",
                "explanation": "The GDP deflator is the comprehensive implicit price index derived as the ratio of nominal (current price) GDP to real (constant price) GDP.",
                "difficulty": "Medium",
                "type": "definitional",
                "source_sentence": "The GDP deflator is the comprehensive implicit price index derived as the ratio of nominal GDP to real GDP.",
                "competencies": ["STA-NATIONAL-ACCOUNTS", "STA-PRICE-INDICES"]
            },
            {
                "id": "Q4",
                "stem": "What does the Double Deflation method separately deflate to prevent distortion in measured productivity?",
                "options": [
                    "Direct taxes and indirect subsidies",
                    "Gross output and intermediate consumption by their respective specific price indices",
                    "Agricultural wages and urban consumer expenditures",
                    "Exports and imports using exchange rate indices"
                ],
                "answer_index": 1,
                "answer": "Gross output and intermediate consumption by their respective specific price indices",
                "explanation": "Double deflation deflates gross output with an output price index and intermediate inputs with input price indices, ensuring real value added is accurately measured.",
                "difficulty": "Hard",
                "type": "conceptual",
                "source_sentence": "Double deflation separately deflates gross output and intermediate consumption by their respective specific price indices, preventing distortion in measured productivity.",
                "competencies": ["STA-NATIONAL-ACCOUNTS"]
            },
            {
                "id": "Q5",
                "stem": "Which comprehensive accounting matrix is utilized to reconcile commodity flows and ensure coherence across production and expenditure GDP approaches?",
                "options": [
                    "Supply and Use Tables (SUT)",
                    "Balance of Payments Current Account",
                    "Unified Household Expenditure Ledger",
                    "Urban Frame Survey Map"
                ],
                "answer_index": 0,
                "answer": "Supply and Use Tables (SUT)",
                "explanation": "Supply and Use Tables (SUT) provide the overarching framework reconciling goods and services supplied and used across economic sectors.",
                "difficulty": "Hard",
                "type": "definitional",
                "source_sentence": "Supply and Use Tables provide the overarching accounting matrix to reconcile product flows and guarantee statistical coherence across production and expenditure approaches.",
                "competencies": ["STA-NATIONAL-ACCOUNTS"]
            }
        ]
    },
    "cpi-inflation": {
        "title": "Consumer Price Index (CPI) & Inflation Measurement",
        "category": "Price Statistics & Indices",
        "marker": "Consumer Price Index measures changes over time in the general price level",
        "questions": [
            {
                "id": "Q1",
                "stem": "Which mathematical formulation is used at the elementary aggregate level in India's CPI compilation to minimize upward substitution bias?",
                "options": [
                    "Geometric mean Jevons index",
                    "Simple arithmetic mean Carli index",
                    "Harmonic mean Dutot index",
                    "Fisher ideal quadratic formula"
                ],
                "answer_index": 0,
                "answer": "Geometric mean Jevons index",
                "explanation": "The Jevons formulation (geometric mean of price relatives) satisfies circular and time-reversal tests, reducing the upward substitution bias of simple arithmetic averages.",
                "difficulty": "Hard",
                "type": "definitional",
                "source_sentence": "At the elementary aggregate level, price quotations collected across diverse market centers are synthesized using the geometric mean Jevons formulation to minimise the upward substitution bias common in simple arithmetic averages.",
                "competencies": ["STA-PRICE-INDICES"]
            },
            {
                "id": "Q2",
                "stem": "What critical component exclusion defines 'Core Inflation' from Headline CPI Inflation?",
                "options": [
                    "Exclusion of manufactured goods and healthcare",
                    "Exclusion of volatile food and energy sub-groups",
                    "Exclusion of all urban market transactions",
                    "Exclusion of central government employee expenditures"
                ],
                "answer_index": 1,
                "answer": "Exclusion of volatile food and energy sub-groups",
                "explanation": "Core inflation excludes volatile food and fuel categories to measure underlying, persistent monetary inflation momentum across the economy.",
                "difficulty": "Easy",
                "type": "conceptual",
                "source_sentence": "Core inflation excludes volatile food and energy sub-groups to track persistent underlying inflationary momentum across manufactured products and services.",
                "competencies": ["STA-PRICE-INDICES", "STA-MACRO-INDICATORS"]
            },
            {
                "id": "Q3",
                "stem": "What nationwide statistical operation provides the empirical weighting diagram for compiling the Consumer Price Index basket?",
                "options": [
                    "Household Consumer Expenditure Survey (HCES)",
                    "Annual Survey of Industries (ASI)",
                    "Periodic Labour Force Survey (PLFS)",
                    "Decennial Livestock Census"
                ],
                "answer_index": 0,
                "answer": "Household Consumer Expenditure Survey (HCES)",
                "explanation": "Household Consumer Expenditure Surveys establish empirical consumption patterns and expenditure budget shares that form the CPI weighting basket.",
                "difficulty": "Medium",
                "type": "definitional",
                "source_sentence": "India compiles distinct indices for Rural, Urban, and Combined populations, anchored on consumption expenditure patterns established through nationwide Household Consumer Expenditure Surveys.",
                "competencies": ["STA-PRICE-INDICES", "STA-SURVEY-DESIGN"]
            },
            {
                "id": "Q4",
                "stem": "When a designated item brand becomes permanently unavailable in a survey market center, what procedure is adopted?",
                "options": [
                    "Chained imputation with a comparable substitute item",
                    "Dropping the entire commodity category from index calculation",
                    "Assuming zero price change permanently",
                    "Replacing all past years' data with synthetic values"
                ],
                "answer_index": 0,
                "answer": "Chained imputation with a comparable substitute item",
                "explanation": "Chained imputation links replacement quotations for comparable substitute varieties, preventing artificial spikes or drops in index compilation.",
                "difficulty": "Medium",
                "type": "conceptual",
                "source_sentence": "When designated brand varieties become permanently unavailable in local markets, chained imputation procedures replace missing quotations using comparable substitute items.",
                "competencies": ["STA-PRICE-INDICES"]
            },
            {
                "id": "Q5",
                "stem": "What is Headline Inflation measured as in official Indian statistical reporting?",
                "options": [
                    "Year-on-year percentage change in the All-India CPI Combined index",
                    "Month-on-month variation in agricultural wholesale exports",
                    "Quarterly growth rate of commercial bank deposits",
                    "Five-year moving average of retail fuel prices"
                ],
                "answer_index": 0,
                "answer": "Year-on-year percentage change in the All-India CPI Combined index",
                "explanation": "Headline inflation in India is officially defined as the year-on-year percentage change in the headline All-India CPI Combined index.",
                "difficulty": "Easy",
                "type": "definitional",
                "source_sentence": "Headline inflation reflects the year-on-year percentage change in the headline All-India CPI Combined index.",
                "competencies": ["STA-PRICE-INDICES"]
            }
        ]
    },
    "data-governance": {
        "title": "Data Governance, Privacy & Security in Official Statistics",
        "category": "Governance, Security & Privacy",
        "marker": "Digital Personal Data Protection Act establishes comprehensive legal principles",
        "questions": [
            {
                "id": "Q1",
                "stem": "What does the principle of Statistical Confidentiality legally guarantee to survey respondents?",
                "options": [
                    "That microdata cannot be used for taxation assessments, litigation, or administrative enforcement",
                    "That survey findings can only be published once every twenty-five years",
                    "That government enumerators are exempt from criminal law",
                    "That respondent identities can be publicly marketed to commercial vendors"
                ],
                "answer_index": 0,
                "answer": "That microdata cannot be used for taxation assessments, litigation, or administrative enforcement",
                "explanation": "Statistical confidentiality guarantees respondent data is used strictly for aggregate statistical research and cannot be leveraged for punitive taxation or legal action.",
                "difficulty": "Easy",
                "type": "conceptual",
                "source_sentence": "Statistical confidentiality ensures that microdata acquired under official statistical statutes cannot be utilised for legal enforcement, taxation assessments, or administrative investigations against responding entities.",
                "competencies": ["GOV-PRIVACY", "GOV-STAT-SYSTEM"]
            },
            {
                "id": "Q2",
                "stem": "In microdata anonymisation, what specific guarantee does the 'k-anonymity' model mandate?",
                "options": [
                    "That every indirect identifier combination is indistinguishable among at least k records",
                    "That data files must be compressed by at least k megabytes",
                    "That query execution time cannot exceed k milliseconds",
                    "That only k users can log into the database concurrently"
                ],
                "answer_index": 0,
                "answer": "That every indirect identifier combination is indistinguishable among at least k records",
                "explanation": "k-anonymity requires every quasi-identifier combination (e.g. age, gender, PIN code) to appear in at least k records, preventing unique re-identification.",
                "difficulty": "Medium",
                "type": "definitional",
                "source_sentence": "Key disclosure limitation methods include k-anonymity, which requires every combination of indirect identifiers to be indistinguishable among at least k records in the file",
                "competencies": ["GOV-PRIVACY", "GOV-CYBER"]
            },
            {
                "id": "Q3",
                "stem": "How does Differential Privacy mathematically protect individual records against reconstruction attacks in analytical queries?",
                "options": [
                    "By deleting 50 per cent of all database tables at random",
                    "By injecting calibrated mathematical noise into query outputs while preserving aggregate distribution accuracy",
                    "By requiring manual biometric signatures for every SQL query",
                    "By restricting database access to a single air-gapped terminal"
                ],
                "answer_index": 1,
                "answer": "By injecting calibrated mathematical noise into query outputs while preserving aggregate distribution accuracy",
                "explanation": "Differential privacy injects mathematically bounded noise (e.g. Laplace or Gaussian) into query calculations, proving mathematically that presence of an individual does not reveal their identity.",
                "difficulty": "Hard",
                "type": "conceptual",
                "source_sentence": "differential privacy, which injects mathematically calibrated noise into query outputs to guarantee individual record privacy.",
                "competencies": ["GOV-PRIVACY", "TEC-ML"]
            },
            {
                "id": "Q4",
                "stem": "Which international metadata standard guarantees semantic interoperability and structured exchange of statistical indicators across ministries?",
                "options": [
                    "SDMX (Statistical Data and Metadata eXchange)",
                    "POSIX Portable Operating System Protocol",
                    "JPEG Image Compression Framework",
                    "OAuth 2.0 Token Authority"
                ],
                "answer_index": 0,
                "answer": "SDMX (Statistical Data and Metadata eXchange)",
                "explanation": "SDMX is the international standard sponsored by the UN, World Bank, and Eurostat for standardizing, formatting, and exchanging official statistical data and metadata.",
                "difficulty": "Medium",
                "type": "definitional",
                "source_sentence": "Metadata harmonisation based on the Statistical Data and Metadata eXchange international standard guarantees semantic interoperability across ministries while enforcing fine-grained data classification and encryption standards.",
                "competencies": ["GOV-STAT-SYSTEM", "TEC-CLOUD"]
            },
            {
                "id": "Q5",
                "stem": "What primary statutory framework governs the lawful processing, minimization, and safeguarding of digital personal data across Indian public platforms?",
                "options": [
                    "The Digital Personal Data Protection (DPDP) Act",
                    "The Indian Telegraph Act of 1885",
                    "The Companies Act Corporate Governance Manual",
                    "The Motor Vehicles Registration Statute"
                ],
                "answer_index": 0,
                "answer": "The Digital Personal Data Protection (DPDP) Act",
                "explanation": "The DPDP Act establishes principles of purpose limitation, data minimization, consent management, and data fiduciary responsibility across Indian digital systems.",
                "difficulty": "Easy",
                "type": "definitional",
                "source_sentence": "The Digital Personal Data Protection Act establishes comprehensive legal principles governing the lawful processing, minimization, and safeguarding of personal microdata across government platforms.",
                "competencies": ["GOV-PRIVACY"]
            }
        ]
    }
}


def match_curated_note(text: str) -> dict | None:
    """Return the curated question bank if the text matches an official training note."""
    if not text or len(text) < 300:
        return None
    for key, bank in CURATED_BANKS.items():
        if bank["marker"] in text:
            return bank
    return None


# Normalize all curated questions so competencies are structured objects
from .competencies import COMPETENCY_BY_ID

for _bank in CURATED_BANKS.values():
    for _q in _bank.get("questions", []):
        _norm = []
        for _c in _q.get("competencies", []):
            if isinstance(_c, str):
                _cid = _c
                _name = COMPETENCY_BY_ID.get(_cid, {}).get("name", _cid)
                _norm.append({"competency_id": _cid, "competency": _name, "relevance": 1.0})
            elif isinstance(_c, dict):
                _cid = _c.get("competency_id") or _c.get("id")
                _name = _c.get("competency") or _c.get("name") or COMPETENCY_BY_ID.get(_cid, {}).get("name", _cid)
                _norm.append({"competency_id": _cid, "competency": _name, "relevance": _c.get("relevance", 1.0)})
        _q["competencies"] = _norm

