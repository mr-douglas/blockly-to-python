"""Editable lesson content. Start, solution and examples are ordinary Python."""
from textwrap import dedent


def code(text):
    return dedent(text).strip("\n") + "\n"


def lesson(slug, title, goal, example, predict, reveal, task, starter, solution,
           cases, hint, apply, extend, reflect, image=None, debug=None):
    return dict(slug=slug, title=title, goal=goal, example=code(example),
                predict=predict, reveal=reveal, task=task, starter=code(starter),
                solution=code(solution), cases=cases, hint=hint, apply=apply,
                extend=extend, reflect=reflect, image=image, debug=debug)


LESSONS = [
    lesson("blocks-to-python", "From blocks to Python",
        "Read, run and change your first Python statements.",
        'print("Ready")\nprint("Go!")',
        "What will print first? What changes when you move the second line above the first?",
        "It prints Ready and then Go! Moving a print statement changes the order.",
        "Change the two print statements so they display Hello, Python! and then 7 on separate lines.",
        'print("Ready")\nprint(2 + 3)',
        'print("Hello, Python!")\nprint(7)',
        [("Example", None)],
        "Keep quotes around the message. The second line should evaluate to 7.",
        "Print a start message when your AI application opens.",
        "Print a third line that tells users what to enter.",
        "What does print do with text between quotation marks?",
        image=("blocks-to-gdscript", "Two connected Blockly print blocks display Ready and then Go!"),
        debug=('print("Ready"\nprint(5)', "Find the missing closing parenthesis. The repaired program prints Ready and 5.")),
    lesson("variables", "Variables and application state",
        "Create and update a named value that an application needs to remember.",
        "score = 0\nprint(score)",
        "If you insert score += 3 before print, what changes?",
        "The program prints 3. The update reads the old score and adds 3.",
        "A demo application starts with 8 requests left. Print that starting value. Then use 3 requests by subtracting 3 from requests_left, and print the new value. The output should be 8 and then 5, on separate lines.",
        """
        requests_left = 8
        print(requests_left)
        # Update requests_left below, then print it again.
        """,
        """
        requests_left = 8
        print(requests_left)
        requests_left = requests_left - 3
        print(requests_left)
        """,
        [("Before and after", None)],
        "Write requests_left = requests_left - 3. Python reads the current value on the right, subtracts 3, and stores the result back in the same variable.",
        "Choose a value your application needs to remember, such as how many messages it has received. Give it a starting value, print it, then change it and print it again.",
        "After your code passes, change the starting value to 3 and use Run code again. Predict the new output, then compare it with what the program prints.",
        "What would happen if you wrote requests_left = 3 instead of requests_left = requests_left - 3?",
        image=("variables", "Set score to 0, then print score.")),
    lesson("data-types", "Data types",
        "Recognise integers, decimals, strings and Boolean values.",
        'print(3)\nprint(1.5)\nprint("Ready")\nprint(True)',
        "Would 3 and \"3\" behave the same when you add 1?",
        "No. 3 is an integer. Convert text with int before using it in arithmetic.",
        "Return the integer from a string of decimal digits. Ignore surrounding spaces. Return -1 for blank or invalid text, including negative numbers. Inputs are strings.",
        "def read_count(text):\n    clean = text\n    return -1",
        """
        def read_count(text):
            clean = text.strip()
            if clean and all(char in "0123456789" for char in clean):
                return int(clean)
            return -1
        """,
        [("Typical", "read_count(' 12 ')"), ("Zero", "read_count('0')"), ("Blank", "read_count('  ')"),
         ("Invalid", "read_count('3.5')"), ("Negative", "read_count('-4')")],
        "Strip spaces, then check the text is non-empty and each character is a digit from 0 to 9.",
        "Validate a request limit entered in a form.",
        "Add a separate check for a maximum permitted count.",
        "Why is it useful to validate text before converting it?",
        image=("data-types", "Print the number 3, the decimal 1.5, the text Ready, and the Boolean true.")),
    lesson("operators", "Operators and expressions",
        "Use arithmetic to calculate a total and use comparison to check a limit.",
        "print(5 + 3)",
        "What would 5 + 3 * 2 print? How could you make addition happen first?",
        "It prints 11. Write (5 + 3) * 2 to print 16.",
        "Return prompt_size + reply_limit + overhead. If any of the three counts is negative, return -1.",
        "def estimate_tokens(prompt_size, reply_limit, overhead):\n    return prompt_size",
        """
        def estimate_tokens(prompt_size, reply_limit, overhead):
            if min(prompt_size, reply_limit, overhead) < 0:
                return -1
            return prompt_size + reply_limit + overhead
        """,
        [("Typical", "estimate_tokens(40, 100, 8)"), ("Zero", "estimate_tokens(0, 0, 0)"),
         ("Invalid", "estimate_tokens(4, 10, -1)")],
        "Add the three values. A comparison with 0 can identify an invalid count.",
        "Use an estimate to decide if a request is small enough for your model.",
        "Print a warning if the total is above 512.",
        "Where would you put parentheses if the reply allowance were doubled?",
        image=("operators", "Print the addition expression 5 plus 3.")),
    lesson("selection", "Selection",
        "Choose a branch with if, elif and else.",
        '''
        score = 10
        if score >= 10:
            print("You win!")
        else:
            print("Keep collecting!")
        ''',
        "Which branch runs at exactly 10? What changes if the condition is score > 10?",
        "With >= the first branch runs at 10. With >, 10 goes to the else branch.",
        "Return invalid for a score outside 0–100, accept for 80 or above, and review otherwise.",
        "def route_score(score):\n    if score >= 80:\n        return 'accept'\n    return 'review'",
        """
        def route_score(score):
            if score < 0 or score > 100:
                return "invalid"
            elif score >= 80:
                return "accept"
            return "review"
        """,
        [("Typical", "route_score(94)"), ("Threshold", "route_score(80)"), ("Below", "route_score(79)"),
         ("Invalid high", "route_score(101)"), ("Invalid low", "route_score(-1)")],
        "Check invalid scores first. A score of 101 would also pass the acceptance check.",
        "Show an uncertain classification to a person for review.",
        "Split review into two categories using another threshold.",
        "Why does the order of these checks matter?",
        image=("if-else", "If score is at least 10, print You win! Otherwise print Keep collecting!")),
    lesson("boolean-logic", "Boolean logic",
        "Combine conditions with and, or and not.",
        "print(True and False)",
        "What changes if you replace and with or?",
        "and is False here because both sides must be true. or gives True.",
        "Return True only when there is consent, an allowance above zero, and no personal data in the sample. Return False otherwise.",
        "def can_send(consent, allowance, has_personal_data):\n    return consent",
        """
        def can_send(consent, allowance, has_personal_data):
            return consent and allowance > 0 and not has_personal_data
        """,
        [("Typical", "can_send(True, 3, False)"), ("Budget boundary", "can_send(True, 0, False)"),
         ("Personal data", "can_send(True, 1, True)"), ("Missing consent", "can_send(False, 3, False)"),
         ("Invalid budget", "can_send(True, -1, False)")],
        "All three conditions must hold. Use not to reverse the personal-data flag.",
        "Check the conditions in application code before requesting an AI response.",
        "Return a message explaining why the request was refused.",
        "Why would or permit requests you meant to stop?",
        image=("boolean-logic", "Print true and false using a Blockly Boolean expression.")),
    lesson("count-controlled-loops", "Count-controlled loops",
        "Use for and range to repeat an action a set number of times.",
        'for number in range(3):\n    print("Spawn a coin!")',
        "How many lines print? Is the stop value 3 included in range(3)?",
        "Three lines print. range(3) supplies 0, 1 and 2. The stop value is excluded.",
        "Return a list of labels starting at Draft 1 and ending at Draft n. Return an empty list when n is zero or negative.",
        "def draft_labels(n):\n    labels = []\n    return labels",
        """
        def draft_labels(n):
            labels = []
            for number in range(1, n + 1):
                labels.append("Draft " + str(number))
            return labels
        """,
        [("Typical", "draft_labels(3)"), ("One", "draft_labels(1)"), ("Zero", "draft_labels(0)"),
         ("Invalid", "draft_labels(-2)")],
        "Use range(1, n + 1). Convert the number to text with str().",
        "Give each draft in a batch a visible label.",
        "Try adding the batch name to every label.",
        "Why do you need n + 1 in this range?",
        image=("loops", "Repeat three times and print Spawn a coin! each time.")),
    lesson("condition-controlled-loops", "Condition-controlled loops",
        "Repeat while a condition is true and update the value that makes the loop stop.",
        "remaining = 3\nwhile remaining > 0:\n    print(remaining)\n    remaining -= 1",
        "What would happen if you removed the last line?",
        "The loop would keep printing 3. Nothing would make the condition false.",
        "Spend as many full requests as fit in budget and return the count. If cost is zero or negative, or budget is negative, return -1. Use a while loop to model spending.",
        "def spend_budget(budget, cost):\n    count = 0\n    return count",
        """
        def spend_budget(budget, cost):
            if cost <= 0 or budget < 0:
                return -1
            count = 0
            while budget >= cost:
                budget -= cost
                count += 1
            return count
        """,
        [("Typical", "spend_budget(11, 3)"), ("Exact", "spend_budget(9, 3)"), ("Empty", "spend_budget(0, 2)"),
         ("Invalid cost", "spend_budget(8, 0)")],
        "Subtract cost and increase count inside the loop. Guard against a zero cost before starting.",
        "Set a bound on retries so an offline model does not trap the user.",
        "Return the unused budget as a second result.",
        "Which line guarantees that the loop will eventually finish?",
        debug=("remaining = 3\nwhile remaining > 0:\n    print(remaining)",
               "Fix the non-terminating loop so it prints 3, 2 and 1.")),
    lesson("strings", "Strings and user-facing text",
        "Normalise user input using strip, lower and string concatenation.",
        'name = "  ROBIN  "\nprint("Hello, " + name.strip().lower())',
        "Which operation changes the spaces and which changes the case?",
        "strip removes leading and trailing spaces. lower changes letters to lowercase.",
        "Return Topic: followed by a space and the trimmed, lowercase topic. Return No topic for blank input.",
        "def topic_message(text):\n    return 'Topic: ' + text",
        """
        def topic_message(text):
            cleaned = text.strip().lower()
            if cleaned == "":
                return "No topic"
            return "Topic: " + cleaned
        """,
        [("Typical", "topic_message('  SPACE Travel ')"), ("One letter", "topic_message('X')"),
         ("Blank", "topic_message('  ')")],
        "Assign the cleaned text to a variable and test it before concatenating.",
        "Normalise a form input before adding it to a prompt.",
        "Preserve the original capitalisation in the message but use lowercase for matching.",
        "Do string methods change the original string, or return a new one?"),
    lesson("lists", "Lists and shortlists",
        "Store several values together and use indexes and slices safely.",
        'inventory = ["coin", "key", "potion"]\nprint(inventory)',
        "What does the program print? Change the last line to print(inventory[0]).",
        "The program prints the whole list. inventory[0] prints coin because indexing starts at zero.",
        "Return the first n entries in items without changing the original. Return an empty list if n is zero or negative.",
        "def shortlist(items, n):\n    return items",
        """
        def shortlist(items, n):
            if n <= 0:
                return []
            return items[:n]
        """,
        [("Typical", "shortlist(['art', 'robotics', 'music'], 2)"), ("Empty list", "shortlist([], 3)"),
         ("More than available", "shortlist(['art'], 5)"), ("Invalid count", "shortlist(['art'], -1)")],
        "Use a slice with a missing start index. Check the count first.",
        "Send a short list of relevant results to the model.",
        "Add a check that removes duplicates while preserving their original order.",
        "Why is a slice useful when fewer results exist than you requested?",
        image=("lists", "Store coin, key and potion in inventory and print the list.")),
    lesson("iterating-lists", "Iterating through lists",
        "Combine a loop and selection to process each item in a collection.",
        'words = [" art ", "", "music"]\nfor word in words:\n    if word.strip():\n        print(word.strip())',
        "Why does this print two lines even though there are three items?",
        "The empty item has no text after strip, so the condition is false.",
        "Return a new list containing the stripped non-blank strings in order. Skip entries that are not strings.",
        "def clean_notes(notes):\n    cleaned = []\n    return cleaned",
        """
        def clean_notes(notes):
            cleaned = []
            for note in notes:
                if isinstance(note, str) and note.strip():
                    cleaned.append(note.strip())
            return cleaned
        """,
        [("Typical", "clean_notes(['  hello ', 'world'])"), ("Empty", "clean_notes([])"),
         ("Spaces", "clean_notes([' ', 'a ', ''])"), ("Wrong types", "clean_notes([None, 4, ' valid '])")],
        "Check that an entry is a string before using strip().",
        "Clean rows of sample input before starting a batch.",
        "Count how many entries were skipped.",
        "Why is isinstance placed before strip in the condition?"),
    lesson("dictionaries", "Dictionaries and structured data",
        "Read named fields from a record and supply a default for missing data.",
        'result = {"label": "music", "score": 0.8}\nprint(result["label"])\nprint(result.get("source", "unknown"))',
        "What is printed for source? What would result['source'] do instead?",
        "get returns the supplied default. Square brackets would raise KeyError for a missing key.",
        "Return a model record’s non-blank string label with surrounding spaces removed. Return Unknown if the label is missing, blank or the wrong type. The record is a dictionary.",
        "def display_label(record):\n    return record['label']",
        """
        def display_label(record):
            label = record.get("label")
            if isinstance(label, str) and label.strip():
                return label.strip()
            return "Unknown"
        """,
        [("Typical", "display_label({'label': ' music '})"), ("Missing", "display_label({})"),
         ("Blank", "display_label({'label': '  '})"), ("Wrong type", "display_label({'label': 3})")],
        "Read the field with get and check its type before using a string method.",
        "Show a result card even when a model leaves a field out.",
        "Display a confidence field only if it is a number.",
        "When would you prefer brackets over get?"),
    lesson("functions", "Functions and reusable behaviour",
        "Give an operation a name, call it and use the value it returns.",
        'def award_coin():\n    print("+1 coin!")\n\naward_coin()',
        "When does the line inside award_coin run? What happens if the final line is removed?",
        "The print statement runs when the function is called. The task below uses return to give a value back to the caller.",
        "Write reply_for(question). Trim the text. Return Ask a question if it is blank. Otherwise return Question: followed by a space and the trimmed text.",
        "def reply_for(question):\n    pass",
        """
        def reply_for(question):
            clean = question.strip()
            if not clean:
                return "Ask a question"
            return "Question: " + clean
        """,
        [("Typical", "reply_for('What is AI?')"), ("Trim", "reply_for('  Hello  ')"), ("Blank", "reply_for('   ')")],
        "Store the stripped question and use return in both paths.",
        "Make a separate function for preparing input before the model call.",
        "Add a second function that calls reply_for and prints its returned text.",
        "Why is a return value easier to test than a print statement?",
        image=("functions", "Define award_coin to print +1 coin!, then call award_coin.")),
    lesson("parameters-and-tests", "Parameters and test cases",
        "Use a function parameter to vary a rule and test it at the boundary.",
        'def fits(text, limit):\n    return len(text) <= limit\n\nprint(fits("hello", 5))',
        "Should a five-character input fit with a limit of five? Predict the result of changing <= to <.",
        "With <= it fits. With <, the same input is rejected.",
        "Return True if text has at most limit characters and limit is non-negative. Count every character, including spaces.",
        "def fits(text, limit):\n    return len(text) < limit",
        """
        def fits(text, limit):
            return limit >= 0 and len(text) <= limit
        """,
        [("Typical", "fits('cat', 8)"), ("Exact boundary", "fits('hello', 5)"), ("One over", "fits('abcd', 3)"),
         ("Empty at zero", "fits('', 0)"), ("Invalid limit", "fits('', -1)")],
        "At most includes equality. Add a specific test for negative limits.",
        "Protect the model from excessively long inputs.",
        "Add a second parameter for a minimum permitted length.",
        "Which case caught the off-by-one bug?"),
    lesson("imports", "Importing a library",
        "Import and use a standard Python library to solve one part of a problem.",
        "import math\nprint(math.ceil(17 / 5))",
        "Why would floor give the wrong number of batches for 17 items?",
        "17 divided by 5 is 3.4. Four batches are needed, so use ceil.",
        "Import math. Complete batch_count to return the number of batches needed for items with capacity size. Return -1 for a negative item count or a non-positive size.",
        "def batch_count(items, size):\n    return 0",
        """
        import math

        def batch_count(items, size):
            if items < 0 or size <= 0:
                return -1
            return math.ceil(items / size)
        """,
        [("Typical", "batch_count(17, 5)"), ("Exact", "batch_count(15, 5)"), ("Empty", "batch_count(0, 5)"),
         ("Invalid size", "batch_count(4, 0)"), ("Invalid count", "batch_count(-1, 5)")],
        "Import math above the function. Guard against division by zero first.",
        "Batch a folder of documents before sending them through a small local model.",
        "Calculate the length of the final batch as well.",
        "What does the math prefix tell you about ceil?"),
    lesson("errors", "Handling errors",
        "Use a specific exception handler when an operation may fail.",
        'try:\n    print(int("oops"))\nexcept ValueError:\n    print("Enter a whole number")',
        "If the input changes to '12', which branch runs?",
        "int succeeds and prints 12. The except block only runs after ValueError.",
        "Return an integer parsed from a string. Return 0 for invalid text, blank text or None. Negative integers are allowed.",
        "def parse_quantity(text):\n    return int(text)",
        """
        def parse_quantity(text):
            try:
                return int(text)
            except (ValueError, TypeError):
                return 0
        """,
        [("Typical", "parse_quantity(' 14 ')"), ("Negative", "parse_quantity('-4')"),
         ("Blank", "parse_quantity('')"), ("Invalid format", "parse_quantity('nine')"),
         ("Missing", "parse_quantity(None)")],
        "Invalid strings raise ValueError and None raises TypeError. Catch only the expected exceptions.",
        "Keep an application running when an optional field has unexpected data.",
        "Return a separate flag that tells you whether parsing succeeded.",
        "Why should you catch particular exceptions instead of catching everything?"),
    lesson("prompts", "Building a model prompt",
        "Keep application instructions and a user question separate in a request.",
        'question = "Where is the art club?"\nprint("Use the catalogue only." + "\\nQuestion: " + question)',
        "Where will a line break appear? Which part comes from the user?",
        "The line break comes before Question:. The variable supplies the last part.",
        "Return an empty string for a blank question. Otherwise return Use the catalogue only. on the first line and Question: followed by the trimmed question on the second line.",
        "def build_prompt(question):\n    return question",
        """
        def build_prompt(question):
            clean = question.strip()
            if not clean:
                return ""
            return "Use the catalogue only." + "\\nQuestion: " + clean
        """,
        [("Typical", "build_prompt(' Where is chess club? ')"), ("One word", "build_prompt('When?')"),
         ("Blank", "build_prompt('   ')")],
        "Put a newline between the fixed instruction and the cleaned input.",
        "Keep the prompt-building function separate from the model request.",
        "Add a source passage as a third separate field or line.",
        "Why should permission checks stay in Python even when the prompt tells a model what to do?"),
    lesson("model-responses", "Checking a model response",
        "Check structured model output before displaying it to users.",
        'result = {"category": "music", "score": 85}\nif result.get("category") in ["art", "music", "sport"]:\n    print(result["category"])',
        "What happens if the model returns electronics?",
        "It is outside the allowed list. The application should use a fallback.",
        "Return category only if it is art, music or sport and score is an integer from 80 to 100 inclusive. Otherwise return review. The record is a dictionary.",
        "def safe_category(result):\n    return result.get('category', 'review')",
        """
        def safe_category(result):
            category = result.get("category")
            score = result.get("score")
            if category in ["art", "music", "sport"] and type(score) is int and 80 <= score <= 100:
                return category
            return "review"
        """,
        [("Typical", "safe_category({'category': 'music', 'score': 92})"),
         ("Boundary", "safe_category({'category': 'art', 'score': 80})"),
         ("Low confidence", "safe_category({'category': 'sport', 'score': 79})"),
         ("Unexpected label", "safe_category({'category': 'electronics', 'score': 98})"),
         ("Invalid or missing", "safe_category({'category': 'music', 'score': '98'})"), ("Missing", "safe_category({})")],
        "Check membership and the score type before comparing the number.",
        "Use this function to route incoming model answers to a category or to a human.",
        "Return a reason explaining each review outcome.",
        "What other checks would you need if this model result triggered an action?"),
    lesson("local-models", "Calling a local model",
        "Write a function that can use a recorded response or a local model through the same interface.",
        '''
        def recorded(prompt):
            return "Practice reply"

        print(recorded("Explain photosynthesis"))
        ''',
        "Where could you replace the recorded function with a real model call?",
        "Pass a different function into the application. The rest of the application can keep the same interface.",
        "Complete ask_model(question, send). Strip the question. Return Ask a question for blank input without calling send. Otherwise call send once with the stripped question. Return its non-blank, trimmed reply, or Model unavailable if it returns blank, returns None, or raises ValueError.",
        "def ask_model(question, send):\n    return send(question)",
        """
        def ask_model(question, send):
            clean = question.strip()
            if not clean:
                return "Ask a question"
            try:
                reply = send(clean)
            except ValueError:
                return "Model unavailable"
            if not isinstance(reply, str) or not reply.strip():
                return "Model unavailable"
            return reply.strip()
        """,
        [("Typical", "ask_model('  Hello ', lambda question: ' Reply: ' + question + ' ')"),
         ("Blank input", "ask_model(' ', lambda question: 1 / 0)"),
         ("Empty reply", "ask_model('Hello', lambda question: '')"),
         ("Missing reply", "ask_model('Hello', lambda question: None)"),
         ("Unavailable", "ask_model('Hello', lambda question: int('unavailable'))")],
        "Check for blank input before calling send. Handle the expected failure, then check the reply.",
        "Run the downloadable Ollama example in desktop Python and compare its recorded and live outputs.",
        "Save one recorded reply as a repeatable test for your application.",
        "Why can the browser test your logic without asking a live model?"),
    lesson("independent-project", "Build and test an AI application",
        "Plan, implement and explain a small application that uses a local model.",
        '''
        def recorded(question):
            return "Try the robotics club."

        print(recorded("What could I join?"))
        ''',
        "Which parts of a club guide could you test before the model is installed?",
        "Input checking, catalogue selection, fallback messages and presentation can all be tested with recorded responses.",
        "Warm-up: write should_query(question, matches). Return True only if question is a non-blank string and matches is a non-empty list. Then build a club guide, letter reader, notice drafter or your own teacher-approved app. Use the downloadable Python example to practise connecting one local model.",
        "def should_query(question, matches):\n    return True",
        """
        def should_query(question, matches):
            return isinstance(question, str) and bool(question.strip()) and isinstance(matches, list) and bool(matches)
        """,
        [("Typical", "should_query('What clubs?', ['Robotics'])"), ("No matches", "should_query('What clubs?', [])"),
         ("Blank", "should_query('  ', ['Art'])"), ("Invalid", "should_query(None, None)")],
        "Use isinstance before accessing values. Use bool to ensure the result is a Boolean.",
        "Submit readable Python, a short description, a sample run, and tests for a typical input, a boundary, and a failure. Explain what the model does and what your Python checks.",
        "Compare two local models on the same inputs, or add a teacher-approved second model for a distinct task.",
        "Which check prevents your most serious failure? Show the evidence from a test."),
]
