from pyscript import document

def generate_routine(event):
    # 1. Get values from HTML inputs
    name = document.querySelector("#userName").value
    role = document.querySelector("#userRole").value
    energy = document.querySelector("#energy").value
    goal = document.querySelector("#mainGoal").value
    stress = document.querySelector("#stress").value
    exercise = document.querySelector("#exercise").value

    # 2. Logic for Activity Recommendation
    work_task = "Focus Study Session 📚" if role == "Student" else "Deep Work / Tasks 💼"
    
    # Adjust based on energy level
    if energy == "Morning":
        schedule = [
            ("07:30 AM", "🌅 Morning Ritual & Hydration"),
            ("08:30 AM", f"⚡ Peak Energy: {work_task}"),
            ("12:00 PM", "🥗 Healthy Lunch"),
            ("02:00 PM", "🚶 Light Review / Admin Work"),
        ]
    else:
        schedule = [
            ("08:00 AM", "🍳 Slow Morning & Breakfast"),
            ("11:00 AM", "📧 Easy Tasks / Reading"),
            ("03:00 PM", f"🔥 Peak Energy: {work_task}"),
            ("07:00 PM", "🌙 Wind down"),
        ]

    # 3. Personalized Advice
    advice = ""
    if stress == "High":
        advice = "💡 Tip: You're stressed. Add a 10-min meditation at 4 PM."
    elif exercise == "No":
        advice = "💡 Tip: Try a 15-min walk to boost brain power!"

    # 4. Build the HTML Output String
    html_output = f"<h3>Hi, {name}! 👋</h3>"
    html_output += f"<p class='badge bg-warning text-dark'>{role} Mode</p>"
    html_output += f"<p><b>Today's Goal:</b> {goal}</p><hr>"
    
    for time, task in schedule:
        html_output += f"<div class='routine-item'><b>{time}</b><br>{task}</div>"
    
    html_output += f"<div class='mt-3 text-info'><b>{advice}</b></div>"

    # 5. Inject into the Output Slide and Switch Slide
    document.querySelector("#output-area").innerHTML = html_output
    
    # Switch to the final slide using JS via PyScript
    document.querySelectorAll('.slide').forEach(lambda s: s.classList.remove('active'))
    document.getElementById('slide-5').classList.add('active')
