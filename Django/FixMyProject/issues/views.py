from django.shortcuts import get_object_or_404, redirect, render
from .forms import IssueForm
from .models import Issue


def home(request):
    issues = Issue.objects.all()[:6]
    stats = {
        'reported': Issue.objects.filter(status='reported').count(),
        'in_progress': Issue.objects.filter(status='in_progress').count(),
        'fixed': Issue.objects.filter(status='fixed').count(),
    }
    return render(request, 'issues/home.html', {'issues': issues, 'stats': stats})


def report_issue(request):
    if request.method == 'POST':
        form = IssueForm(request.POST)
        if form.is_valid():
            issue = form.save()
            return redirect('issue_detail', issue_id=issue.id)
    else:
        form = IssueForm()
    return render(request, 'issues/report_issue.html', {'form': form})


def issue_list(request):
    issues = Issue.objects.all()
    return render(request, 'issues/issue_list.html', {'issues': issues})


def issue_detail(request, issue_id):
    issue = get_object_or_404(Issue, id=issue_id)
    return render(request, 'issues/issue_detail.html', {'issue': issue})


def about(request):
    return render(request, 'issues/about.html')


def contact(request):
    return render(request, 'issues/contact.html')
