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
    "solution": "def requests_left(total, used):\n    if total < 0 or used < 0:\n        return -1\n    remaining = total - used\n    return max(0, remaining)\n",
    "cases": [
      [
        "Typical",
        "requests_left(8, 3)"
      ],
      [
        "Boundary",
        "requests_left(4, 4)"
      ],
      [
        "Over limit",
        "requests_left(4, 7)"
      ],
      [
        "Invalid",
        "requests_left(4, -1)"
      ]
    ]
  },
  "data-types": {
    "solution": "def read_count(text):\n    clean = text.strip()\n    if clean and all(char in \"0123456789\" for char in clean):\n        return int(clean)\n    return -1\n",
    "cases": [
      [
        "Typical",
        "read_count(' 12 ')"
      ],
      [
        "Zero",
        "read_count('0')"
      ],
      [
        "Blank",
        "read_count('  ')"
      ],
      [
        "Invalid",
        "read_count('3.5')"
      ],
      [
        "Negative",
        "read_count('-4')"
      ]
    ]
  },
  "operators": {
    "solution": "def estimate_tokens(prompt_size, reply_limit, overhead):\n    if min(prompt_size, reply_limit, overhead) < 0:\n        return -1\n    return prompt_size + reply_limit + overhead\n",
    "cases": [
      [
        "Typical",
        "estimate_tokens(40, 100, 8)"
      ],
      [
        "Zero",
        "estimate_tokens(0, 0, 0)"
      ],
      [
        "Invalid",
        "estimate_tokens(4, 10, -1)"
      ]
    ]
  },
  "selection": {
    "solution": "def route_score(score):\n    if score < 0 or score > 100:\n        return \"invalid\"\n    elif score >= 80:\n        return \"accept\"\n    return \"review\"\n",
    "cases": [
      [
        "Typical",
        "route_score(94)"
      ],
      [
        "Threshold",
        "route_score(80)"
      ],
      [
        "Below",
        "route_score(79)"
      ],
      [
        "Invalid high",
        "route_score(101)"
      ],
      [
        "Invalid low",
        "route_score(-1)"
      ]
    ]
  },
  "boolean-logic": {
    "solution": "def can_send(consent, allowance, has_personal_data):\n    return consent and allowance > 0 and not has_personal_data\n",
    "cases": [
      [
        "Typical",
        "can_send(True, 3, False)"
      ],
      [
        "Budget boundary",
        "can_send(True, 0, False)"
      ],
      [
        "Personal data",
        "can_send(True, 1, True)"
      ],
      [
        "Missing consent",
        "can_send(False, 3, False)"
      ],
      [
        "Invalid budget",
        "can_send(True, -1, False)"
      ]
    ]
  },
  "count-controlled-loops": {
    "solution": "def draft_labels(n):\n    labels = []\n    for number in range(1, n + 1):\n        labels.append(\"Draft \" + str(number))\n    return labels\n",
    "cases": [
      [
        "Typical",
        "draft_labels(3)"
      ],
      [
        "One",
        "draft_labels(1)"
      ],
      [
        "Zero",
        "draft_labels(0)"
      ],
      [
        "Invalid",
        "draft_labels(-2)"
      ]
    ]
  },
  "condition-controlled-loops-debug": {
    "solution": "for number in range(3, 0, -1):\n    print(number)\n",
    "cases": [
      [
        "Example",
        null
      ]
    ]
  },
  "condition-controlled-loops": {
    "solution": "def spend_budget(budget, cost):\n    if cost <= 0 or budget < 0:\n        return -1\n    count = 0\n    while budget >= cost:\n        budget -= cost\n        count += 1\n    return count\n",
    "cases": [
      [
        "Typical",
        "spend_budget(11, 3)"
      ],
      [
        "Exact",
        "spend_budget(9, 3)"
      ],
      [
        "Empty",
        "spend_budget(0, 2)"
      ],
      [
        "Invalid cost",
        "spend_budget(8, 0)"
      ]
    ]
  },
  "strings": {
    "solution": "def topic_message(text):\n    cleaned = text.strip().lower()\n    if cleaned == \"\":\n        return \"No topic\"\n    return \"Topic: \" + cleaned\n",
    "cases": [
      [
        "Typical",
        "topic_message('  SPACE Travel ')"
      ],
      [
        "One letter",
        "topic_message('X')"
      ],
      [
        "Blank",
        "topic_message('  ')"
      ]
    ]
  },
  "lists": {
    "solution": "def shortlist(items, n):\n    if n <= 0:\n        return []\n    return items[:n]\n",
    "cases": [
      [
        "Typical",
        "shortlist(['art', 'robotics', 'music'], 2)"
      ],
      [
        "Empty list",
        "shortlist([], 3)"
      ],
      [
        "More than available",
        "shortlist(['art'], 5)"
      ],
      [
        "Invalid count",
        "shortlist(['art'], -1)"
      ]
    ]
  },
  "iterating-lists": {
    "solution": "def clean_notes(notes):\n    cleaned = []\n    for note in notes:\n        if isinstance(note, str) and note.strip():\n            cleaned.append(note.strip())\n    return cleaned\n",
    "cases": [
      [
        "Typical",
        "clean_notes(['  hello ', 'world'])"
      ],
      [
        "Empty",
        "clean_notes([])"
      ],
      [
        "Spaces",
        "clean_notes([' ', 'a ', ''])"
      ],
      [
        "Wrong types",
        "clean_notes([None, 4, ' valid '])"
      ]
    ]
  },
  "dictionaries": {
    "solution": "def display_label(record):\n    label = record.get(\"label\")\n    if isinstance(label, str) and label.strip():\n        return label.strip()\n    return \"Unknown\"\n",
    "cases": [
      [
        "Typical",
        "display_label({'label': ' music '})"
      ],
      [
        "Missing",
        "display_label({})"
      ],
      [
        "Blank",
        "display_label({'label': '  '})"
      ],
      [
        "Wrong type",
        "display_label({'label': 3})"
      ]
    ]
  },
  "functions": {
    "solution": "def reply_for(question):\n    clean = question.strip()\n    if not clean:\n        return \"Ask a question\"\n    return \"Question: \" + clean\n",
    "cases": [
      [
        "Typical",
        "reply_for('What is AI?')"
      ],
      [
        "Trim",
        "reply_for('  Hello  ')"
      ],
      [
        "Blank",
        "reply_for('   ')"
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
    "solution": "def build_prompt(question):\n    clean = question.strip()\n    if not clean:\n        return \"\"\n    return \"Use the catalogue only.\" + \"\\nQuestion: \" + clean\n",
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
    "solution": "def safe_category(result):\n    category = result.get(\"category\")\n    score = result.get(\"score\")\n    if category in [\"art\", \"music\", \"sport\"] and type(score) is int and 80 <= score <= 100:\n        return category\n    return \"review\"\n",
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
    "solution": "def ask_model(question, send):\n    clean = question.strip()\n    if not clean:\n        return \"Ask a question\"\n    try:\n        reply = send(clean)\n    except ValueError:\n        return \"Model unavailable\"\n    if not isinstance(reply, str) or not reply.strip():\n        return \"Model unavailable\"\n    return reply.strip()\n",
    "cases": [
      [
        "Typical",
        "ask_model('  Hello ', lambda question: ' Reply: ' + question + ' ')"
      ],
      [
        "Blank input",
        "ask_model(' ', lambda question: 1 / 0)"
      ],
      [
        "Empty reply",
        "ask_model('Hello', lambda question: '')"
      ],
      [
        "Missing reply",
        "ask_model('Hello', lambda question: None)"
      ],
      [
        "Unavailable",
        "ask_model('Hello', lambda question: int('unavailable'))"
      ]
    ]
  },
  "independent-project": {
    "solution": "def should_query(question, matches):\n    return isinstance(question, str) and bool(question.strip()) and isinstance(matches, list) and bool(matches)\n",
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
