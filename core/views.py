from django.shortcuts import render, redirect
from django.contrib import messages
from .models import MoodEntry, JournalEntry

QUESTIONS = [
    "Over the last two weeks, how often have you felt nervous or on edge?",
    "How often have you had little interest or pleasure in doing things?",
    "How often have you had trouble sleeping or staying asleep?",
    "How often have you felt tired or had little energy?",
    "How often have you found it difficult to concentrate?",
    "How often have you felt overwhelmed by your responsibilities?",
    "How often have you avoided people or activities you normally enjoy?",
    "How often have you experienced racing or unwanted thoughts?",
    "How often have you felt hopeful about the future?",
    "How often have you felt able to manage your daily routine?",
]

def home(request):
    return render(request, "home.html")

def assessment(request):
    if request.method == "POST":
        scores = [int(request.POST.get(f"q{i}", 0)) for i in range(len(QUESTIONS))]
        total = sum(scores)
        request.session["assessment_total"] = total
        request.session["assessment_scores"] = scores
        return redirect("results")
    return render(request, "assessment.html", {"questions": enumerate(QUESTIONS)})

def results(request):
    total = request.session.get("assessment_total", 0)
    max_score = len(QUESTIONS) * 3
    percent = round((total / max_score) * 100)

    if percent < 30:
        level = "Low"
        advice = "Your responses suggest relatively low current distress. Continue healthy routines and social connection."
    elif percent < 60:
        level = "Moderate"
        advice = "You may be experiencing some stress. Consider sleep, movement, journaling and talking with someone you trust."
    else:
        level = "High"
        advice = "Your responses suggest significant distress. Consider speaking with a qualified mental-health professional, especially if this persists."

    return render(request, "results.html", {
        "total": total,
        "percent": percent,
        "level": level,
        "advice": advice,
    })

def dashboard(request):
    # Get latest 14 mood entries from the database
    mood_entries = list(MoodEntry.objects.all()[:14])

    # Get latest 3 journal entries
    journals = JournalEntry.objects.all()[:3]

    # Reverse so graph displays oldest -> newest
    mood_entries.reverse()

    # Data for mood trend graph
    mood_chart = [
        {
            "date": entry.created_at.strftime("%d %b"),
            "value": entry.value,
            "label": entry.get_value_display(),
        }
        for entry in mood_entries
    ]

    # Count each mood
    mood_distribution = {
        "Very Low": 0,
        "Low": 0,
        "Okay": 0,
        "Good": 0,
        "Great": 0,
    }

    for entry in mood_entries:
        mood_distribution[entry.get_value_display()] += 1

    return render(
        request,
        "dashboard.html",
        {
            "moods": mood_entries[-7:],
            "journals": journals,
            "mood_chart": mood_chart,
            "mood_distribution": mood_distribution,
        },
    )

def mood(request):
    if request.method == "POST":
        value = int(request.POST.get("value", 0))
        note = request.POST.get("note", "").strip()[:300]
        MoodEntry.objects.create(value=value, note=note)
        messages.success(request, "Mood check-in saved successfully.")
        return redirect("mood")

    entries = MoodEntry.objects.all()[:10]
    return render(request, "mood.html", {"entries": entries})

def journal(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()[:150]
        content = request.POST.get("content", "").strip()
        if content:
            JournalEntry.objects.create(title=title, content=content)
            messages.success(request, "Journal entry saved.")
        return redirect("journal")

    entries = JournalEntry.objects.all()[:10]
    return render(request, "journal.html", {"entries": entries})

def resources(request):
    return render(request, "resources.html")

def profile(request):
    return render(request, "profile.html")
