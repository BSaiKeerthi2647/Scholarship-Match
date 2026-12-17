import re

from django.shortcuts import render
from .models import Scholarship


# =====================================================
# 1. EDUCATION LEVELS AND VALID INDIAN LOCATIONS
# =====================================================

EDUCATION_LEVELS = [
    "School",
    "Intermediate",
    "Diploma",
    "ITI",
    "Undergraduate",
    "Postgraduate",
]

CATEGORIES = [
    "General",
    "SC",
    "ST",
    "OBC",
    "EWS",
    "Minority",
    "PwD",
]

VALID_LOCATIONS = {
    "andhra pradesh", "arunachal pradesh", "assam", "bihar",
    "chhattisgarh", "goa", "gujarat", "haryana",
    "himachal pradesh", "jharkhand", "karnataka", "kerala",
    "madhya pradesh", "maharashtra", "manipur", "meghalaya",
    "mizoram", "nagaland", "odisha", "punjab", "rajasthan",
    "sikkim", "tamil nadu", "telangana", "tripura",
    "uttar pradesh", "uttarakhand", "west bengal",
    "andaman and nicobar islands", "chandigarh",
    "dadra and nagar haveli and daman and diu",
    "delhi", "jammu and kashmir", "ladakh",
    "lakshadweep", "puducherry",
}


# =====================================================
# 2. MANUAL EDUCATION CLASSIFICATIONS
# =====================================================

