"""
AI Interview Simulator: A Smart Python-Based Interview Practice System

This is a beginner-friendly Python mini project.
It uses basic concepts like variables, lists, dictionaries, functions,
loops, if-else statements, string handling, file handling, and exception handling.
"""


def show_welcome_screen():
    print("=" * 60)
    print("AI Interview Simulator".center(60))
    print("A Smart Python-Based Interview Practice System".center(60))
    print("=" * 60)
    print("Welcome! Practice interview questions and get basic feedback.")
    print()


def show_main_menu():
    print("Main Menu")
    print("1. Start Interview Simulator")
    print("2. Resume Analyzer")
    print("3. View Previous Reports")
    print("4. Exit")


def get_menu_choice():
    while True:
        try:
            choice = int(input("Enter your choice: "))
            if 1 <= choice <= 4:
                return choice
            print("Invalid choice. Please enter a number from 1 to 4.")
        except ValueError:
            print("Please enter a number only.")


def get_candidate_name():
    while True:
        name = input("Enter your name: ").strip()
        if name:
            return name
        print("Name cannot be empty. Please enter your name.")


def create_question(question, option_a, option_b, option_c, option_d, answer):
    return {
        "question": question,
        "options": {
            "A": option_a,
            "B": option_b,
            "C": option_c,
            "D": option_d,
        },
        "answer": answer,
        "score": 1,
    }


