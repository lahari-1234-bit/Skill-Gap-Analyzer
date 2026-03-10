from flask import Flask, request, render_template_string
import PyPDF2
app = Flask(__name__)

# Roles and required skills
roles = {
    "data scientist": ["python", "machine learning", "sql", "statistics", "pandas", "numpy", "matplotlib"],
    "web developer": ["html", "css", "javascript", "react", "node", "mongodb"],
    "backend developer": ["python", "java", "sql", "api", "database", "spring"],
    "frontend developer": ["html", "css", "javascript", "react", "bootstrap"],
    "android developer": ["java", "kotlin", "android studio", "firebase"],
    "cybersecurity analyst": ["networking", "linux", "ethical hacking", "cryptography"],
    "devops engineer": ["linux", "docker", "kubernetes", "aws", "ci/cd"],
    "ai engineer": ["python", "deep learning", "tensorflow", "pytorch", "nlp"],
    "cloud engineer": ["aws", "azure", "linux", "docker", "networking"],
    "software tester": ["manual testing", "selenium", "test cases", "jira"]
}

# Learning roadmap
roadmap = {
    "python": "Learn basics → Practice problems → Build mini projects",
    "flask": "Understand routing → Templates → Connect database",
    "machine learning": "Learn NumPy & Pandas → Study ML algorithms → Build ML project",
    "html": "Learn tags → Forms → Build static website",
    "css": "Learn styling → Flexbox → Responsive design",
    "javascript": "Learn basics → DOM → Build interactive website",
    "sql": "Learn basics → Practice queries → Build small database",
    "aws": "Learn cloud basics → Deploy small projects → Understand services",
    "docker": "Learn container basics → Run projects in Docker",
    "react": "Learn JSX → Components → Build interactive UI"
}

# HTML template
HTML_TEMPLATE = """
<!doctype html>
<html>
<head>
    <title>Skill Gap Analyzer</title>
    <style>
        body { font-family: Arial, sans-serif; background-color: #f4f6f8; text-align: center; padding: 20px; }
        h2 { color: #333; }
        form { background: white; padding: 30px; width: 450px; margin: 30px auto; border-radius: 15px; box-shadow: 0 0 20px rgba(0,0,0,0.1); }
        label { font-weight: bold; display: block; margin-top: 15px; text-align: left; }
        select, input[type="file"] { width: 100%; padding: 12px; margin-top: 5px; border-radius: 8px; border: 1px solid #ccc; box-sizing: border-box; }
        button { width: 100%; margin-top: 20px; padding: 14px; background-color: #4CAF50; color: white; border: none; border-radius: 10px; font-size: 16px; cursor: pointer; }
        button:hover { background-color: #45a049; }
        ul { list-style: none; padding: 0; text-align: left; }
        li { margin-bottom: 5px; }
        .progress-container { background: #ddd; width: 100%; height: 25px; border-radius: 12px; margin-top: 5px; }
        .progress-bar { background: #4CAF50; height: 25px; border-radius: 12px; }
    </style>
</head>
<body>
    <h2>Skill Gap Analyzer</h2>

    <form method="post" enctype="multipart/form-data">
        <label>Choose Role:</label>
        <select name="role">
            {% for r in roles %}
            <option value="{{r}}">{{r}}</option>
            {% endfor %}
        </select>

        <label>Upload Resume (.txt or .pdf):</label>
        <input type="file" name="resume_file">

        <button type="submit">Analyze Resume</button>
    </form>

    {% if result %}
    <hr>
    <h3>Results:</h3>

    <h4>✅ Skills You Have:</h4>
    <ul>
        {% for skill in result.found %}
            <li>{{ skill }}</li>
        {% endfor %}
    </ul>

    <h4>❌ Skills Missing:</h4>
    <ul>
        {% for skill in result.missing %}
            <li>{{ skill }}</li>
        {% endfor %}
    </ul>

    <h4>📊 Match Percentage: {{result.percentage}}%</h4>
    <div class="progress-container">
        <div class="progress-bar" style="width:{{result.percentage}}%"></div>
    </div>

    {% if result.learning_plan %}
    <h3>📘 Learning Roadmap:</h3>
    <ul>
        {% for skill, plan in result.learning_plan.items() %}
            <li><b>{{ skill }}</b> → {{ plan }}</li>
        {% endfor %}
    </ul>
    {% endif %}

    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        role = request.form["role"]
        file = request.files["resume_file"]
        resume_text = ""

        if file:
            filename = file.filename.lower()
            if filename.endswith(".txt"):
                resume_text = file.read().decode("utf-8").lower()
            elif filename.endswith(".pdf"):
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    resume_text += page.extract_text().lower()
            else:
                return "Only .txt and .pdf files are supported!"

        required_skills = roles[role]
        found = []
        missing = []
        learning_plan = {}

        for skill in required_skills:
            if skill in resume_text:
                found.append(skill)
            else:
                missing.append(skill)
                learning_plan[skill] = roadmap.get(skill, "Search online resources to learn this skill")

        match_percentage = int((len(found) / len(required_skills)) * 100)

        result = {
            "found": found,
            "missing": missing,
            "percentage": match_percentage,
            "learning_plan": learning_plan
        }

    return render_template_string(HTML_TEMPLATE, roles=roles.keys(), result=result)

if __name__ == "__main__":
    app.run(debug=True)