MANUAL_LEVELS = {

    "aicte - saksham scholarship scheme for specially-abled student (degree)": {"Undergraduate"},
    "aicte - saksham scholarship scheme for specially-abled student (diploma)": {"Diploma"},
    "aicte-swanath scholarship scheme for students": {"Diploma", "Undergraduate"},
    "swanath scholarship scheme": {"Diploma", "Undergraduate"},

    # Additional central schemes
    "ishan uday special scholarship scheme": {"Undergraduate"},
    "saksham degree": {"Undergraduate"},
    "saksham scholarship scheme": {"Diploma", "Undergraduate"},
    "swanath": {"Diploma", "Undergraduate"},

    "beedi workers assistance": {
        "School", "Intermediate", "Diploma", "ITI",
        "Undergraduate", "Postgraduate"
    },
    "cine workers assistance": {
        "School", "Intermediate", "Diploma", "ITI",
        "Undergraduate", "Postgraduate"
    },
    "iomc workers assistance": {
        "School", "Intermediate", "Diploma", "ITI",
        "Undergraduate", "Postgraduate"
    },
    "lsdm workers assistance": {
        "School", "Intermediate", "Diploma", "ITI",
        "Undergraduate", "Postgraduate"
    },
    "national scholarship for beedi workers": {
        "School", "Intermediate", "Diploma", "ITI",
        "Undergraduate", "Postgraduate"
    },
    "national scholarship for children of beedi workers": {
        "School", "Intermediate", "Diploma", "ITI",
        "Undergraduate", "Postgraduate"
    },

    "icar - post matric scholarship for scheduled caste / scheduled tribes candidates": {
        "Undergraduate"
    },
    "national overseas scholarship for sc": {"Postgraduate"},
    "national overseas scholarship for students belonging to scheduled caste": {
        "Postgraduate"
    },
    "national talent scholarship undergraduate": {"Undergraduate"},

    "pm-yasasvi post-matric scholarship": {
        "Intermediate", "Diploma", "ITI",
        "Undergraduate", "Postgraduate"
    },
    "pm-yasasvi": {
        "Intermediate", "Diploma", "ITI",
        "Undergraduate", "Postgraduate"
    },
    "post matric scholarship for scheduled tribe students": {
        "Intermediate", "Diploma", "ITI",
        "Undergraduate", "Postgraduate"
    },
    "st post-matric scholarship": {
        "Intermediate", "Diploma", "ITI",
        "Undergraduate", "Postgraduate"
    },

    "pm-usp central sector scheme": {"Undergraduate"},
    "central sector scheme of scholarship for college and university students": {
        "Undergraduate"
    },

    # Pragati schemes: keep Degree and Diploma separate.
    "pragati scholarship scheme for girl students (technical degree)": {
        "Undergraduate"
    },
    "pragati scholarship scheme for girl students (technical diploma)": {
        "Diploma"
    },
    "pragati technical degree": {"Undergraduate"},

    "educational empowerment of denotified tribes": set(),
    "dnt educational empowerment": set(),
    "smile scholarship for transgender students": {"School"},

    # School-level scholarships
    "national means-cum-merit scholarship": {"School"},
    "general pre matric scholarship": {"School"},
    "obc pre matric scholarship": {"School"},
    "sc/st pre matric scholarship": {"School"},
    "pre matric scholarship for students with disabilities": {"School"},
    "pre matric scholarship for students belonging to scheduled caste": {"School"},
    "schedule caste pre-metric scholarship": {"School"},
    "schedule tribe pre-metric scholarship": {"School"},
    "award of attendance scholarship to girl students in the middle stage": {"School"},
    "attendance scholarship scheme for girl students with disabilities": {"School"},
    "tuition fees and examination fees to vjnt/sbc students studying in high schools": {"School"},
    "tuition fees and examination fees to vjnt students": {
        "School", "Intermediate", "Diploma", "ITI", "Undergraduate"
    },
    "tuition fee reimbursement of sainik/public schools": {"School"},
    "scholarship for cadets of sainik school imphal": {"School"},
    "scholarship scheme of sainik school chhingchhip": {"School"},
    "scholarship for cadets of rashtriya indian military college": {"School"},
    "rimc scholarship": {"School"},
    "sainik school scholarship": {"School"},
    "banishree scholarship": {"School"},
    "grant of retention scholarship to scheduled caste girl students": {"School"},
    "grant of stipends to the physically handicapped students": {"School"},
    "award of scholarship to the children who are recipients of national child award": {
        "School", "Intermediate"
    },
    "vishesh yogyajan chhatravriti yojana": {"School"},
    "oec pre-matric educational assistance": {"School"},
    "savitribai phule scholarship": {"School"},
    "madhyamik drop-out coaching": {"School"},
    "special scholarship to students belonging to the most backward castes among scs": {"School"},
    "super 5000": {"School", "Intermediate"},
    "merit based scholarship scheme for dhangar students": {"School", "Intermediate"},
    "vandaniya sant shri vasiyadada scholarship": {"School"},
    "h.p. swaran jayanti middle merit scholarship scheme": {"School"},
    "pre matric scholarship for scheduled tribe students": {"School"},
    "shreshta": {"School"},
    "scheme of scholarship for sainik schools": {"School"},
    "scholarship (i to viii standard) by welfare of differently abled persons": {"School"},
    "scholarships to meritorious students of sanskrit schools": {"School"},
    "state scholarship for class 6th to 10th": {"School"},
    "state scholarship of class 6th to 10th": {"School"},
    "thakur sen negi utkrisht chhatravriti yojana": {"School", "Intermediate"},
    "workers for class 9th to 12th through national scholarship": {"School", "Intermediate"},

    # Intermediate
    "junior merit (class - 11 to 12)": {"Intermediate"},
    "educational assistance to the 10th to 12th students": {"School", "Intermediate"},
    "educational assistance to the children of the registered worker studying in 11th and 12th standard": {"Intermediate"},
    "begum hazrat mahal national scholarship": {"School", "Intermediate"},

    # ITI and vocational
    "award of stipend to vjnt and sbc students studying in iti": {"ITI"},
    "grant of stipend to the differently abled trainees of the vocational training institutes": {"ITI"},
    "maintenance allowance to backward class students under training in sainik schools": {"School"},
    "scholarship to scheduled castes students studying in government iti": {"ITI"},
    "stipend to scheduled caste trainees in technical training institutions": {"ITI"},
    "scholarship for children of ex-servicemen for vocational and technical education": {
        "Diploma", "ITI", "Undergraduate"
    },

    # Undergraduate
    "free education scholarship for professional courses": {"Undergraduate"},
    "dr. s.k. mukherjee scholarship for b.sc. agriculture students": {"Undergraduate"},
    "economic help to tribal girls for higher education": {"Undergraduate"},
    "priyank pathak scholarship for b.sc. agriculture": {"Undergraduate"},
    "educational assistance for degree course": {"Undergraduate"},
    "educational assistance for medical and engineering courses": {"Undergraduate"},
    "educational assistance to children of prisoners (pursuing professional course)": {"Undergraduate"},
    "home nursing scholarship scheme": {"Diploma", "Undergraduate"},
    "mother teresa scholarship": {"Undergraduate"},
    "government of goa state scholarship to nda cadets": {"Intermediate", "Undergraduate"},
    "scholarship for engineering and medical education": {"Undergraduate"},
    "scholarships to students studying in central government institution": {"Undergraduate", "Postgraduate"},
    "scholarships to students studying in central government institutions": {"Undergraduate", "Postgraduate"},
    "stipend to law graduates": {"Undergraduate"},
    "sports scholarship jharkhand": {"School", "Undergraduate"},

    "technical internship programme": set(),

    "medhavi putra/putri chhatravritti yojana": {"Undergraduate"},
    "pratibha kiran scholarship": {"Undergraduate"},

    # Postgraduate
    "chief minister's overseas scholarship scheme for minorities": {"Postgraduate"},
    "ivri institute scholarship for m.v.sc. and ph.d.": {"Postgraduate"},
    "ndri institute scholarship for m.sc. and ph.d": {"Postgraduate"},
    "national overseas scholarship for students with disabilities": {"Postgraduate"},
    "rajiv gandhi scholarship for academic excellence": {"Undergraduate", "Postgraduate"},
    "west bengal freeship scheme": {"Undergraduate", "Postgraduate"},

    # Other classifications
    "scholarship for differently abled students (kerala)": {
        "School", "Diploma", "Undergraduate", "Postgraduate"
    },
    "scholarship for transgender students (kerala)": {
        "School", "Diploma", "Undergraduate", "Postgraduate"
    },
    "stipend scheme for grandchildren of freedom fighters": {
        "Undergraduate", "Postgraduate"
    },
    "sikkim grant of scholarship to students with disabilities": {
        "School", "Undergraduate", "Postgraduate"
    },

    "alpsankhyak merit-cum-means chatravriti yojana": {"Undergraduate"},
    "arunachal pradesh state stipend scheme": {"Undergraduate", "Postgraduate"},
    "chief minister higher education scholarship scheme": {"Undergraduate"},
    "chief minister scholarship scheme": {"Diploma", "Undergraduate"},
    "chief minister's scholarship scheme": {
        "School", "Intermediate", "Diploma", "ITI", "Undergraduate", "Postgraduate"
    },
    "divyangjan scholarship scheme": {"Diploma", "Undergraduate", "Postgraduate"},
    "educational assistance (a.b.o.c.w.w.b)": {
        "School", "Intermediate", "Diploma", "ITI", "Undergraduate", "Postgraduate"
    },
    "educational assistance (anbocwwb)": {
        "School", "Intermediate", "Diploma", "ITI", "Undergraduate", "Postgraduate"
    },
    "educational assistance (scheme for the pre-matric and post-matric scholarship to children of construction workers registered with the mbocwwb)": {
        "School", "Intermediate", "Diploma", "ITI", "Undergraduate"
    },
    "educational assistance for children of victims of crime": {"Undergraduate", "Postgraduate"},
    "educational assistance for government recognised diploma courses": {"Diploma"},
    "educational assistance to children of prisoners": {"School", "Intermediate", "Undergraduate"},
    "educational assistance to children of women headed families": {"School", "Intermediate", "Undergraduate"},
    "educational assistance to the children studying in 1st to 7th and 8th to 10th class": {"School"},
    "handicapped students stipend mizoram": {"School"},
    "haryana merit cum means scheme for minority": {"Diploma", "Undergraduate"},
    "lakshadweep scholarship scheme": {"Undergraduate", "Postgraduate"},
    "mukhya mantri vidyarthi kalyan yojana": {
        "School", "Intermediate", "Undergraduate", "Postgraduate"
    },
    "adi dravidar and tribal welfare department: scholarship-public examination fee": {"School", "Intermediate"},
    "incentives for meritorious children": {"School", "Intermediate"},
    "meritorious scholarships to vjnt and sbc students studying in secondary schools": {"School"},
    "pre matric scholarship scheme (saral vidya sahay)": {"School"},
    "pre-ssc scholarship for scheduled caste students": {"School"},
    "primary education scholarship": {"School"},
    "schemes for welfare of school children belonging to bpl and bc(a) families": {"School"},
    "scholarship to sc students studying in selected schools under talentpool scheme": {"School"},

    "post metric scholarship - madhya pradesh": {
        "Intermediate", "Diploma", "ITI", "Undergraduate", "Postgraduate"
    },
    "post metric scholarship (denotified, nomadic and semi-nomadic)": {
        "Intermediate", "Diploma", "ITI", "Undergraduate", "Postgraduate"
    },
    "post ssc scholarship for boys/girls from socially and educationally backward classes": {
        "Intermediate", "Diploma", "ITI", "Undergraduate", "Postgraduate"
    },
}


