SKILLS=['python', 'django', 'html', 'css', 'sql', 'machine learning', 'java', 'javascript', 'react']
def extract_skills(text):
    found=[]
    for skill in SKILLS:
        if skill.lower() in text.lower():
            found.append(skill)
    return found
def calculate_match(resume_skills, job_skills):
    resume_skills = set(resume_skills)
    job_skills = set(job_skills)
    matched = resume_skills.intersection(job_skills)
    missing = job_skills - resume_skills
    score = (len(matched) / len(job_skills))*100 if job_skills else 0
    return round(score, 2), list(matched), list(missing)

def recommend_jobs(skills):
    skills = [s.lower() for s in skills]
    jobs = []
    if 'python' in skills:
        jobs.append('python developer')
    if 'django' in skills or 'flsk' in skills:
        jobs.append('Backend developer')
    if 'html' in skills or 'css' in skills:
        jobs.append('frountend developer')
    if 'sql' in skills or 'excel' in skills:
        jobs.append('Data Analyses')
    if 'machine learning' in skills:
        jobs.append('ML Engineer')
    if not jobs:
        jobs.append('general IT role')
    return jobs