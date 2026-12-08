const COURSE_CHECKS = {
  "blocks-to-python-debug": {
    "solution": "print(\"Ready\")\nprint(5)\n",
    "cases": [
      [
        "Example",
        null
      ]
    ]
  },
  "blocks-to-python": {
    "solution": "print(\"Hello, Python!\")\nprint(7)\n",
    "cases": [
      [
        "Example",
        null
      ]
    ]
  },
  "variables": {
    "solution": "requests_left = 8\nprint(requests_left)\nrequests_left = requests_left - 3\nprint(requests_left)\n",
    "cases": [
      [
        "Before and after",
        null
      ]
    ]
  },
  "data-types": {
    "solution": "message = \"Ready\"\nattempts = 3\nwait_seconds = 0.75\nenabled = True\n\nprint(type(message))\nprint(type(attempts))\nprint(type(wait_seconds))\nprint(type(enabled))\nprint(wait_seconds)\n",
    "cases": [
      [
        "Four data types",
        null
      ]
    ]
  },
  "operators": {
    "solution": "total = prompt_size + reply_limit + overhead\nprint(total)\nprint(total <= budget)\n",
    "cases": [
      [
        "Typical",
        null,
        "prompt_size = 40\nreply_limit = 100\noverhead = 8\nbudget = 160"
      ],
      [
        "Exactly fits",
        null,
        "prompt_size = 40\nreply_limit = 100\noverhead = 8\nbudget = 148"
      ],
      [
        "Over budget",
        null,
        "prompt_size = 40\nreply_limit = 100\noverhead = 8\nbudget = 147"
      ]
    ]
  },
  "selection": {
    "solution": "if score < 0:\n    print(\"invalid\")\nelif score >= 80:\n    print(\"accept\")\nelse:\n    print(\"review\")\n",
    "cases": [
      [
        "Typical",
        null,
        "score = 94"
      ],
      [
        "Threshold",
        null,
        "score = 80"
      ],
      [
        "Below threshold",
        null,
        "score = 79"
      ],
      [
        "Invalid",
        null,
        "score = -1"
      ]
    ]
  },
  "boolean-logic": {
    "solution": "can_send = consent and allowance > 0 and not has_personal_data\nprint(can_send)\n",
    "cases": [
      [
        "Typical",
        null,
        "consent = True\nallowance = 3\nhas_personal_data = False"
      ],
      [
        "Budget boundary",
        null,
        "consent = True\nallowance = 0\nhas_personal_data = False"
      ],
      [
        "Personal data",
        null,
        "consent = True\nallowance = 1\nhas_personal_data = True"
      ],
      [
        "Missing consent",
        null,
        "consent = False\nallowance = 3\nhas_personal_data = False"
      ]
    ]
  },
  "count-controlled-loops": {
    "solution": "if draft_count < 0:\n    print(\"Invalid count\")\nelse:\n    for number in range(1, draft_count + 1):\n        print(number)\n",
    "cases": [
      [
        "Typical",
        null,
        "draft_count = 3"
      ],
      [
        "One draft",
        null,
        "draft_count = 1"
      ],
      [
        "Zero drafts",
        null,
        "draft_count = 0"
      ],
      [
        "Invalid",
        null,
        "draft_count = -2"
      ]
    ]
  },
  "condition-controlled-loops-debug": {
    "solution": "remaining = 3\nwhile remaining > 0:\n    print(remaining)\n    remaining = remaining - 1\n",
    "cases": [
      [
        "Example",
        null
      ]
    ]
  },
  "condition-controlled-loops": {
    "solution": "if cost <= 0 or budget < 0:\n    print(\"Invalid budget\")\nelse:\n    count = 0\n    while budget >= cost:\n        budget = budget - cost\n        count = count + 1\n    print(count)\n",
    "cases": [
      [
        "Typical",
        null,
        "budget = 11\ncost = 3"
      ],
      [
        "Exact fit",
        null,
        "budget = 9\ncost = 3"
      ],
      [
        "Empty budget",
        null,
        "budget = 0\ncost = 2"
      ],
      [
        "Invalid cost",
        null,
        "budget = 8\ncost = 0"
      ]
    ]
  },
  "strings": {
    "solution": "cleaned = topic.strip().lower()\nif cleaned == \"\":\n    print(\"No topic\")\nelse:\n    print(\"Topic: \" + cleaned)\n",
    "cases": [
      [
        "Typical",
        null,
        "topic = '  SPACE Travel '"
      ],
      [
        "One letter",
        null,
        "topic = 'X'"
      ],
      [
        "Blank",
        null,
        "topic = '  '"
      ]
    ]
  },
  "lists": {
    "solution": "if n <= 0:\n    shortlist = []\nelse:\n    shortlist = items[:n]\nprint(shortlist)\n",
    "cases": [
      [
        "Typical",
        null,
        "items = ['art', 'robotics', 'music']\nn = 2"
      ],
      [
        "Empty list",
        null,
        "items = []\nn = 3"
      ],
      [
        "More than available",
        null,
        "items = ['art']\nn = 5"
      ],
      [
        "Invalid count",
        null,
        "items = ['art']\nn = -1"
      ]
    ]
  },
  "iterating-lists": {
    "solution": "cleaned = []\nfor note in notes:\n    text = note.strip()\n    if text != \"\":\n        cleaned.append(text)\nprint(cleaned)\n",
    "cases": [
      [
        "Typical",
        null,
        "notes = ['  hello ', 'world']"
      ],
      [
        "Empty",
        null,
        "notes = []"
      ],
      [
        "Blank entries",
        null,
        "notes = [' ', 'a ', '']"
      ]
    ]
  },
  "dictionaries": {
    "solution": "label = record.get(\"label\", \"\").strip()\nif label == \"\":\n    print(\"Unknown\")\nelse:\n    print(label)\n",
    "cases": [
      [
        "Typical",
        null,
        "record = {'label': ' music '}"
      ],
      [
        "Missing",
        null,
        "record = {}"
      ],
      [
        "Blank",
        null,
        "record = {'label': '  '}"
      ]
    ]
  },
  "functions": {
    "solution": "def ready_message():\n    return \"Ready to help\"\n",
    "cases": [
      [
        "Return a message",
        "ready_message()"
      ]
    ]
  },
  "parameters-and-tests": {
    "solution": "def fits(text, limit):\n    return limit >= 0 and len(text) <= limit\n",
    "cases": [
      [
        "Typical",
        "fits('cat', 8)"
      ],
      [
        "Exact boundary",
        "fits('hello', 5)"
      ],
      [
        "One over",
        "fits('abcd', 3)"
      ],
      [
        "Empty at zero",
        "fits('', 0)"
      ],
      [
        "Invalid limit",
        "fits('', -1)"
      ]
    ]
  },
  "imports": {
    "solution": "import math\n\ndef batch_count(items, size):\n    if items < 0 or size <= 0:\n        return -1\n    return math.ceil(items / size)\n",
    "cases": [
      [
        "Typical",
        "batch_count(17, 5)"
      ],
      [
        "Exact",
        "batch_count(15, 5)"
      ],
      [
        "Empty",
        "batch_count(0, 5)"
      ],
      [
        "Invalid size",
        "batch_count(4, 0)"
      ],
      [
        "Invalid count",
        "batch_count(-1, 5)"
      ]
    ]
  },
  "errors": {
    "solution": "def parse_quantity(text):\n    try:\n        return int(text)\n    except (ValueError, TypeError):\n        return 0\n",
    "cases": [
      [
        "Typical",
        "parse_quantity(' 14 ')"
      ],
      [
        "Negative",
        "parse_quantity('-4')"
      ],
      [
        "Blank",
        "parse_quantity('')"
      ],
      [
        "Invalid format",
        "parse_quantity('nine')"
      ],
      [
        "Missing",
        "parse_quantity(None)"
      ]
    ]
  },
  "prompts": {
    "solution": "def build_prompt(question):\n    clean = question.strip()\n    if clean == \"\":\n        return \"\"\n    return \"Use the catalogue only.\" + \"\\nQuestion: \" + clean\n",
    "cases": [
      [
        "Typical",
        "build_prompt(' Where is chess club? ')"
      ],
      [
        "One word",
        "build_prompt('When?')"
      ],
      [
        "Blank",
        "build_prompt('   ')"
      ]
    ]
  },
  "model-responses": {
    "solution": "def safe_category(result):\n    category = result.get(\"category\")\n    score = result.get(\"score\")\n    if category in [\"art\", \"music\", \"sport\"] and type(score) == int and score >= 80 and score <= 100:\n        return category\n    return \"review\"\n",
    "cases": [
      [
        "Typical",
        "safe_category({'category': 'music', 'score': 92})"
      ],
      [
        "Boundary",
        "safe_category({'category': 'art', 'score': 80})"
      ],
      [
        "Low confidence",
        "safe_category({'category': 'sport', 'score': 79})"
      ],
      [
        "Unexpected label",
        "safe_category({'category': 'electronics', 'score': 98})"
      ],
      [
        "Invalid or missing",
        "safe_category({'category': 'music', 'score': '98'})"
      ],
      [
        "Missing",
        "safe_category({})"
      ]
    ]
  },
  "local-models": {
    "solution": "def ask_model(question, send):\n    clean = question.strip()\n    if clean == \"\":\n        return \"Ask a question\"\n    try:\n        reply = send(clean)\n    except ValueError:\n        return \"Model unavailable\"\n    if type(reply) != str or reply.strip() == \"\":\n        return \"Model unavailable\"\n    return reply.strip()\n",
    "cases": [
      [
        "Typical",
        "ask_model('  Hello ', recorded)",
        "def recorded(question):\n    return \" Reply: \" + question + \" \""
      ],
      [
        "Blank input",
        "ask_model(' ', recorded)",
        "def recorded(question):\n    raise AssertionError(\"Should not be called\")"
      ],
      [
        "Empty reply",
        "ask_model('Hello', recorded)",
        "def recorded(question):\n    return \"\""
      ],
      [
        "Missing reply",
        "ask_model('Hello', recorded)",
        "def recorded(question):\n    return None"
      ],
      [
        "Unavailable",
        "ask_model('Hello', recorded)",
        "def recorded(question):\n    return int(\"unavailable\")"
      ]
    ]
  },
  "independent-project": {
    "solution": "def should_query(question, matches):\n    return type(question) == str and question.strip() != \"\" and type(matches) == list and matches != []\n",
    "cases": [
      [
        "Typical",
        "should_query('What clubs?', ['Robotics'])"
      ],
      [
        "No matches",
        "should_query('What clubs?', [])"
      ],
      [
        "Blank",
        "should_query('  ', ['Art'])"
      ],
      [
        "Invalid",
        "should_query(None, None)"
      ]
    ]
  }
};