# =====================================================
# 3. EXCLUDED FELLOWSHIPS
# =====================================================

EXCLUDED_KEYWORDS = [
    "post-doctoral", "postdoctoral", "post doctoral",
    "doctoral fellowship", "doctoral research",
    "emeritus fellowship", "distinguished chair professor",
    "j.c. bose fellowship", "ramanujan fellowship",
    "vaibhav fellowship", "vaishwik bhartiya vaigyanik",
    "vaishwik bharatiya vaigyanik", "faculty fellowship",
    "young faculty research fellowship", "senior fellowship",
    "tagore national fellowship", "research (phd)",
    "prime minister's fellowship for doctoral research",
    "prime minister’s fellowship for doctoral research",
    "icssr doctoral fellowship", "icssr post-doctoral fellowship",
    "icmr- post doctoral fellowship",
    "fellowship scheme for m.phil & ph.d",
    "rajiv gandhi national fellowship for scheduled caste candidates",
    "research fellowship scheme for scheduled tribe candidates",
    "long term fellowship under the human resource development programme for health research",
    "short term fellowship under the human resource development programme for health research",
    "paired early career fellowship in applied research",
    "national fellowship for providing fellowship",
    "swami vivekananda single girl child fellowship for research",
    "savitribai jyotirao phule fellowship for single girl child",
    "super ias", "technology fellowship and patent promotion",
    "mizoram research fellowship", "state research scholarship",
    "right to information fellowship",
    "backward classes foreign study scholarship scheme",
    "ramalingaswami re-entry fellowship",
]


# =====================================================
# 4. FELLOWSHIP EDUCATION-LEVEL OVERRIDES
# =====================================================

FELLOWSHIP_LEVEL_OVERRIDES = {
    "fellowship for the post-graduate students": {"Postgraduate"},
    "cife - institutional fellowship": {"Postgraduate"},
    "d. d. kosambi research fellowship scheme": {"Postgraduate"},
    "junior research fellowship (jrf) and research associateship (ra) for foreign nationals": {"Postgraduate"},
    "prl junior research fellowships": {"Postgraduate"},
    "asian agri-history foundation research fellowship": {"Postgraduate"},
    "dr. k.c. sharma fellowship": {"Postgraduate"},
    "icar junior research fellowship for post-graduate studies": {"Postgraduate"},
    "icar senior research fellowship for post-graduate studies": {"Postgraduate"},
    "the goa archaeological research fellowship scheme": {"Postgraduate"},
    "back-to-lab research fellowship programme": set(),
    "back-to-lab post-doctoral fellowship programme": set(),
    "junior research fellowship in engineering & technology": {"Postgraduate"},
    "scheme for awarding fellowships for undergraduate and postgraduate students": {
        "Undergraduate", "Postgraduate"
    },
    "the scheme for fellowship to under graduate students": {"Undergraduate"},
}


# =====================================================
# 5. IDENTIFY EDUCATION LEVELS
# =====================================================

