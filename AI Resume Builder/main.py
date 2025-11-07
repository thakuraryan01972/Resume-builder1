import tkinter as tk
from tkinter import messagebox
import random
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

def dfs_suggest(resume):
    """DFS - Suggest missing sections deeply"""
    sections = ["Education", "Skills", "Experience", "Projects", "Certifications"]
    stack = [(resume.copy(), 0)]
    suggestions = []

    while stack:
        state, index = stack.pop()
        if index >= len(sections):
            continue
        if not state.get(sections[index], ""):
            suggestions.append(f"Add section: {sections[index]}")
        next_state = state.copy()
        next_state[sections[index]] = "Added"
        stack.append((next_state, index + 1))
    return suggestions

def hill_climb_suggest(resume):
    """Hill Climbing - Suggest sections to improve completeness"""
    sections = ["Education", "Skills", "Experience", "Projects", "Certifications"]
    current_state = resume.copy()
    suggestions = []
    for section in sections:
        if not current_state.get(section, ""):
            if random.random() > 0.3: 
                suggestions.append(f"Consider adding {section}")
    return suggestions

def export_to_pdf(resume, suggestions):
    file_name = f"{resume['Name'] or 'Resume'}_AI_Generated.pdf"
    c = canvas.Canvas(file_name, pagesize=A4)
    width, height = A4
    y = height - 80
    c.setFont("Helvetica-Bold", 20)
    c.drawString(50, y, resume.get("Name", ""))
    y -= 25
    c.setFont("Helvetica", 12)
    c.drawString(50, y, f"Email: {resume.get('Email', '')}")
    y -= 20
    c.line(50, y, 550, y)
    y -= 30
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Resume Details:")
    y -= 20
    c.setFont("Helvetica", 12)
    for k, v in resume.items():
        if k not in ["Name", "Email"]:
            c.drawString(60, y, f"{k}: {v if v else 'Not Provided'}")
            y -= 20
    y -= 20
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "AI Suggestions:")
    y -= 20
    c.setFont("Helvetica", 12)
    for s in suggestions:
        c.drawString(60, y, f"- {s}")
        y -= 20
    c.save()
    messagebox.showinfo("PDF Exported", f"PDF saved as '{file_name}'")

root = tk.Tk()
root.title("AI Resume Section Generator")
root.geometry("550x700")
root.config(bg="#f7f7f7")

tk.Label(root, text="🧠 AI Resume Section Generator", font=("Arial", 18, "bold"), bg="#f7f7f7").pack(pady=10)
tk.Label(root, text="Enter the details you already have:", font=("Arial", 12), bg="#f7f7f7").pack()

sections = ["Name", "Email", "Education", "Skills", "Experience", "Projects", "Certifications"]
entries = {}

for sec in sections:
    tk.Label(root, text=sec, font=("Arial", 11, "bold"), bg="#f7f7f7").pack(pady=3)
    ent = tk.Entry(root, width=55)
    ent.pack(pady=3)
    entries[sec] = ent

def generate_suggestions():
    resume = {sec: entries[sec].get().strip() for sec in sections}
    dfs_result = dfs_suggest(resume)
    hill_result = hill_climb_suggest(resume)
    all_suggestions = list(set(dfs_result + hill_result)) or ["Your resume looks complete! ✅"]

    result_box.delete("1.0", "end")
    result_box.insert("1.0", "\n".join(all_suggestions))

    export_button.config(state="normal")
    export_button.suggestions = all_suggestions
    export_button.resume = resume

def export_pdf_action():
    export_to_pdf(export_button.resume, export_button.suggestions)

tk.Button(root, text="Generate AI Suggestions", font=("Arial", 12, "bold"),
          bg="#4CAF50", fg="white", command=generate_suggestions).pack(pady=15)

tk.Label(root, text="AI Suggestions:", font=("Arial", 12, "bold"), bg="#f7f7f7").pack()
result_box = tk.Text(root, width=60, height=10, font=("Arial", 10))
result_box.pack(pady=10)

export_button = tk.Button(root, text="Export to PDF", font=("Arial", 12, "bold"),
                          bg="#2196F3", fg="white", command=export_pdf_action, state="disabled")
export_button.pack(pady=10)

root.mainloop()
