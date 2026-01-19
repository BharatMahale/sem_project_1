from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.http import require_POST
from .forms import ResumeForm, ExperienceFormSet, EducationFormSet, SkillFormSet
from .models import Resume
from .ai import suggest_for, rewrite_text
def create_resume(request):
    if request.method == 'POST':
        form = ResumeForm(request.POST)
        if form.is_valid():
            resume = form.save()
            exp_fs = ExperienceFormSet(request.POST, instance=resume, prefix='exp')
            edu_fs = EducationFormSet(request.POST, instance=resume, prefix='edu')
            skill_fs = SkillFormSet(request.POST, instance=resume, prefix='skill')
            if exp_fs.is_valid() and edu_fs.is_valid() and skill_fs.is_valid():
                exp_fs.save(); edu_fs.save(); skill_fs.save()
                return redirect('preview', pk=resume.pk)
            else:
                resume.delete()
        dummy = Resume()
        exp_fs = ExperienceFormSet(request.POST, instance=dummy, prefix='exp')
        edu_fs = EducationFormSet(request.POST, instance=dummy, prefix='edu')
        skill_fs = SkillFormSet(request.POST, instance=dummy, prefix='skill')
    else:
        form = ResumeForm()
        dummy = Resume()
        exp_fs = ExperienceFormSet(instance=dummy, prefix='exp')
        edu_fs = EducationFormSet(instance=dummy, prefix='edu')
        skill_fs = SkillFormSet(instance=dummy, prefix='skill')
    return render(request, 'resumes/resume_form_ai.html', {'form': form, 'exp_fs': exp_fs, 'edu_fs': edu_fs, 'skill_fs': skill_fs})
def preview(request, pk):
    r = get_object_or_404(Resume, pk=pk)
    return render(request, 'resumes/resume_preview_ai.html', {'r': r})
@require_POST
def ai_suggest(request):
    role = request.POST.get('title',''); objective = request.POST.get('objective',''); skills = request.POST.get('skills',''); exp_text = request.POST.get('experience','')
    try:
        data = suggest_for(role, objective, skills, exp_text)
        return JsonResponse({'ok': True, **data})
    except Exception as e:
        return JsonResponse({'ok': False, 'error': str(e)}, status=500)
@require_POST
def ai_rewrite(request):
    text = request.POST.get('text','').strip()
    if not text: return HttpResponseBadRequest("Missing text")
    try:
        new_text = rewrite_text(text)
        return JsonResponse({'ok': True, 'text': new_text})
    except Exception as e:
        return JsonResponse({'ok': False, 'error': str(e)}, status=500)