def identify_education_levels(scholarship):

    name = (scholarship.name or "").lower().strip()
    name = name.replace("–", "-").replace("—", "-").replace("’", "'")

    course = (scholarship.course or "").lower().strip()
    criteria = (scholarship.eligibility_criteria or "").lower().strip()

    combined_text = name + " " + course + " " + criteria

    if any(keyword in name for keyword in EXCLUDED_KEYWORDS):
        return set()

    for key, levels in MANUAL_LEVELS.items():
        if key in name:
            return set(levels)

    for key, levels in FELLOWSHIP_LEVEL_OVERRIDES.items():
        if key in name:
            return set(levels)

    levels = set()

    school_patterns = [
        r"\bclass\s*[1-9]\b",
        r"\bclass\s*10\b",
        r"\bclass\s*[ivx]+\b",
        r"\bstandard\s*[1-9]\b",
        r"\bstandard\s*10\b",
        r"\b10th\s+(standard|class|grade)\b",
    ]

    if (
        any(re.search(p, combined_text) for p in school_patterns)
        or any(w in combined_text for w in [
            "school student", "school students", "school education",
            "primary school", "secondary school", "high school",
            "middle school", "pre-matric", "pre matric",
            "class ix", "class x", "class 9", "class 10",
        ])
    ):
        levels.add("School")

    if any(w in combined_text for w in [
        "class 11", "class 12", "11th", "12th",
        "intermediate", "higher secondary", "senior secondary",
        "plus two", "10+2", "puc", "pre-university"
    ]):
        levels.add("Intermediate")

    if any(w in combined_text for w in [
        "diploma course", "diploma student", "polytechnic",
        "diploma in engineering", "diploma courses"
    ]):
        levels.add("Diploma")

    if any(w in combined_text for w in [
        "iti course", "iti student",
        "industrial training institute", "industrial training"
    ]):
        levels.add("ITI")

    postgraduate_keywords = [
        "postgraduate", "post-graduate", "post graduate",
        "post-graduation", "post graduation", "master's degree",
        "masters degree", "master degree", "master of",
        "m.tech", "m.e.", "m.sc", "m.com", "m.a.",
        "m.f.sc", "m.v.sc", "mba", "mca", "m.pharm",
        "llm", "post-graduate studies", "completed post-graduation"
    ]

    has_postgraduate_evidence = any(
        word in combined_text for word in postgraduate_keywords
    )

    if has_postgraduate_evidence:
        levels.add("Postgraduate")

    undergraduate_keywords = [
        "undergraduate", "under graduate",
        "undergraduate student", "pursuing undergraduate",
        "b.tech", "b.e.", "bachelor of", "degree course",
        "degree student", "engineering student",
        "medical student", "b.sc", "b.com", "b.a.",
        "bba", "bca", "mbbs", "bds"
    ]

    has_undergraduate_evidence = any(
        word in combined_text for word in undergraduate_keywords
    )

    if has_undergraduate_evidence and not has_postgraduate_evidence:
        levels.add("Undergraduate")

    if "post-matric" in combined_text or "post matric" in combined_text:
        levels.update({
            "Intermediate", "Diploma", "ITI",
            "Undergraduate", "Postgraduate"
        })

    return levels
    
# =====================================================
# 6. CATEGORY MATCHING
# =====================================================

CATEGORY_PATTERNS = {
    "SC": [
        r"\bsc\b",
        r"scheduled caste",
        r"schedule caste",
    ],
    "ST": [
        r"\bst\b",
        r"scheduled tribe",
        r"schedule tribe",
    ],
    "OBC": [
        r"\bobc\b",
        r"other backward classes?",
        r"socially and educationally backward classes?",
    ],
    "EWS": [
        r"\bews\b",
        r"economically weaker sections?",
    ],
    "Minority": [
        r"\bminority\b",
        r"minority communities",
        r"minority community",
    ],
    "PwD": [
        r"\bpwd\b",
        r"persons with disabilities",
        r"person with disability",
        r"students with disabilities",
        r"students with disability",
        r"disabled students",
        r"differently abled",
        r"physically handicapped",
        r"benchmark disabilities",
        r"disability percentage",
        r"disability of 40%",
    ],
}


def category_matches(scholarship, student_category):

    if not student_category:
        return True

    category = student_category.strip().lower()

    name = (scholarship.name or "").lower()
    scholarship_category = (scholarship.category or "").lower()
    criteria = (scholarship.eligibility_criteria or "").lower()
    description = (scholarship.description or "").lower()

    title_text = name + " " + scholarship_category

    complete_text = (
        title_text + " " + criteria + " " + description
    )

    special_scheme_patterns = [
        r"\bdnt\b",
        r"denotified tribes?",
        r"nomadic tribes?",
        r"semi.nomadic tribes?",
        r"transgender",
    ]

    if any(
        re.search(pattern, title_text, re.IGNORECASE)
        for pattern in special_scheme_patterns
    ):
        return False

    detected_categories = set()

    for category_name, patterns in CATEGORY_PATTERNS.items():

        for pattern in patterns:

            if re.search(pattern, title_text, re.IGNORECASE):
                detected_categories.add(category_name)
                break

    criteria_restrictions = {
        "SC": [
            r"scheduled caste students?",
            r"students belonging to scheduled caste",
            r"sc students?",
        ],
        "ST": [
            r"scheduled tribe students?",
            r"students belonging to scheduled tribe",
            r"st students?",
        ],
        "OBC": [
            r"obc students?",
            r"other backward class(?:es)? students?",
            r"other backward classes? candidates",
        ],
        "EWS": [
            r"ews students?",
            r"economically weaker section students?",
            r"economically weaker sections? candidates",
        ],
        "Minority": [
            r"minority students?",
            r"students belonging to minority communities",
            r"minority community students?",
        ],
        "PwD": [
            r"students with disabilities",
            r"students with disability",
            r"persons with disabilities",
            r"person with disability",
            r"differently abled students?",
            r"physically handicapped students?",
            r"disabled students?",
            r"applicant\s+(?:must|should)\s+be\s+disabled",
            r"applicant\s+must\s+have\s+.*disability",
            r"disability percentage",
            r"disability of 40%",
            r"40\s*%\s*(?:or above|or more|disability)",
        ],
    }

    for category_name, patterns in criteria_restrictions.items():

        if any(
            re.search(pattern, criteria, re.IGNORECASE)
            for pattern in patterns
        ):
            detected_categories.add(category_name)

    if category == "general":
        return detected_categories.issubset({"PwD"})

    student_group = None

    for category_name in CATEGORY_PATTERNS:

        if category == category_name.lower():
            student_group = category_name
            break

    if student_group is None:
        return True

    if not detected_categories:
        return True

    return student_group in detected_categories