def get_questions():
    return {
        "Java": [
            create_question("Which feature allows Java to run on different platforms?", "Pointers", "JVM bytecode", "Macros", "Header files", "B"),
            create_question("Which keyword is used to inherit a class in Java?", "implements", "extends", "inherits", "super", "B"),
            create_question("Which method is the entry point of a Java program?", "start()", "run()", "main()", "init()", "C"),
            create_question("Which collection does not allow duplicate elements?", "ArrayList", "HashSet", "LinkedList", "Vector", "B"),
            create_question("What is method overloading?", "Same method name with different parameters", "Changing parent class method behavior", "Hiding variables", "Creating packages", "A"),
            create_question("Which access modifier is most restrictive?", "public", "protected", "default", "private", "D"),
            create_question("Which keyword is used to handle exceptions?", "try", "throwing", "error", "catching", "A"),
            create_question("Which concept binds data and methods together?", "Inheritance", "Encapsulation", "Polymorphism", "Abstraction", "B"),
            create_question("Which interface is commonly used for sorting custom objects?", "Runnable", "Serializable", "Comparator", "Cloneable", "C"),
            create_question("What is the default value of an int instance variable?", "0", "1", "null", "undefined", "A"),
            create_question("Which memory area stores objects in Java?", "Stack", "Heap", "Register", "Method name", "B"),
            create_question("Which statement is true about constructors?", "They have a return type", "They initialize objects", "They must be private", "They cannot be overloaded", "B"),
            create_question("DSA: Which data structure follows FIFO order?", "Stack", "Queue", "Tree", "Graph", "B"),
            create_question("Coding Logic: What is the time complexity of binary search on a sorted array?", "O(n)", "O(log n)", "O(n log n)", "O(1) always", "B"),
        ],
        "Python": [
            create_question("What type of language is Python?", "Compiled only", "Interpreted high-level language", "Assembly language", "Markup language", "B"),
            create_question("Which data type is immutable in Python?", "List", "Dictionary", "Tuple", "Set", "C"),
            create_question("Which keyword defines a function in Python?", "func", "def", "function", "define", "B"),
            create_question("What does len([1, 2, 3]) return?", "2", "3", "4", "Error", "B"),
            create_question("Which symbol is used for comments in Python?", "//", "/* */", "#", "<!-- -->", "C"),
            create_question("Which method adds an item to the end of a list?", "add()", "append()", "insertEnd()", "push()", "B"),
            create_question("What is a dictionary in Python?", "Ordered characters only", "Key-value collection", "Only numbers", "A loop type", "B"),
            create_question("Which block handles runtime errors?", "try-except", "if-else", "for-while", "class-object", "A"),
            create_question("What does range(5) generate?", "1 to 5", "0 to 4", "0 to 5", "5 to 10", "B"),
            create_question("Which keyword creates a class?", "object", "class", "struct", "model", "B"),
            create_question("What is indentation used for in Python?", "Decoration", "Code block structure", "Adding comments", "Importing modules", "B"),
            create_question("Which operator is used for floor division?", "/", "%", "//", "**", "C"),
            create_question("DSA: Which data structure is best for undo operations?", "Queue", "Stack", "Set", "Dictionary", "B"),
            create_question("Coding Logic: Which loop is suitable when the number of iterations is known?", "for loop", "while True only", "try block", "import loop", "A"),
        ],
        "Web Developer": [
            create_question("Which language is used to structure web pages?", "CSS", "HTML", "Python", "SQL", "B"),
            create_question("Which CSS property changes text color?", "font-size", "background", "color", "display", "C"),
            create_question("Which JavaScript method selects an element by ID?", "getElementById()", "queryById()", "selectId()", "findId()", "A"),
            create_question("What does responsive design mean?", "Website works only on desktop", "Website adapts to screen sizes", "Website has no images", "Website uses only tables", "B"),
            create_question("Which HTTP method is commonly used to submit form data?", "POST", "STYLE", "FETCH", "LINK", "A"),
            create_question("Which tag creates a hyperlink?", "<img>", "<a>", "<p>", "<div>", "B"),
            create_question("Which CSS layout is useful for one-dimensional alignment?", "Flexbox", "SQL", "JSON", "DOM", "A"),
            create_question("What is the DOM?", "Database Object Model", "Document Object Model", "Data Output Method", "Design Object Mode", "B"),
            create_question("Which format is commonly used for API data exchange?", "JSON", "PNG", "MP3", "EXE", "A"),
            create_question("Which status code means page not found?", "200", "301", "404", "500", "C"),
            create_question("Which attribute provides alternative image text?", "href", "alt", "src", "class", "B"),
            create_question("Which tool is commonly used for version control?", "Git", "Excel", "Paint", "Notepad", "A"),
            create_question("DSA: Which structure helps manage browser back navigation?", "Stack", "Queue", "Tree", "Matrix", "A"),
            create_question("Coding Logic: Which approach prevents duplicate usernames in a list?", "Use a set/check before adding", "Always append", "Ignore comparison", "Sort only", "A"),
        ],
        "SDE": [
            create_question("What does SDE commonly stand for?", "Software Design Engineer", "Software Development Engineer", "System Data Expert", "Secure Digital Editor", "B"),
            create_question("Which principle means a class should have one main responsibility?", "DRY", "KISS", "Single Responsibility Principle", "Encapsulation only", "C"),
            create_question("Which data structure provides fast key-based lookup?", "Array", "Hash map", "Queue", "Stack", "B"),
            create_question("What is version control used for?", "Tracking code changes", "Only writing emails", "Compressing videos", "Designing logos", "A"),
            create_question("Which testing checks individual functions or modules?", "Unit testing", "Load testing", "Manual deployment", "Graphic testing", "A"),
            create_question("Which database language is used to query relational data?", "HTML", "CSS", "SQL", "XML", "C"),
            create_question("What is an API?", "Interface for software communication", "A keyboard shortcut", "A database row", "A CSS property", "A"),
            create_question("Which complexity is better for large input?", "O(n^2)", "O(n!)", "O(log n)", "O(2^n)", "C"),
            create_question("What is debugging?", "Finding and fixing errors", "Deleting source code", "Changing font size", "Creating passwords", "A"),
            create_question("Which design pattern ensures only one instance of a class?", "Factory", "Singleton", "Observer", "Adapter", "B"),
            create_question("What does CI/CD help with?", "Automated build, test, and deployment", "Only image editing", "Typing speed", "Manual file copying only", "A"),
            create_question("Which is a common code quality practice?", "Code review", "No testing", "Hardcoding secrets", "Ignoring errors", "A"),
            create_question("DSA: Which traversal visits left, root, right in a BST?", "Preorder", "Inorder", "Postorder", "Level order", "B"),
            create_question("Coding Logic: To find the largest number in an array, what should you do?", "Compare each element with current maximum", "Sort characters only", "Use random value", "Check first element only", "A"),
        ],
        "Machine Learning": [
            create_question("What is supervised learning?", "Learning with labeled data", "Learning without data", "Only image editing", "Manual coding without examples", "A"),
            create_question("Which task predicts continuous values?", "Classification", "Regression", "Clustering", "Tokenization", "B"),
            create_question("Which algorithm is commonly used for classification?", "Linear Regression only", "Decision Tree", "Bubble Sort", "Binary Search", "B"),
            create_question("What is overfitting?", "Model performs well on training data but poorly on new data", "Model has no data", "Model is deleted", "Model trains instantly", "A"),
            create_question("Which metric is used for classification accuracy?", "Accuracy", "File size", "Screen width", "Memory address", "A"),
            create_question("What is a feature in ML?", "An input variable", "A website button", "A file extension", "A loop keyword", "A"),
            create_question("What is training data?", "Data used to teach the model", "Only final report", "A UI color", "Server password", "A"),
            create_question("Which library is popular for ML in Python?", "scikit-learn", "Flask only", "Tkinter only", "BeautifulSoup only", "A"),
            create_question("Which process scales data to a common range?", "Normalization", "Compilation", "Routing", "Rendering", "A"),
            create_question("What is clustering?", "Grouping similar data points", "Changing HTML color", "Creating passwords", "Deleting rows randomly", "A"),
            create_question("What is a model in ML?", "A learned pattern used for prediction", "Only a web page", "A monitor", "A database password", "A"),
            create_question("Which split is used to evaluate model performance?", "Test data", "Only training data", "CSS file", "Source folder", "A"),
            create_question("DSA: Which structure stores matrix-like data for ML datasets?", "2D array", "Stack only", "Queue only", "Linked list only", "A"),
            create_question("Coding Logic: Which step should happen before training when data has missing values?", "Handle or fill missing values", "Ignore all rows always", "Delete the program", "Change file name only", "A"),
        ],
        "Artificial Intelligence": [
            create_question("What is Artificial Intelligence?", "Machines performing tasks that need human intelligence", "Only hardware repair", "Only website styling", "A database table", "A"),
            create_question("Which is an example of AI?", "Voice assistant", "Plain text file", "Empty folder", "Keyboard wire", "A"),
            create_question("What is NLP used for?", "Processing human language", "Printing photos", "Cooling CPU", "Drawing boxes only", "A"),
            create_question("Which search method explores level by level?", "DFS", "BFS", "Random search", "Linear regression", "B"),
            create_question("What is a chatbot?", "Program that simulates conversation", "Only a calculator", "A file compressor", "A network cable", "A"),
            create_question("Which field teaches computers to learn from data?", "Machine Learning", "Manual typing", "Spreadsheet formatting", "Cable networking", "A"),
            create_question("What is computer vision?", "Understanding images and videos", "Writing CSS only", "Creating folders", "Audio compression only", "A"),
            create_question("Which is a common AI knowledge representation?", "Rules", "Font size", "Image border", "URL color", "A"),
            create_question("What does heuristic mean in AI search?", "A helpful estimate or rule of thumb", "A syntax error", "A database password", "A keyboard key", "A"),
            create_question("Which term means AI decision bias from unfair data?", "Algorithmic bias", "Code indentation", "File backup", "Screen refresh", "A"),
            create_question("What is reinforcement learning based on?", "Rewards and penalties", "Only CSS", "Only tables", "Manual sorting", "A"),
            create_question("Which AI system recommends movies/products?", "Recommendation system", "Compiler", "Text editor", "Printer driver", "A"),
            create_question("DSA: Which data structure can represent states and connections in AI search?", "Graph", "Stack only", "Array only", "String only", "A"),
            create_question("Coding Logic: In a rule-based AI, what is checked first?", "Condition/rule match", "Font color", "Image size", "File name extension", "A"),
        ],
        "Aptitude": [
            create_question("What is 25 + 15?", "35", "40", "45", "50", "B"),
            create_question("If 5 pens cost 50 rupees, what is the cost of 1 pen?", "5 rupees", "10 rupees", "15 rupees", "20 rupees", "B"),
            create_question("What comes next in the series: 2, 4, 6, 8, ?", "9", "10", "11", "12", "B"),
            create_question("What is half of 100?", "25", "40", "50", "100", "C"),
            create_question("How many days are there in one week?", "5", "6", "7", "8", "C"),
            create_question("If a train travels 60 km in 1 hour, how far in 2 hours?", "60 km", "90 km", "120 km", "150 km", "C"),
            create_question("What is 20% of 200?", "20", "30", "40", "50", "C"),
            create_question("Find the odd one: Apple, Mango, Carrot, Banana", "Apple", "Mango", "Carrot", "Banana", "C"),
            create_question("If 3x = 12, what is x?", "3", "4", "6", "12", "B"),
            create_question("What is the average of 10, 20, and 30?", "10", "20", "25", "30", "B"),
            create_question("A person buys an item for 100 and sells it for 120. What is the profit?", "10", "20", "30", "40", "B"),
            create_question("Which number is divisible by 3?", "14", "22", "27", "31", "C"),
            create_question("DSA Logic: Which search checks each item one by one?", "Binary search", "Linear search", "Hashing", "Merge sort", "B"),
            create_question("Coding Logic: What is needed to swap two numbers using a temporary variable?", "A third variable", "A web browser", "A CSS file", "A database only", "A"),
        ],
    }


