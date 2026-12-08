from django.shortcuts import render, redirect


def registration(request):
    return render(request, 'registration.html')


def results(request):
    if request.method != 'POST':
        return redirect('registration')

    name = request.POST.get('name', '').strip()
    student_id = request.POST.get('student_id', '').strip()

    if not name or not student_id:
        return render(request, 'registration.html', {
            'error': 'Student Name and Student ID are required.'
        })

    context = {
        'name': name,
        'student_id': student_id,
        'major': request.POST.get('major'),
        'standing': request.POST.get('standing'),
        'languages': request.POST.getlist('languages'),
        'graduation': request.POST.get('graduation'),
        'comments': request.POST.get('comments'),
    }

    return render(request, 'results.html', context)