# =====================================================
# 7. MARKS AND CGPA ELIGIBILITY CHECK
# =====================================================

def marks_requirement_matches(
    scholarship,
    education_level,
    marks_10,
    marks_12,
    graduation_marks,
    cgpa
):

    criteria = (scholarship.eligibility_criteria or "").lower()

    scholarship.marks_need_verification = False

    def to_number(value):
        try:
            if value is None or str(value).strip() == "":
                return None

            number = float(value)

            if number < 0 or number > 100:
                return None

            return number

        except (ValueError, TypeError):
            return None

    student_marks = {
        "10th": to_number(marks_10),
        "12th": to_number(marks_12),
        "graduation": to_number(graduation_marks),
    }

    student_cgpa = to_number(cgpa)

    previous_exam = {
        "Intermediate": "10th",
        "Diploma": "10th",
        "ITI": "10th",
        "Undergraduate": "12th",
        "Postgraduate": "graduation",
    }

    percentage_patterns = [
        r"(?:minimum|at least|not less than|minimum of)\s*(\d{1,3}(?:\.\d+)?)\s*(?:%|percent)",
        r"(\d{1,3}(?:\.\d+)?)\s*(?:%|percent)\s*(?:or above|or more|minimum|marks)",
        r"(?:marks|percentage)\s*(?:of|above|at least)\s*(\d{1,3}(?:\.\d+)?)\s*(?:%|percent)?",
    ]

    
    for pattern in percentage_patterns:

        for match in re.finditer(pattern, criteria, re.IGNORECASE):

            required_percentage = float(match.group(1))

            if required_percentage > 100:
                continue

            sentence_start = max(
                criteria.rfind(".", 0, match.start()),
                criteria.rfind(";", 0, match.start()),
                criteria.rfind("\n", 0, match.start())
            ) + 1

            sentence_end_candidates = [
                position for position in [
                    criteria.find(".", match.end()),
                    criteria.find(";", match.end()),
                    criteria.find("\n", match.end())
                ]
                if position != -1
            ]

            sentence_end = (
                min(sentence_end_candidates)
                if sentence_end_candidates
                else len(criteria)
            )

            sentence = criteria[sentence_start:sentence_end]

            if re.search(r"\bpercentile\b", sentence):
                continue

            if re.search(
                r"(?:disability|benchmark disability|disabled|differently abled)",
                sentence
            ):
                continue

            renewal_words = [
                "renewal",
                "continuation of scholarship",
                "subsequent year",
                "next academic year",
                "for renewal",
            ]

            if any(word in sentence for word in renewal_words):
                continue

            academic_words = [
                "marks", "percentage", "academic performance",
                "qualifying examination", "qualifying exam",
                "last qualifying", "class 10", "class 12",
                "10th", "12th", "sslc", "hsc", "puc",
                "graduation", "graduate", "bachelor",
                "degree examination", "qualifying degree",
                "engineering degree", "undergraduate degree",
            ]


            if not any(word in sentence for word in academic_words):
                continue

            if re.search(
                r"\b(10th|class 10|10th class|sslc|matriculation)\b",
                sentence
            ):
                exam = "10th"

            elif re.search(
                r"\b(12th|class 12|12th class|intermediate|higher secondary|puc|hsc)\b",
                sentence
            ):
                exam = "12th"

            elif re.search(
                r"\b(graduation|graduate|bachelor|degree examination|qualifying degree|engineering degree|undergraduate degree)\b",
                sentence
            ):
                exam = "graduation"

            elif (
                "last qualifying examination" in sentence
                or "last qualifying exam" in sentence
                or "qualifying examination" in sentence
                or "qualifying exam" in sentence
            ):
                exam = previous_exam.get(education_level)

            else:
                exam = None

            if exam is None:
                continue

            obtained_marks = student_marks.get(exam)

            if obtained_marks is None:
                scholarship.marks_need_verification = True
                continue

            if obtained_marks < required_percentage:
                return False

    # CGPA requirements
    cgpa_patterns = [
        r"(?:minimum|at least|not less than)\s*(\d+(?:\.\d+)?)\s*(?:cgpa|c\.g\.p\.a)",
        r"(?:minimum|at least|not less than)\s*(\d+(?:\.\d+)?)\s*out of 10",
    ]

    for pattern in cgpa_patterns:

        for match in re.finditer(pattern, criteria, re.IGNORECASE):

            required_cgpa = float(match.group(1))

            if required_cgpa > 10:
                continue

            if student_cgpa is None:
                scholarship.marks_need_verification = True
                continue

            if student_cgpa < required_cgpa:
                return False

    return True


# =====================================================
# 8. ELIGIBILITY STATUS CLASSIFICATION
# =====================================================

