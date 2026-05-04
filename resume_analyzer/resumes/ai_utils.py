import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.linear_model import LogisticRegression


npl = spacy.load("en_core_web_sm")

SKILL_DB=["python", "java", "c++", "django", "flask", "react", "javascript", "html", "css", "sql",
          "machine learning", "data science"]

def extract_skills_npl(text):
    doc = npl(text.lower())

    found_skills = set()

    for token in doc:
        for skill in SKILL_DB:
            if skill in token.text:
                found_skills.add(skill)
    
    for skill in SKILL_DB:
        if skill in text.lower():
            found_skills.add(skill)
    return list(found_skills)

texts = [
    "python django rest api backend sql server",
    "java spring boot backend microservices api",
    "react javascript html css frontend ui ux",
    "angular frontend typescript web design",
    "machine learning python data science pandas numpy",
    "deep learning ai neural networks tensorflow keras",
    "data analysis python excel sql visualization",
    "full stack developer react django api database",
]

labels = [
    "Backend Developer",
    "Backend Developer",
    "Frontend Developer",
    "Frontend Developer",
    "Data Scientist",
    "Data Scientist",
    "Data Analyst",
    "Full Stack Developer",
]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)


model = LogisticRegression(max_iter=1000)
model.fit(X, labels)


def predict_role(text):
    X_test = vectorizer.transform([text])
    probs = model.predict_proba(X_test)

    role = model.predict(X_test)[0]
    confidence = max(probs[0])*100
    return role, round(confidence, 2)

job_data ={
    "Backend Developer":"python django api backend sql",
    "Frontend Developer":"react javascript html css",
    "Data Scientist":"python machine learnind numpy pandas",
}

def recommend_jobs_ai(text):
    job_titles = list(job_data.keys())
    job_desc = list(job_data.values())
    job_vectors = vectorizer.transform(job_desc)
    user_vectors = vectorizer.transform([text])
    similarity = cosine_similarity(user_vectors, job_vectors).flatten()
    top_index = similarity.argsort()[-3:][::-1]
    return [job_titles[i]for i in top_index]

def generate_feedback(skills,missing,score):
    feedback = []

    if score < 40:
        feedback.append("your Resume is weak. Improve your skills and add projects.")

    elif score<70:
        feedback.append("Good resume, but need improvement")

    else:
        feedback.append("Strong Resume! you're job ready")

    if missing:
        feedback.append(f"missing important skills: {', '.join(missing)}")

    if "projects" not in skills:
        feedback.append('Add more project experince')
    
    return feedback

def ats_match(resume_text, job_description):
    vectorizer = TfidfVectorizer(stop_words='english')
    vectors  = vectorizer.fit_transform([resume_text, job_description])
    similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
    score = round(similarity *100, 2)

    resume_words = set(resume_text.lower().split())
    jd_words = set(job_description.lower().split())
    matched = list(resume_words.intersection(jd_words))
    missing = list(jd_words-resume_words)

    return score, matched[:15], missing[:15]

def generate_resume_rewrite(text, missing_skills, role):
    suggestions =[]

    # basics imporment
    if len(text)<300:
        suggestions.append("Your Resume is too short. Addmore details about your experince and projects")
    if "project" not in text.lower():
        suggestions.append("Add Project experince with technologies used and outcomes")

    if "experience" not in text.lower():
        suggestions.append("Include work experince or intenship")
    if missing_skills:
        suggestions.append(f"Consider adding this skills: {', '.join(missing_skills[:5])}")

    # role-based suggestion
    if role == "Backend Developer":
        suggestions.append("Highlight API development, database design, and backend frameworks like Django or Flask.")
    elif role == "Frontend Developer":
        suggestions.append("Emphasize UI/UX, React/Angular, and responsive designe skills.")
    elif role == "Data Scientist":
        suggestions.append("Focus on Machine learning, data analysis, and tools like Pandas, numpy, sklearn")
    rewrite_example = "Example: 'developed a web application using Django and React improving perfomance by 30%'"

    return{
        "suggestions":suggestions,
        "example":rewrite_example
    }