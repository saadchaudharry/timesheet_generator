from django.shortcuts import render, redirect
from django.views.generic import FormView, TemplateView, View
from django.http import HttpResponse
from django.contrib import messages
from .forms import TimesheetForm
from .services.github_client import fetch_github_data, get_contributors
from .utils.csv_exporter import generate_csv
from .models import AuditLog
import logging
from django.http import HttpResponse, JsonResponse

logger = logging.getLogger(__name__)

class HomeView(FormView):
    template_name = 'core/home.html'
    form_class = TimesheetForm
    success_url = '/success/'

    def form_valid(self, form):
        token = form.cleaned_data['token']
        repo = form.cleaned_data['repo']
        project_name = form.cleaned_data['project_name'] or repo
        valid_user = form.cleaned_data['valid_user']
        start_date = form.cleaned_data['start_date']
        end_date = form.cleaned_data['end_date']
        author = form.cleaned_data.get('valid_user') # This field name is 'valid_user' in forms.py

        try:
            author_list = author.split(',') 
            print('\n\n')
            print(author_list)
            print('\n\n')
            # Fetch data
            data = fetch_github_data(token, repo, start_date, end_date,author_list)
            count = len(data)
            
            # Generate CSV
            csv_content = generate_csv(data, project_name, valid_user)
            
            # Store in session
            self.request.session['generated_csv'] = csv_content
            self.request.session['record_count'] = count
            self.request.session['repo_name'] = repo
            
            # Audit Log Success
            audit_log = AuditLog.objects.create(
                repo_name=repo,
                start_date=start_date,
                end_date=end_date,
                record_count=count,
                status='Success'
            )
            
            # Save child items
            from .models import AuditLogItem 
            # (Optimized bulk create would be better for performance)
            items_to_create = []
            for item in data:
                items_to_create.append(AuditLogItem(
                    audit_log=audit_log,
                    activity_type=item.get('activity_type', ''),
                    description=item.get('description', ''),
                    date_str=item.get('date', ''),
                    time_str=item.get('from_time', ''),
                    subject=item.get('subject', '')
                ))
            AuditLogItem.objects.bulk_create(items_to_create)
            
            messages.success(self.request, f"Successfully generated {count} records for {repo}.")
            return super().form_valid(form)
            
        except Exception as e:
            logger.error(f"Error fetching GitHub data: {e}")
            
            # Audit Log Error
            AuditLog.objects.create(
                repo_name=repo,
                start_date=start_date,
                end_date=end_date,
                record_count=0,
                status='Error',
                error_message=str(e)
            )

            messages.error(self.request, f"Error: {str(e)}")
            return self.form_invalid(form)

class SuccessView(TemplateView):
    template_name = 'core/success.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['count'] = self.request.session.get('record_count', 0)
        context['repo'] = self.request.session.get('repo_name', 'Unknown Repo')
        return context

class DownloadView(View):
    def get(self, request, *args, **kwargs):
        csv_content = request.session.get('generated_csv')
        if not csv_content:
            messages.error(request, "No CSV data found. Please generate again.")
            return redirect('home')

        response = HttpResponse(csv_content, content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="bulk_timesheet_upload.csv"'
        return response

class GetValidUsersView(View):
    def get(self, request, *args, **kwargs):
        token = request.GET.get('token')
        repo = request.GET.get('repo')
        
        if not token or not repo:
            return JsonResponse({'error': 'Missing token or repo'}, status=400)
            
        try:
            users = get_contributors(token, repo)
            return JsonResponse({'users': users})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