def get_match_status(scholarship, state=""):

    name = (scholarship.name or "").lower().strip()

    criteria = (
        (scholarship.eligibility_criteria or "") + " " +
        (scholarship.description or "") + " " +
        (scholarship.name or "")
    ).lower()

    if not scholarship.eligibility_criteria:
        return (
            "verification",
            "Complete eligibility criteria are not available in our dataset."
        )

    # Manually added seed record must not automatically
    # become Potentially Eligible without complete conditions.
    eligibility_text = (
        scholarship.eligibility_criteria or ""
    ).lower().strip()

    if "manually verified seed scheme" in eligibility_text:
        return (
            "verification",
            "This is a manually added seed record. Complete official eligibility conditions must be checked before confirming eligibility."
        )

    north_eastern_states = {
        "arunachal pradesh", "assam", "manipur", "meghalaya",
        "mizoram", "nagaland", "sikkim", "tripura",
    }

    # Ishan Uday: North Eastern Region restriction.
    if "ishan uday" in criteria:

        if state.strip().lower() not in north_eastern_states:
            return (
                "not_eligible",
                "This scheme is for students domiciled in the North Eastern Region. The selected state is outside that region."
            )

        return (
            "verification",
            "North Eastern Region domicile and the other admission conditions must be verified."
        )

    # Pragati Degree and Diploma:
    # Available across India through state-wise allocations.
    # The 13 specified regions receive additional slots.
    # Do not reject other states such as Andhra Pradesh.

    is_pragati_degree = (
        "pragati" in name and "technical degree" in name
    )

    is_pragati_diploma = (
        "pragati" in name and "technical diploma" in name
    )

    if is_pragati_degree or is_pragati_diploma:

        scheme_type = (
            "Degree" if is_pragati_degree else "Diploma"
        )

        return (
            "verification",
            f"The Pragati {scheme_type} scheme has state-wise allocations across India, with additional slots for specified regions. Girl-student status, first-year or lateral-entry admission, AICTE-approved institution and other official conditions must still be verified."
        )
        # Agriculture Merit-cum-Means Scholarship
    # The form does not collect the student's exact course.
    if (
        "merit" in name
        and (
            "agriculture" in name
            or "animal science" in name
        )
    ):
        return (
            "verification",
            "This scholarship is intended for students studying eligible branches of Agriculture or Animal Science. The student's exact course must be verified before confirming eligibility."
        )

    verification_keywords = [
        "specially-abled", "disability", "disabled",
        "differently abled", "physically handicapped",
        "orphan", "single girl child", "transgender",
        "widow", "parent deceased", "parents deceased",
        "registered worker", "children of workers", "ward of",
        "freedom fighter", "ex-servicemen", "denotified tribes",
        "nomadic tribes", "semi-nomadic", "minority community",
        "recognized institution", "recognised institution",
        "first year", "lateral entry", "admission through",
        "entrance examination", "merit list", "agriculture students",
        "agricultural students", "engineering students",
        "medical students", "nursing students", "law students",
        "specific course", "specified course", "domicile certificate",
        "resident of", "permanent resident", "rural area",
        "border area", "80th percentile", "percentile",
        "competitive examination", "competitive exam",
        "aicte approved", "aishe", "other scholarship",
        "another scholarship", "not receiving any other",
        "part-time employment", "attendance", "siblings",
        "sibling", "unconditional admission", "overseas admission",
    ]

    for keyword in verification_keywords:

        if keyword in criteria:
            return (
                "verification",
                "Additional personal, course, admission, institution or other conditions need to be checked."
            )

    return (
        "potential",
        "The available conditions match the information checked. Verify the official rules before applying."
    )


# =====================================================
# 9. HOME PAGE
# =====================================================

def home(request):

    total_scholarships = Scholarship.objects.count()

    all_india_count = Scholarship.objects.filter(
        state__iexact="All India"
    ).count()

    other_states_count = total_scholarships - all_india_count

    context = {
        "total_scholarships": total_scholarships,
        "all_india_count": all_india_count,
        "other_states_count": other_states_count,
        "education_levels": EDUCATION_LEVELS,
    }

    return render(request, "scholarships/home.html", context)


# =====================================================
# 10. SCHOLARSHIP LIST
# =====================================================

def scholarship_list(request):

    scholarships = Scholarship.objects.all().order_by("name")

    context = {
        "scholarships": scholarships,
        "total_scholarships": scholarships.count(),
    }

    return render(request, "scholarships/scholarship_list.html", context)


# =====================================================
# 11. ELIGIBILITY CHECKER
# =====================================================

def check_scheme_category_conditions(scholarship, student_category):
    """
    Special category rules for Law Graduates and Vidyasiri.
    """

    name = (scholarship.name or "").lower()
    category = (student_category or "").strip().upper()

    if "stipend to law graduates" in name:

        if category not in ("SC", "ST"):
            return (
                "not_eligible",
                "This scheme is specifically for SC/ST community law graduates. The selected category does not match this requirement."
            )

        return (
            "verification",
            "The selected SC/ST category matches the community requirement. Verify Karnataka domicile, law degree, recognised university, 3-year or 5-year course, age limit and income limit."
        )

    if "vidyasiri" in name:

        if category == "GENERAL":
            return (
                "not_eligible",
                "Vidyasiri is intended for eligible backward-class students. The selected General category does not match this requirement."
            )

        if category == "OBC":
            return (
                "verification",
                "The selected OBC category may match the backward-class requirement. Confirm the exact Karnataka-recognised backward-class category, income limit, eligible post-matric course and hostel condition."
            )

        return (
            "verification",
            "Vidyasiri eligibility depends on the exact backward-class category recognised by Karnataka, income limit, eligible post-matric course and hostel condition. Verify the official category list and documents."
        )

    return None


