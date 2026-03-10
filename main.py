roles = {
    "data scientist": ["python", "machine learning", "sql", "statistics", "pandas", "numpy", "matplotlib"],
    "web developer": ["html", "css", "javascript", "react", "node", "mongodb"],
    "backend developer": ["python", "java", "sql", "api", "database", "spring"],
    "frontend developer": ["html", "css", "javascript", "react", "bootstrap"],
    "android developer": ["java", "kotlin", "android studio", "firebase"],
    "cybersecurity analyst": ["networking", "linux", "ethical hacking", "cryptography"],
    "devops engineer": ["linux", "docker", "kubernetes", "aws", "ci/cd"],
    "ai engineer": ["python", "deep learning", "tensorflow", "pytorch", "nlp"]
}

print("Available Roles:")
for r in roles:
    print("-", r)

role = input("\nEnter your dream role: ").lower()
resume = input("Paste your resume text: ").lower()

if role in roles:
    required_skills = roles[role]
    found = []
    missing = []

    for skill in required_skills:
        if skill in resume:
            found.append(skill)
        else:
            missing.append(skill)

    match_percentage = (len(found) / len(required_skills)) * 100

    print("\nSkills You Have:", found)
    print("Skills You Are Missing:", missing)
    print("Match Percentage: {:.2f}%".format(match_percentage))

else:
    print("Role not found.")