def choose_category(categories):
    print("Choose interview category:")

    for number, category in enumerate(categories, start=1):
        print(f"{number}. {category}")

    while True:
        try:
            choice = int(input("Enter choice: "))
            if 1 <= choice <= len(categories):
                return categories[choice - 1]
            print("Invalid choice. Please choose a valid category number.")
        except ValueError:
            print("Please enter a number only.")


def get_mcq_answer():
    while True:
        answer = input("Enter your answer (A/B/C/D): ").strip().upper()
        if answer in ["A", "B", "C", "D"]:
            return answer
        print("Invalid answer. Please enter A, B, C, or D.")


def ask_questions(questions):
    total_score = 0
    max_score = 0
    answer_records = []

    print()
    print("Interview Started")
    print("-" * 60)

    for index, item in enumerate(questions, start=1):
        print(f"Q{index}. {item['question']}")
        for option, option_text in item["options"].items():
            print(f"{option}. {option_text}")

        answer = get_mcq_answer()
        correct_answer = item["answer"]
        question_score = item.get("score", 1)
        score = question_score if answer == correct_answer else 0
        total_score += score
        max_score += question_score

        answer_records.append(
            {
                "question": item["question"],
                "answer": answer,
                "correct_answer": correct_answer,
                "score": score,
                "max_score": question_score,
            }
        )

        if score == 1:
            print("Correct Answer!")
        else:
            print(f"Wrong Answer! Correct Answer: {correct_answer}")
        print(f"Score: {score}/{question_score}")
        print()

    return total_score, max_score, answer_records