def check_additional_conditions(scholarship, details):

    name = (scholarship.name or "").lower()

    def verification(reason):
        return ("verification", reason)

    def not_eligible(reason):
        return ("not_eligible", reason)

    # AICTE SAKSHAM
    if "saksham" in name:

        disability = details.get("disability_status", "")
        percentage_text = details.get("disability_percentage", "")
        admission = details.get("admission_year", "")
        aicte = details.get("aicte_approved", "")

        if disability == "no":
            return not_eligible(
                "This scholarship is intended for specially-abled students."
            )

        if disability != "yes":
            return verification(
                "Confirm disability status and the required disability certificate."
            )

        try:
            percentage = float(percentage_text)
        except (ValueError, TypeError):
            percentage = None

        if percentage is None:
            return verification(
                "Enter the disability percentage to check the minimum requirement."
            )

        if percentage < 40:
            return not_eligible(
                "The entered disability percentage is below the 40% requirement."
            )

        if admission in ("second_regular", "other"):
            return not_eligible(
                "The selected admission year does not match the first-year or second-year lateral-entry condition."
            )
        if admission not in ("first", "second_lateral"):
            return verification(
                "Confirm first-year or second-year lateral-entry admission."
            )

        if aicte == "no":
            return not_eligible(
                "The institution is marked as not AICTE-approved."
            )

        if aicte != "yes":
            return verification(
                "Confirm the institution's AICTE approval."
            )

        return verification(
            "The basic Saksham conditions appear to match. Verify the disability certificate, income certificate, approved course and current official guidelines."
        )

    # AICTE PRAGATI
    if "pragati" in name:

        gender = details.get("gender", "")
        admission = details.get("admission_year", "")
        aicte = details.get("aicte_approved", "")

        if gender == "male":
            return not_eligible(
                "The Pragati scholarship is intended for girl students."
            )

        if gender != "female":
            return verification(
                "Confirm the applicant's gender eligibility."
            )

        
        if admission in ("second_regular", "other"):
            return not_eligible(
                "The selected admission year does not match the first-year or second-year lateral-entry condition."
            )

        if admission not in ("first", "second_lateral"):
            return verification(
                "Confirm first-year or second-year lateral-entry admission."
            )

           
            

        if aicte == "no":
            return not_eligible(
                "The institution is marked as not AICTE-approved."
            )

        if aicte != "yes":
            return verification(
                "Confirm the institution's AICTE approval."
            )

        return verification(
            "The basic Pragati conditions appear to match. Verify the income condition and current official guidelines."
        )

    # AICTE SWANATH
    if "swanath" in name:
        return verification(
            "Swanath has specific applicant-category and supporting-document requirements. Check the current official guidelines and required certificates."
        )

    # BEEDI / CINE WORKERS
    if "beedi" in name or "cine worker" in name:

        occupation = details.get("parent_occupation", "")

        if occupation == "other":
            return not_eligible(
                "The selected parent occupation does not match this worker scholarship."
            )

        if occupation in ("", "unknown"):
            return verification(
                "Confirm the parent's occupation and required worker registration documents."
            )

        if occupation in ("beedi_worker", "cine_worker"):
            return verification(
                "The parent's occupation matches a worker category. Confirm the required worker registration and documents."
            )

        return verification(
            "Check the parent's occupation and official worker eligibility requirements."
        )

    # POST MATRIC SCHOLARSHIP FOR STUDENTS WITH DISABILITIES
    if (
        "post matric scholarship" in name
        and ("disabilit" in name or "disabled" in name)
    ):
        disability = details.get("disability_status", "")
        percentage_text = details.get("disability_percentage", "")
        other_scholarship = details.get(
            "other_government_scholarship", ""
        )
        third_sibling = details.get("third_sibling", "")

        if disability == "no":
            return not_eligible(
                "This scholarship is intended for students with disabilities."
            )

        if disability != "yes":
            return verification(
                "Confirm disability status and the required disability certificate."
            )

        try:
            percentage = float(percentage_text)
        except (ValueError, TypeError):
            percentage = None

        if percentage is None:
            return verification(
                "Enter the disability percentage to check the minimum requirement."
            )

        if percentage < 40:
            return not_eligible(
                "The entered disability percentage is below the 40% requirement."
            )

        income = details.get("annual_income")

        if income is None:
            return verification(
                "Enter and verify annual family income."
            )

        if income > 250000:
            return not_eligible(
                "The entered annual family income exceeds the ₹2,50,000 limit recorded for this scheme."
            )

        if other_scholarship in ("", "unknown"):
            return verification(
                "Confirm whether you are receiving another government scholarship."
            )

        if third_sibling in ("", "unknown"):
            return verification(
                "Confirm the family sibling condition using the official scheme guidelines."
            )

        return verification(
            "The entered disability and income details appear to match the recorded basic conditions. Verify the other-scholarship restriction, sibling condition, certificates and current official guidelines."
        )

    # PM-USP CENTRAL SECTOR SCHEME
    if (
        "pm-usp central sector scheme" in name
        or "central sector scheme of scholarship" in name
    ):
        return verification(
            "The applicant's position must be checked against the top 20% merit list of the relevant education board and academic year. A general percentile value alone cannot confirm eligibility."
        )

    return None
# =====================================================
# 12. ELIGIBILITY CHECKER
# =====================================================

