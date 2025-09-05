import json
from os import name
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import  Project
from .models import Tasks   # import your Task model

@require_POST
def update_task_status_ajax(request, task_id):
    try:
        task = Tasks.objects.get(id=task_id)
        data = json.loads(request.body)

        new_status = data.get('status', '').upper()  # normalize input
        print(new_status)

        # check if status is valid
        if new_status in ['BACKLOG', 'TO DO', 'IN PROGRESS', 'COMPLETED']:
            task.status = new_status
            task.save()
            return JsonResponse({'success': True})
        else:
            return JsonResponse({'success': False, 'error': 'Invalid status'}, status=400)

    except Tasks.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'Task not found'}, status=404)

    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'error': 'Invalid JSON'}, status=400)

@require_POST
def create_task_ajax(request):
    name = request.POST.get('name')
    project_id = request.POST.get('project_id')
    user = request.user

    if not name:
        return JsonResponse({'success':False, 'error':'Task title is required'})
    
    if not project_id:
        return JsonResponse({'success': False, 'error': 'project Id is required'})
    
    try:
        project = Project.objects.get(id=project_id)

        #create a new task
        new_task = Tasks.objects.create(name=name, project=project, owner=user)
        return JsonResponse({'success': True, 'task_id': new_task.id})
    
    except Project.DoesNotExist:
        return JsonResponse({'success': False, 'error': 'project not found'})
    

def get_task(request, task_id):
    # get by id
    try:
        task = Tasks.objects.get(id=task_id)
    except Tasks.DoesNotExist:
        return JsonResponse({"error": "Task not found"}, stutus=404)
    
    if request.method == "GET":
         # construct a json response
         task_data =  {
             "task_id": str(task.id),
             "name": task.name,
             "description": task.description,
            "priority": task.priority,
             "start_date": task.start_date.isoformat() if task.start_date else "",
             "end_date": task.end_date.isoformat() if task.end_date else "",
         }

         return JsonResponse({"task_data": task_data})
    