def get_feedback(total_score, max_score):
    performance = get_performance_details(total_score, max_score)
    return performance["feedback"]


def get_performance_details(total_score, max_score):
    percentage = (total_score / max_score) * 100

    if percentage >= 80:
        return {
            "percentage": percentage,
            "level": "Excellent",
            "feedback": "Excellent performance! You have strong interview preparation.",
            "improvement": "Practice advanced coding logic and explain answers with examples.",
        }
    if percentage >= 50:
        return {
            "percentage": percentage,
            "level": "Good",
            "feedback": "Good performance! You understand many important concepts.",
            "improvement": "Revise weak topics and practice more MCQs and DSA logic questions.",
        }
    return {
        "percentage": percentage,
        "level": "Needs Improvement",
        "feedback": "Needs Improvement. Keep practicing the basic concepts.",
        "improvement": "Focus on fundamentals, common interview questions, and simple problem solving.",
    }


def save_report(
    candidate_name,
    category,
    total_score,
    max_score,
    feedback,
    answer_records,
    percentage,
    performance_level,
    improvement_area,
):
    safe_name = candidate_name.replace(" ", "_")
    file_name = f"{safe_name}_interview_report.txt"

    try:
        with open(file_name, "w", encoding="utf-8") as file:
            file.write("AI Interview Simulator Report\n")
            file.write("=" * 40 + "\n")
            file.write(f"Candidate Name: {candidate_name}\n")
            file.write(f"Category: {category}\n")
            file.write(f"Final Score: {total_score}/{max_score}\n")
            file.write(f"Percentage: {percentage:.2f}%\n")
            file.write(f"Performance Level: {performance_level}\n")
            file.write(f"Feedback: {feedback}\n")
            file.write(f"Suggested Improvement Area: {improvement_area}\n")
            file.write("\nQuestion-wise Report\n")
            file.write("-" * 40 + "\n")

            for index, record in enumerate(answer_records, start=1):
                file.write(f"Q{index}. {record['question']}\n")
                file.write(f"Selected Answer: {record['answer']}\n")
                file.write(f"Correct Answer: {record['correct_answer']}\n")
                file.write(f"Score: {record['score']}/{record['max_score']}\n\n")

        print("Report saved successfully.")
        print(f"File Name: {file_name}")
    except OSError:
        print("Error: Report could not be saved.")


