from django.shortcuts import render
from .models import Resume
from .models import ResumeResult
from .utils import extract_text
from analyzer.utils import extract_skills,calculate_match, recommend_jobs
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .ai_utils import extract_skills_npl
from .ai_utils import predict_role
from .ai_utils import recommend_jobs_ai
from .ai_utils import generate_feedback
from .ai_utils import ats_match
from .ai_utils import generate_resume_rewrite

# Create your views here.


# def home(request):
#     return(request, 'home.html')
@csrf_exempt
# @login_required
def upload_resume(request):
    if request.method =='POST':
        context = {}
        file = request.FILES.get('file')
        if file:
            resume=Resume.objects.create(file=file)
            file_path = resume.file.path
            text = extract_text(open(file_path, "rb"))
            
            skills = extract_skills_npl(text)
            jobs = recommend_jobs_ai(text)
            
            role,confidence = predict_role(text)
            job_skills = ['python', 'django', 'css', 'html', 'sql', 'java', 'react', 'javascript']
            score,matched,missing = calculate_match(skills, job_skills)
            feedback = generate_feedback(skills, missing, score)
            rewrite = generate_resume_rewrite(text, missing, role)
            job_description = request.POST.get("job_description","")
            ats_score = None
            ats_matched = []
            ats_missing  = []

            if job_description:
                ats_score, ats_matched, ats_missing = ats_matched(text, job_description)


            ResumeResult.objects.create(
                file=file,
                skills = ", ".join(skills),
                matched_skills = ", ".join(matched),
                missing_skills = ", ".join(missing),
                score = score,
                recommended_jobs = ", ".join(jobs),
                feedback = feedback,
                role = role,
                confidence = confidence
            )
            
            return JsonResponse({
                'text':text,
                'skills':skills,
                'score':score,
                'matched':matched,
                'missing':missing,
                'jobs':jobs,
                'role':role,
                'feedback':feedback,
                "confidence":confidence,
                'ats_score':ats_score,
                'ats_matched':ats_matched,
                'ats':ats_missing,
                'rewrite_suggestions':rewrite["suggestions"],
                'rewrite_example':rewrite["example"]
            })
           
    
    return JsonResponse({"error":"no file uploaded"})
    # return JsonResponse(context)

def get_history(request):

    results = ResumeResult.objects.all().order_by('-uploaded_at')

    
    data = []
    for r in results:
        data.append({
            'score':r.score,
            'skills':r.skills.split(', ') if r.skills else[],
            'matched':r.matched_skills.split(', ') if r.matched_skills else[],
            'missing':r.missing_skills.split(', ') if r.missing_skills else[],
            'jobs':r.recommended_jobs.split(', ') if r.recommended_jobs else[],
            'feedback':r.feedback.split(' | ') if r.feedback else[],
            'role':r.role,
            'confidence':r.confidence,
            'uploaded_at':r.uploaded_at
        })

    return JsonResponse(data, safe=False)