def eligibility_checker(request):

    form_data = request.POST if request.method == "POST" else {}

    if request.method == "POST":

        state = request.POST.get("state", "").strip()
        education_level = request.POST.get("education_level", "").strip()
        category = request.POST.get("category", "").strip()

        # Validate state
        if state.lower() not in VALID_LOCATIONS:
            return render(
                request,
                "scholarships/eligibility.html",
                {
                    "education_levels": EDUCATION_LEVELS,
                    "categories": CATEGORIES,
                    "form_data": form_data,
                    "error": "Invalid state or Union Territory name. Please enter a valid Indian state or Union Territory.",
                }
            )

        # Validate education level
        if education_level not in EDUCATION_LEVELS:
            return render(
                request,
                "scholarships/eligibility.html",
                {
                    "education_levels": EDUCATION_LEVELS,
                    "categories": CATEGORIES,
                    "form_data": form_data,
                    "error": "Please select a valid education level.",
                }
            )

        # Validate category
        if category not in CATEGORIES:
            return render(
                request,
                "scholarships/eligibility.html",
                {
                    "education_levels": EDUCATION_LEVELS,
                    "categories": CATEGORIES,
                    "form_data": form_data,
                    "error": "Please select a valid category.",
                }
            )

        # Read income and marks
        income_text = request.POST.get("annual_income", "").strip()
        marks_10 = request.POST.get("marks_10", "").strip()
        marks_12 = request.POST.get("marks_12", "").strip()
        graduation_marks = request.POST.get("graduation_marks", "").strip()
        cgpa = request.POST.get("cgpa", "").strip()

        # Read additional conditions
        details = {
            "disability_status": request.POST.get("disability_status", "").strip().lower(),
            "disability_percentage": request.POST.get("disability_percentage", "").strip(),
            "admission_year": request.POST.get("admission_year", "").strip().lower(),
            "aicte_approved": request.POST.get("aicte_approved", "").strip().lower(),
            "gender": request.POST.get("gender", "").strip().lower(),
            "special_category": request.POST.get("special_category", "").strip().lower(),
            "parent_occupation": request.POST.get("parent_occupation", "").strip().lower(),
            "percentile_12": request.POST.get("percentile_12", "").strip(),
            "other_government_scholarship": request.POST.get("other_government_scholarship", "").strip().lower(),
            "third_sibling": request.POST.get("third_sibling", "").strip().lower(),
        }

        # Validate income
        try:
            annual_income = int(income_text)

            if annual_income < 0:
                income_valid = False
                annual_income = 0
            else:
                income_valid = True

        except (ValueError, TypeError):
            annual_income = 0
            income_valid = False

        details["annual_income"] = (
            annual_income if income_valid else None
        )

        matching_scholarships = []
        all_scholarships = Scholarship.objects.all()
        student_state = state.lower().strip()

        for scholarship in all_scholarships:

            # Education-level check
            available_levels = identify_education_levels(scholarship)

            if education_level not in available_levels:
                continue

            # State check
            scholarship_state = (
                scholarship.state or ""
            ).lower().strip()

            all_india_states = [
                "", "all india", "india", "central", "national"
            ]

            if scholarship_state not in all_india_states:
                if scholarship_state != student_state:
                    continue

            # Income check
            income_limit = scholarship.annual_income_limit

            if income_limit is not None:
                if income_valid and annual_income > income_limit:
                    continue

            # Special scheme identification
            scholarship_name = (
                scholarship.name or ""
            ).lower()

            is_law_scheme = (
                "stipend to law graduates" in scholarship_name
            )

            is_vidyasiri = (
                "vidyasiri" in scholarship_name
            )

            # Generic category check
            if not (is_law_scheme or is_vidyasiri):
                if not category_matches(scholarship, category):
                    continue

            # Marks and CGPA check
            if not marks_requirement_matches(
                scholarship,
                education_level,
                marks_10,
                marks_12,
                graduation_marks,
                cgpa
            ):
                continue

            # General eligibility status
            match_status, match_reason = get_match_status(
                scholarship,
                state
            )

            # Additional scheme conditions
            additional_result = check_additional_conditions(
                scholarship,
                details
            )

            if additional_result is not None:
                match_status, match_reason = additional_result

            # Special category conditions
            category_result = check_scheme_category_conditions(
                scholarship,
                category
            )

            if category_result is not None:
                match_status, match_reason = category_result

            # Missing required marks need verification
            if (
                match_status == "potential"
                and getattr(scholarship, "marks_need_verification", False)
            ):
                match_status = "verification"
                match_reason = (
                    "Enter the required academic marks or CGPA to confirm whether you meet this scholarship's merit condition."
                )

            # Missing income needs verification
            if income_limit is not None and not income_valid:
                if match_status == "potential":
                    match_status = "verification"
                    match_reason = (
                        "Annual family income was not entered correctly. Verify the income condition."
                    )

            # Prepare course display value
            course_text = (
                scholarship.course or ""
            ).strip()

            is_manual_seed = (
                "manually verified seed scheme"
                in (scholarship.eligibility_criteria or "").lower()
            )

            if is_manual_seed:
                scholarship.display_course = "Post-Matric Courses"
            elif len(course_text) > 70:
                scholarship.display_course = education_level
            else:
                scholarship.display_course = course_text or education_level

            # Prepare amount display value
            amount_text = (
                scholarship.amount or ""
            ).strip()

            if (
                is_manual_seed
                or not amount_text
                or len(amount_text) > 80
                or len(amount_text.split()) > 12
                or "financial assistance" in amount_text.lower()
            ):
                scholarship.display_amount = (
                    "Varies – Check Official Guidelines"
                )
            else:
                scholarship.display_amount = amount_text

            scholarship.match_status = match_status
            scholarship.match_reason = match_reason

            matching_scholarships.append(scholarship)

        # Prepare required documents for display
        for scholarship in matching_scholarships:
            documents = str(scholarship.required_documents or "")

            scholarship.display_documents = [
                document.strip().strip("[]'\" ").replace("_", " ").title()
                for document in re.split(r"[;,]", documents)
                if document.strip().strip("[]'\" ")
            ]

        # Count result classifications
        potential_count = sum(
            1 for scholarship in matching_scholarships
            if scholarship.match_status == "potential"
        )

        verification_count = sum(
            1 for scholarship in matching_scholarships
            if scholarship.match_status == "verification"
        )

        not_eligible_count = sum(
            1 for scholarship in matching_scholarships
            if scholarship.match_status == "not_eligible"
        )

        context = {
            "scholarships": matching_scholarships,
            "matched_scholarships": matching_scholarships,
            "total_matches": len(matching_scholarships),
            "potential_count": potential_count,
            "verification_count": verification_count,
            "not_eligible_count": not_eligible_count,
            "state": state,
            "education_level": education_level,
            "category": category,
            "annual_income": annual_income,
            "marks_10": marks_10,
            "marks_12": marks_12,
            "graduation_marks": graduation_marks,
            "cgpa": cgpa,
        }

        return render(
            request,
            "scholarships/eligibility_results.html",
            context
        )

    # Initial form page
    return render(
        request,
        "scholarships/eligibility.html",
        {
            "education_levels": EDUCATION_LEVELS,
            "categories": CATEGORIES,
            "form_data": {},
        }
    )