def start_interview_simulator():
    candidate_name = get_candidate_name()
    all_questions = get_questions()
    categories = list(all_questions.keys())
    selected_category = choose_category(categories)

    total_score, max_score, answer_records = ask_questions(all_questions[selected_category])
    performance = get_performance_details(total_score, max_score)

    print("=" * 60)
    print(f"Final Score: {total_score}/{max_score}")
    print(f"Percentage: {performance['percentage']:.2f}%")
    print(f"Performance Level: {performance['level']}")
    print(f"Feedback: {performance['feedback']}")
    print(f"Suggested Improvement Area: {performance['improvement']}")
    print("=" * 60)

    save_report(
        candidate_name,
        selected_category,
        total_score,
        max_score,
        performance["feedback"],
        answer_records,
        performance["percentage"],
        performance["level"],
        performance["improvement"],
    )


def get_resume_keywords():
    return {
        "Python": ["python"],
        "Java": ["java"],
        "HTML": ["html"],
        "CSS": ["css"],
        "JavaScript": ["javascript", "java script"],
        "SQL": ["sql", "database"],
        "Flask": ["flask"],
        "Django": ["django"],
        "React": ["react", "reactjs", "react js"],
        "Data Structures": ["data structures", "data structure", "dsa"],
        "Algorithms": ["algorithms", "algorithm", "dsa"],
        "Artificial Intelligence": ["artificial intelligence", "ai"],
        "Communication": ["communication", "speaking", "presentation"],
        "Leadership": ["leadership", "leader", "team lead"],
        "Problem Solving": ["problem solving", "problem-solving", "logical thinking"],
        "Machine Learning": ["machine learning", "ml"],
        "Data Analysis": ["data analysis", "data analyst", "excel", "analytics"],
    }


def get_job_role_suggestions(found_keywords):
    role_keywords = {
        "Java Developer": ["Java"],
        "Python Developer": ["Python"],
        "Web Developer": ["HTML", "CSS", "JavaScript"],
        "SDE": ["Data Structures", "Algorithms", "Problem Solving"],
        "Machine Learning Intern": ["Python", "Machine Learning"],
        "AI Intern": ["Python", "Artificial Intelligence"],
        "Data Analyst": ["SQL", "Data Analysis"],
    }

    suggested_roles = []

    for role, required_keywords in role_keywords.items():
        matched_count = 0
        for keyword in required_keywords:
            if keyword in found_keywords:
                matched_count += 1

        if matched_count == len(required_keywords):
            suggested_roles.append(role)

    return suggested_roles


def get_missing_resume_skills(found_keywords):
    missing_skills = []
    all_skills = list(get_resume_keywords().keys())

    for skill in all_skills:
        if skill not in found_keywords:
            missing_skills.append(skill)

    return missing_skills


def get_resume_score(found_keywords):
    total_skills = len(get_resume_keywords())
    if total_skills == 0:
        return 0
    return round((len(found_keywords) / total_skills) * 100)


