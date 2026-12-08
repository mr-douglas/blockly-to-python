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
        "If you insert score = score + 3 before print, what changes?",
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
        "Recognise integers, floats, strings and Boolean values.",
        'print(3)\nprint(1.5)\nprint("Ready")\nprint(True)',
        'Which value is an integer and which is a float? Predict what happens if you put quotes around 1.5.',
        "3 is an integer and 1.5 is a float. Putting quotes around 1.5 makes it look the same when printed, but Python stores it as text.",
        "Give message a string, attempts an integer and enabled a Boolean. Set wait_seconds to the float 0.75. Keep the print lines to display the types and the wait time.",
        'message = 0\nattempts = "3"\nwait_seconds = "0.75"\nenabled = "True"\n\nprint(type(message))\nprint(type(attempts))\nprint(type(wait_seconds))\nprint(type(enabled))\nprint(wait_seconds)',
        'message = "Ready"\nattempts = 3\nwait_seconds = 0.75\nenabled = True\n\nprint(type(message))\nprint(type(attempts))\nprint(type(wait_seconds))\nprint(type(enabled))\nprint(wait_seconds)',
        [("Four data types", None)],
        "Only text needs quotes. Remove the quotes around 0.75 so Python reads it as a float. True starts with a capital T. The type of wait_seconds should be float.",
        "Use numbers for counts, text for messages, and True or False for whether the model is ready.",
        'After your code passes, try a wait time of 1, then 1.0. Run both versions and compare their type labels.',
        "Why might two values that look the same in the output still be different in Python?",
        image=("data-types", "Print an integer, a decimal, a string and a Boolean.")),
    lesson("operators", "Operators and expressions",
        "Use arithmetic to calculate a total and a comparison to check a limit.",
        "print(5 + 3)",
        "What would 5 + 3 * 2 print? How could you make addition happen first?",
        "The * sign means multiply. Python multiplies first, so it prints 11. Write (5 + 3) * 2 to print 16.",
        "Add prompt_size, reply_limit and overhead to get the total. Print it. On the next line, print True if the total is at most budget and False otherwise. Use a comparison expression.",
        "total = prompt_size\nprint(total)\n# Print the result of comparing total with budget.",
        "total = prompt_size + reply_limit + overhead\nprint(total)\nprint(total <= budget)",
        [("Typical", None, "prompt_size = 40\nreply_limit = 100\noverhead = 8\nbudget = 160"),
         ("Exactly fits", None, "prompt_size = 40\nreply_limit = 100\noverhead = 8\nbudget = 148"),
         ("Over budget", None, "prompt_size = 40\nreply_limit = 100\noverhead = 8\nbudget = 147")],
        "The expression total <= budget means total is less than or equal to budget. It produces a Boolean you can print directly.",
        "Estimate whether the input and answer will fit in a request budget.",
        "Predict what changes if the reply allowance is doubled. Try it by changing the expression for total.",
        "Which symbol makes the exact budget count as a fit?",
        image=("operators", "Print the addition expression 5 plus 3.")),
    lesson("selection", "Selection",
        "Choose a branch with if, elif and else.",
        """
        score = 10
        if score >= 10:
            print("You win!")
        else:
            print("Keep collecting!")
        """,
        "Which branch runs at exactly 10? What changes if the condition is score > 10?",
        "With >= the first branch runs at 10. With >, 10 goes to the else branch.",
        "Use the given score. Print invalid if the score is below 0. For the remaining scores, print accept for 80 or above and review otherwise.",
        'if score >= 80:\n    print("accept")\nelse:\n    print("review")',
        'if score < 0:\n    print("invalid")\nelif score >= 80:\n    print("accept")\nelse:\n    print("review")',
        [("Typical", None, "score = 94"), ("Threshold", None, "score = 80"),
         ("Below threshold", None, "score = 79"), ("Invalid", None, "score = -1")],
        "Put the negative-score check first, then use elif to check another condition. elif means else if. Python runs the first matching branch. Indent each print line under its branch.",
        "Show uncertain model responses to a person for review.",
        "Add a separate review message for a score below 50.",
        "What would happen to a score of -1 if the invalid branch were removed?",
        image=("if-else", "If score is at least 10, print You win! Otherwise print Keep collecting!")),
    lesson("boolean-logic", "Boolean logic",
        "Combine conditions with and, or and not.",
        "print(True and False)",
        "What changes if you replace and with or?",
        "and gives False here because both sides must be true. or gives True because at least one side is true.",
        "Assign a Boolean to can_send and print it. It should be True only if there is consent, the allowance is above zero, and the sample contains no personal data.",
        "can_send = consent\nprint(can_send)",
        "can_send = consent and allowance > 0 and not has_personal_data\nprint(can_send)",
        [("Typical", None, "consent = True\nallowance = 3\nhas_personal_data = False"),
         ("Budget boundary", None, "consent = True\nallowance = 0\nhas_personal_data = False"),
         ("Personal data", None, "consent = True\nallowance = 1\nhas_personal_data = True"),
         ("Missing consent", None, "consent = False\nallowance = 3\nhas_personal_data = False")],
        "Join all three checks with and. not changes True to False and False to True.",
        "Check an application’s rules before requesting an AI response.",
        "Use an if statement to print a short explanation when can_send is False.",
        "Why would or permit requests you meant to stop?",
        image=("boolean-logic", "Print true and false using a Blockly Boolean expression.")),
    lesson("count-controlled-loops", "Count-controlled loops",
        "Use for and range to repeat an action a set number of times.",
        'for number in range(3):\n    print("Spawn a coin!")',
        "How many lines print? Is the stop value 3 included in range(3)?",
        "Three lines print. range(3) supplies 0, 1 and 2. The stop value is excluded.",
        "Use a for loop to print the draft numbers from 1 to draft_count, one per line. If the count is zero, print nothing. If the count is negative, print Invalid count.",
        "for number in range(draft_count):\n    print(number)",
        'if draft_count < 0:\n    print("Invalid count")\nelse:\n    for number in range(1, draft_count + 1):\n        print(number)',
        [("Typical", None, "draft_count = 3"), ("One draft", None, "draft_count = 1"),
         ("Zero drafts", None, "draft_count = 0"), ("Invalid", None, "draft_count = -2")],
        "Use range(1, draft_count + 1). With two values, range starts at the first and stops just before the second. Indent the print line under for.",
        "Give each draft in a batch its own number.",
        "Change the program so it starts numbering at 10 instead of 1.",
        "Why do you need draft_count + 1 in this range?",
        image=("loops", "Repeat three times and print Spawn a coin! each time.")),
    lesson("condition-controlled-loops", "Condition-controlled loops",
        "Repeat while a condition is true and update the value that makes it stop.",
        "remaining = 3\nwhile remaining > 0:\n    print(remaining)\n    remaining = remaining - 1",
        "What would happen if you removed the last line?",
        "The loop would keep printing 3. Nothing would make the condition false.",
        "Spend as many full requests as fit in budget and print the count. If cost is zero or negative, or budget is negative, print Invalid budget instead.",
        "count = 0\n# Check the inputs, then keep spending while another request fits.\nprint(count)",
        """
        if cost <= 0 or budget < 0:
            print("Invalid budget")
        else:
            count = 0
            while budget >= cost:
                budget = budget - cost
                count = count + 1
            print(count)
        """,
        [("Typical", None, "budget = 11\ncost = 3"), ("Exact fit", None, "budget = 9\ncost = 3"),
         ("Empty budget", None, "budget = 0\ncost = 2"), ("Invalid cost", None, "budget = 8\ncost = 0")],
        "Check the inputs before the loop. Subtract cost and increase count inside the loop. Print the count after the loop ends.",
        "Set a limit on the number of times an application tries a request.",
        "Print the unused budget on a second line.",
        "Which line guarantees that the loop will eventually finish?",
        debug=("remaining = 3\nwhile remaining > 0:\n    print(remaining)",
               "Fix the loop so it stops after printing 3, 2 and 1.")),
    lesson("strings", "Strings and user-facing text",
        "Normalise text with strip and lower, then join strings with +.",
        'name = "  ROBIN  "\nprint("Hello, " + name.strip().lower())',
        "Which operation changes the spaces and which changes the case?",
        "strip removes leading and trailing spaces. lower changes letters to lowercase. Both are methods, operations written after a dot on a value.",
        "Clean the given topic text by trimming it and making it lowercase. Print Topic: followed by a space and the cleaned text. Print No topic for blank input.",
        'cleaned = topic\nprint("Topic: " + cleaned)',
        'cleaned = topic.strip().lower()\nif cleaned == "":\n    print("No topic")\nelse:\n    print("Topic: " + cleaned)',
        [("Typical", None, "topic = '  SPACE Travel '"), ("One letter", None, "topic = 'X'"),
         ("Blank", None, "topic = '  '")],
        "Store the result of both methods in cleaned. Compare it with the empty string before you join it to the label.",
        "Normalise a form input before adding it to a prompt.",
        "Preserve the capitalisation in the message by removing the lower() call.",
        "Does strip change the original value of topic or return new text?"),
    lesson("lists", "Lists and shortlists",
        "Store several values in a list, then use indexes and slices.",
        'inventory = ["coin", "key", "potion"]\nprint(inventory)',
        "Predict the output. Then change the last line to print(inventory[0]).",
        "The example prints the whole list. inventory[0] prints coin because indexing starts at zero.",
        "Print a list containing the first n entries in items. If n is zero or negative, print an empty list. If there are fewer than n entries, print all the available entries.",
        "shortlist = items\nprint(shortlist)",
        """
        if n <= 0:
            shortlist = []
        else:
            shortlist = items[:n]
        print(shortlist)
        """,
        [("Typical", None, "items = ['art', 'robotics', 'music']\nn = 2"),
         ("Empty list", None, "items = []\nn = 3"),
         ("More than available", None, "items = ['art']\nn = 5"),
         ("Invalid count", None, "items = ['art']\nn = -1")],
        "items[:n] takes a slice from the start up to, but excluding, index n. A slice can end beyond the list. Use [] for the empty list.",
        "Send a shortlist of relevant results to the model.",
        "Try printing items[1:] to see what leaving out the end does.",
        "Why is a slice useful when fewer results exist than you requested?",
        image=("lists", "Store coin, key and potion in inventory and print the list.")),
    lesson("iterating-lists", "Iterating through lists",
        "Loop through a list and build a new list from the entries you want.",
        'words = [" art ", "", "music"]\nfor word in words:\n    if word.strip() != "":\n        print(word.strip())',
        "Why does this print two lines even though there are three items?",
        "The loop takes one word at a time. The condition is false for the empty string, so that word is skipped.",
        "The notes list contains only strings. Print a new list containing every non-blank note, with spaces trimmed, in its original order.",
        "cleaned = []\n# Process each note here.\nprint(cleaned)",
        """
        cleaned = []
        for note in notes:
            text = note.strip()
            if text != "":
                cleaned.append(text)
        print(cleaned)
        """,
        [("Typical", None, "notes = ['  hello ', 'world']"), ("Empty", None, "notes = []"),
         ("Blank entries", None, "notes = [' ', 'a ', '']")],
        "Use for note in notes to read each item. cleaned.append(text) adds one item to the end of the new list. Keep the final print outside the loop.",
        "Clean sample text before starting a batch of AI requests.",
        "Use a second variable to count how many blank entries you skipped.",
        "What would change if you indented the final print inside the loop?"),
    lesson("dictionaries", "Dictionaries and structured data",
        "Read named fields from a record and supply a default for missing data.",
        'result = {"label": "music", "score": 80}\nprint(result["label"])\nprint(result.get("source", "unknown"))',
        "What is printed for source? What would result['source'] do instead?",
        "get returns the supplied default. Square brackets would raise KeyError for a missing key.",
        "The record may contain a text label or have no label at all. Print the label without surrounding spaces. Print Unknown if it is missing or blank.",
        'label = record["label"]\nprint(label)',
        'label = record.get("label", "").strip()\nif label == "":\n    print("Unknown")\nelse:\n    print(label)',
        [("Typical", None, "record = {'label': ' music '}"), ("Missing", None, "record = {}"),
         ("Blank", None, "record = {'label': '  '}")],
        "Use record.get with an empty-string default, then strip the result and check for blank text.",
        "Show a result card even when a model leaves a field out.",
        "Read a second field called source and display No source when it is missing.",
        "When would you prefer brackets over get?"),
    lesson("functions", "Functions and reusable behaviour",
        "Give an operation a name, call it and use the value it returns.",
        'def award_coin():\n    print("+1 coin!")\n\naward_coin()',
        "When does the line inside award_coin run? What happens if the final line is removed?",
        "The print statement runs when the function is called. The task below uses return to give a value back to the caller.",
        "Define a function named ready_message with empty parentheses. Inside it, return the string Ready to help. The checker calls your function and reads the returned value.",
        'def ready_message():\n    print("Ready to help")',
        'def ready_message():\n    return "Ready to help"',
        [("Return a message", "ready_message()")],
        "Keep the def line and its colon. Change the indented print line to return the string. return hands a value back to whoever called the function.",
        "Give a repeated step in your application a name so you can call it from more than one place.",
        "Try print(ready_message()) in the example editor after defining the function. Describe what the function does and what print does.",
        "If the function prints the right words but returns nothing, what will another part of the program receive?",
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
        "text and limit are parameters, names for the two inputs. len(text) counts characters. At most includes equality, so use <= and check that limit is non-negative.",
        "Protect the model from excessively long inputs.",
        "Add a third parameter for a minimum permitted length.",
        "Which case caught the off-by-one bug?"),
    lesson("imports", "Importing a library",
        "Import and use a standard Python library to solve one part of a problem.",
        "import math\nprint(math.ceil(17 / 5))",
        "17 items go into batches of five. Why do you need to round 17 / 5 up?",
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
        "Import math above the function. math.ceil rounds a number up to the next whole number, including the same number if it is already whole. Test size before dividing.",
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
        "Invalid strings raise ValueError and None, Python’s missing-value marker, raises TypeError here. Write except (ValueError, TypeError): to handle both in the same block.",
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
            if clean == "":
                return ""
            return "Use the catalogue only." + "\\nQuestion: " + clean
        """,
        [("Typical", "build_prompt(' Where is chess club? ')"), ("One word", "build_prompt('When?')"),
         ("Blank", "build_prompt('   ')")],
        "Put a newline between the fixed instruction and the cleaned input. The example writes a newline as a backslash followed by n.",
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
            if category in ["art", "music", "sport"] and type(score) == int and score >= 80 and score <= 100:
                return category
            return "review"
        """,
        [("Typical", "safe_category({'category': 'music', 'score': 92})"),
         ("Boundary", "safe_category({'category': 'art', 'score': 80})"),
         ("Low confidence", "safe_category({'category': 'sport', 'score': 79})"),
         ("Unexpected label", "safe_category({'category': 'electronics', 'score': 98})"),
         ("Invalid or missing", "safe_category({'category': 'music', 'score': '98'})"), ("Missing", "safe_category({})")],
        "category in the allowed list checks membership. type(score) == int checks for a whole-number value. Use score >= 80 and score <= 100 after checking the type.",
        "Use this function to route incoming model answers to a category or to a human.",
        "Return a reason explaining each review outcome.",
        "What other checks would you need if this model result triggered an action?"),
    lesson("local-models", "Calling a local model",
        "Write a function that can use a recorded response or a local model through the same interface.",
        '''
        def recorded(prompt):
            return "Practice reply"

        def ask(question, send):
            return send(question)

        print(ask("Explain photosynthesis", recorded))
        ''',
        "Why is recorded written without parentheses in the last line?",
        "We give ask the function itself. Inside ask, send(question) calls the supplied function. A function that contacts a model can take the place of recorded.",
        "Complete ask_model(question, send). Strip the question. Return Ask a question for blank input without calling send. Otherwise call send once with the stripped question. Return its non-blank, trimmed reply, or Model unavailable if it returns blank, returns None, or raises ValueError.",
        "def ask_model(question, send):\n    return send(question)",
        """
        def ask_model(question, send):
            clean = question.strip()
            if clean == "":
                return "Ask a question"
            try:
                reply = send(clean)
            except ValueError:
                return "Model unavailable"
            if type(reply) != str or reply.strip() == "":
                return "Model unavailable"
            return reply.strip()
        """,
        [("Typical", "ask_model('  Hello ', recorded)", 'def recorded(question):\n    return " Reply: " + question + " "'),
         ("Blank input", "ask_model(' ', recorded)", 'def recorded(question):\n    raise AssertionError("Should not be called")'),
         ("Empty reply", "ask_model('Hello', recorded)", 'def recorded(question):\n    return ""'),
         ("Missing reply", "ask_model('Hello', recorded)", 'def recorded(question):\n    return None'),
         ("Unavailable", "ask_model('Hello', recorded)", 'def recorded(question):\n    return int("unavailable")')],
        "Check for blank input before calling send. Use try and except ValueError around the call. Check type(reply) == str before using strip().",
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
            return type(question) == str and question.strip() != "" and type(matches) == list and matches != []
        """,
        [("Typical", "should_query('What clubs?', ['Robotics'])"), ("No matches", "should_query('What clubs?', [])"),
         ("Blank", "should_query('  ', ['Art'])"), ("Invalid", "should_query(None, None)")],
        "Check types before applying operations. Compare the stripped question with an empty string and the matches with an empty list.",
        "Submit readable Python, a short description, a sample run, and tests for a typical input, a boundary, and a failure. Explain what the model does and what your Python checks.",
        "Compare two local models on the same inputs, or add a teacher-approved second model for a distinct task.",
        "Which check prevents your most serious failure? Show the evidence from a test."),
]


TEACHING_NOTES = {
    "variables": "An equals sign assigns a value to a name. When the same name appears on both sides, Python works out the right side first and then stores the result.",
    "data-types": "In the example, 3 is an int and 1.5 is a float. A number written with a decimal point, such as 3.0, is a float even if its fractional part is zero. Python calls text str and a true-or-false value bool. Use type() to inspect a value.",
    "selection": "A colon introduces a branch and an indent shows which lines belong to it. Add elif between if and else to try a second condition when the first is false.",
    "lists": "Square brackets enclose a list. A number inside brackets after the list name selects an item. A colon inside those brackets makes a slice, such as inventory[:2] for the first two items.",
    "dictionaries": "A dictionary uses braces and holds key-value pairs. In the example, label is a key and music is its value. The get method can supply a default if a key is absent.",
    "functions": "The def line names a function. Its indented body runs only when the function is called with parentheses. In the task, return sends text back to the caller so another part of the program can use it.",
    "parameters-and-tests": "Parameters are names for the inputs on a def line. Arguments are the actual values in a call. In fits('hello', 5), the first argument becomes text and the second becomes limit.",
    "imports": "A library groups reusable code. import math makes the math library available. The dot in math.ceil selects the function named ceil from that library, and / divides.",
    "errors": "int attempts to convert input to a whole number. try runs code that might raise an error. except catches a named kind of error and gives the program another path.",
    "model-responses": "Check the type before comparing a score. type(score) == int is true only for an integer. Checking category in a list tests whether the category is present.",
    "independent-project": "In the downloadable example, start by changing the catalogue and testing guide(). Treat the Ollama request and command-line setup as supplied code while you practise your own checks.",
}