def get_resume_improvement_suggestions(missing_skills, suggested_roles):
    suggestions = []

    if "Data Structures" in missing_skills or "Algorithms" in missing_skills:
        suggestions.append("Add Data Structures and Algorithms projects or practice details.")
    if "Problem Solving" in missing_skills:
        suggestions.append("Mention problem solving experience, coding practice, or achievements.")
    if "Communication" in missing_skills:
        suggestions.append("Include communication skills, presentations, or teamwork examples.")
    if "SQL" in missing_skills:
        suggestions.append("Add SQL or database knowledge if you have worked with data.")
    if not suggested_roles:
        suggestions.append("Add more technical skills and projects related to your target job role.")
    if not suggestions:
        suggestions.append("Resume looks strong. Add project links, internships, and measurable achievements.")

    return suggestions


def get_resume_analysis(resume_text):
    found_keywords = analyze_resume_text(resume_text)
    missing_skills = get_missing_resume_skills(found_keywords)
    suggested_roles = get_job_role_suggestions(found_keywords)
    resume_score = get_resume_score(found_keywords)
    suggestions = get_resume_improvement_suggestions(missing_skills, suggested_roles)

    return {
        "found_keywords": found_keywords,
        "missing_skills": missing_skills,
        "suggested_roles": suggested_roles,
        "resume_score": resume_score,
        "suggestions": suggestions,
    }


def analyze_resume_text(resume_text):
    resume_text = resume_text.lower()
    for symbol in [
        ",",
        ".",
        ":",
        ";",
        "(",
        ")",
        "[",
        "]",
        "{",
        "}",
        "-",
        "_",
        "\n",
        "\r",
        "\t",
        "/",
        "\\",
    ]:
        resume_text = resume_text.replace(symbol, " ")

    resume_text = " ".join(resume_text.split())
    resume_text_with_spaces = f" {resume_text} "
    found_keywords = []
    resume_keywords = get_resume_keywords()

    for display_keyword, search_words in resume_keywords.items():
        for word in search_words:
            word = word.lower()
            if f" {word} " in resume_text_with_spaces:
                found_keywords.append(display_keyword)
                break

    return found_keywords


def resume_analyzer():
    print()
    print("Resume Analyzer")
    print("-" * 60)
    print("Paste or type your resume text below.")
    print("Press Enter on an empty line when finished.")

    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)

    resume_text = " ".join(lines)

    if not resume_text.strip():
        print("No resume text entered.")
        print()
        return

    found_keywords = analyze_resume_text(resume_text)
    suggested_roles = get_job_role_suggestions(found_keywords)

    print()
    print("Resume Keywords Found:")
    if found_keywords:
        print(", ".join(found_keywords))
    else:
        print("No matching keywords found.")

    print()
    print("Suggested Job Roles:")
    if suggested_roles:
        for index, role in enumerate(suggested_roles, start=1):
            print(f"{index}. {role}")
    else:
        print("No job role suggestions available. Add more skill keywords.")
    print()


def view_previous_reports():
    print()
    print("Previous Reports")
    print("-" * 60)

    try:
        import os

        reports = []
        for file_name in os.listdir():
            if file_name.endswith("_interview_report.txt"):
                reports.append(file_name)

        if not reports:
            print("No previous reports found.")
            print()
            return

        for index, report in enumerate(reports, start=1):
            print(f"{index}. {report}")

        while True:
            try:
                choice = int(input("Enter report number to view: "))
                if 1 <= choice <= len(reports):
                    selected_report = reports[choice - 1]
                    break
                print("Invalid choice. Please choose a valid report number.")
            except ValueError:
                print("Please enter a number only.")

        print()
        print(f"Showing Report: {selected_report}")
        print("-" * 60)
        with open(selected_report, "r", encoding="utf-8") as file:
            print(file.read())
    except OSError:
        print("Error: Could not read reports.")


def main():
    show_welcome_screen()

    while True:
        show_main_menu()
        choice = get_menu_choice()
        print()

        if choice == 1:
            start_interview_simulator()
        elif choice == 2:
            resume_analyzer()
        elif choice == 3:
            view_previous_reports()
        else:
            print("Thank you for using AI Interview Simulator.")
            break

        print()


if __name__ == "__main__":
    main()
