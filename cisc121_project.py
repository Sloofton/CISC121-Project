import gradio as gr
import os

# Scholarship Shortlist
# GPA: 60%, Essay: 30%, Volunteer hours: 10%
MAX_GPA = 4.3
MAX_VOLUNTEER_HOURS = 100


def calculate_score(applicant):
    """Calculate normalized scores and the final weighted score."""
    gpa_normalized = applicant["gpa"] / MAX_GPA * 100
    essay_normalized = applicant["essay_score"]
    volunteer_normalized = min(
        applicant["volunteer_hours"] / MAX_VOLUNTEER_HOURS * 100,
        100
    )

    final_score = (
        0.6 * gpa_normalized
        + 0.3 * essay_normalized
        + 0.1 * volunteer_normalized
    )

    return {
        "gpa_normalized": gpa_normalized,
        "essay_normalized": essay_normalized,
        "volunteer_normalized": volunteer_normalized,
        "final_score": final_score
    }

#Creates snapsshots of each Merge Sort operation
def merge(left, right, trace):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        left_item = left[i]
        right_item = right[j]

        if left_item["final_score"] >= right_item["final_score"]:
            winner = left_item
            winner_side = "left"
            i += 1
        else:
            winner = right_item
            winner_side = "right"
            j += 1

        result.append(winner)

        trace.append({
            "left": left[i - 1:] if winner_side == "left" else left[i:],
            "right": right[j - 1:] if winner_side == "right" else right[j:],
            "output": result.copy(),
            "winner": winner["name"],
            "compared": [left_item["name"], right_item["name"]],
            "message": (
                f'Compared {left_item["name"]} ({left_item["final_score"]:.2f}) '
                f'with {right_item["name"]} ({right_item["final_score"]:.2f}). '
                f'{winner["name"]} is added to the merged output.'
            )
        })

    #Explain and append the applicant 
    while i < len(left):
        winner = left[i]
        result.append(winner)
        i += 1
        trace.append({
            "left": left[i - 1:],
            "right": [],
            "output": result.copy(),
            "winner": winner["name"],
            "compared": [],
            "message": f'{winner["name"]} is appended because the right group is empty.'
        })

    while j < len(right):
        winner = right[j]
        result.append(winner)
        j += 1
        trace.append({
            "left": [],
            "right": right[j - 1:],
            "output": result.copy(),
            "winner": winner["name"],
            "compared": [],
            "message": f'{winner["name"]} is appended because the left group is empty.'
        })

    return result

#Merge Sort Algorithm
def merge_sort(applicants, trace):
    """Sort applicants by final score, highest first."""
    if len(applicants) <= 1:
        return applicants

    middle = len(applicants) // 2
    left = merge_sort(applicants[:middle], trace)
    right = merge_sort(applicants[middle:], trace)

    return merge(left, right, trace)

#Handle input errors
def is_integer(value):
    try:
        return float(value).is_integer()
    except (TypeError, ValueError):
        return False

#Create the table of data
def applicant_table_data(applicants):
    return [
        [a["name"], a["gpa"], a["essay_score"], a["volunteer_hours"]]
        for a in applicants
    ]

#Add the applicant
def add_applicant(first_name, last_name, gpa, essay, hours, applicants):
    applicants = list(applicants or [])
    first_name = (first_name or "").strip()
    last_name = (last_name or "").strip()
    name = f"{first_name} {last_name}"

    if not first_name or not last_name:
        message = "First name and last name cannot be empty."
    elif gpa is None or not 0 <= gpa <= MAX_GPA:
        message = "GPA must be between 0 and 4.3."
    elif essay is None or not is_integer(essay) or not 0 <= essay <= 100:
        message = "Essay score must be an integer from 0 to 100."
    elif hours is None or not is_integer(hours) or hours <= 0:
        message = "Volunteer hours must be a positive, nonzero integer."
    elif any(
        a["first_name"].casefold() == first_name.casefold()
        and a["last_name"].casefold() == last_name.casefold()
        for a in applicants
    ):
        message = "An applicant with that name already exists."
    else:
        applicants.append({
            "name": name,
            "first_name": first_name,
            "last_name": last_name,
            "gpa": float(gpa),
            "essay_score": int(essay),
            "volunteer_hours": int(hours)
        })
        message = f"Added {name}."

    count = len(applicants)
    return (
        applicants,
        message,
        "" if message.startswith("Added") else first_name,
        "" if message.startswith("Added") else last_name,
        None if message.startswith("Added") else gpa,
        None if message.startswith("Added") else essay,
        None if message.startswith("Added") else hours,
        applicant_table_data(applicants),
        gr.update(
            minimum=1,
            maximum=max(2, count - 1),
            value=1,
            interactive=count >= 2
        ),
        gr.update(interactive=count >= 2)
    )


def render_trace(trace, step):
    """Display the selected comparison/merge operation."""
    if not trace:
        return "Add at least two applicants and click **Sort applicants**."

    step = max(0, min(int(step), len(trace) - 1))
    item = trace[step]

    def format_group(group, highlight_winner=False):
        if not group:
            return "_(empty)_"
        lines = []
        for person in group:
            name = person["name"]
            score = person["final_score"]
            if highlight_winner and name == item["winner"]:
                lines.append(f"🟩 **{name} — {score:.2f}**")
            else:
                lines.append(f"{name} — {score:.2f}")
        return "\n\n".join(lines)

    compared = item["compared"]
    left_text = format_group(item["left"], True)
    right_text = format_group(item["right"], True)
    output_text = format_group(item["output"])
    return f"""
### Sorting step {step + 1} of {len(trace)}

{item['message']}

| Left group | Right group |
|---|---|
| {left_text} | {right_text} |

**Merged output so far**

{output_text}

🟩 = selected applicant
"""


def run_sort(applicants, top_n):
    applicants = list(applicants or [])

    if len(applicants) < 2:
        return (
            "Add at least two applicants before sorting.",
            [], [], [], gr.update(minimum=0, maximum=1, value=0, interactive=False),
            "The sorting process will appear here."
        )

    if top_n is None or not is_integer(top_n) or not 1 <= int(top_n) < len(applicants):
        return (
            f"Top N must be an integer from 1 to {len(applicants) - 1}.",
            [], [], [], gr.update(
                minimum=0, maximum=1, value=0, interactive=False
            ),
            "Please choose a valid Top N."
        )

    scored = []
    for applicant in applicants:
        person = dict(applicant)
        person.update(calculate_score(person))
        scored.append(person)

    trace = []
    ranked = merge_sort(scored, trace)

    # Add a final trace step showing the completed sorted list.
    trace.append({
        "left": [],
        "right": [],
        "output": ranked.copy(),
        "winner": None,
        "compared": [],
        "message": "Merge Sort is complete. All applicants are ranked from highest to lowest."
    })

    full_rows = []
    for rank, person in enumerate(ranked, start=1):
        full_rows.append([
            rank,
            person["name"],
            round(person["gpa"], 2),
            round(person["gpa_normalized"], 2),
            round(person["essay_score"], 2),
            round(person["volunteer_hours"], 2),
            round(person["volunteer_normalized"], 2),
            round(person["final_score"], 2)
        ])

    shortlist_rows = [
        [row[0], row[1], row[7]]
        for row in full_rows[:int(top_n)]
    ]

    status = (
        f"Successfully sorted {len(ranked)} applicants. "
        f"Displaying the top {int(top_n)}."
    )

    slider = gr.update(
        minimum=0,
        maximum=len(trace) - 1,
        value=0,
        step=1,
        interactive=True
    )

    return (
        status,
        shortlist_rows,
        full_rows,
        trace,
        slider,
        render_trace(trace, 0)
    )


def clear_all():
    return (
        [],
        "Applicant list cleared.",
        [],
        [],
        [],
        gr.update(minimum=1, maximum=2, value=1, interactive=False),
        gr.update(minimum=0, maximum=1, value=0, interactive=False),
        "The sorting process will appear here."
    )

#Create the page of the website
with gr.Blocks(title="Scholarship Shortlist") as demo:
    gr.Markdown(
        """
# Scholarship Shortlist

Rank scholarship applicants using **stable Merge Sort**.

**Final score = 0.6 × normalized GPA + 0.3 × essay score + 0.1 × normalized volunteer hours**

- GPA uses a 4.3 scale.
- Essay score must be an integer from 0 to 100.
- Volunteer hours must be a positive integer and are capped at 100 for normalization.
- Applicants with tied scores keep their original input order.
"""    )

    applicants_state = gr.State([])
    trace_state = gr.State([])

    gr.Markdown("## 1. Enter applicants")
    with gr.Row():
        first_name_input = gr.Textbox(label="First name")
        last_name_input = gr.Textbox(label="Last name")
        gpa_input = gr.Number(label="GPA (0–4.3)", minimum=0, maximum=4.3)
    with gr.Row():
        essay_input = gr.Number(label="Essay score (integer, 0–100)", minimum=0, maximum=100, precision=0)
        hours_input = gr.Number(label="Volunteer hours (positive integer)", minimum=1, precision=0)

    with gr.Row():
        add_button = gr.Button("Add applicant", variant="primary")
        clear_button = gr.Button("Clear all", variant="stop")

    input_status = gr.Markdown("Waiting for applicant input.")
    applicant_table = gr.Dataframe(
        headers=["Full name", "GPA", "Essay score", "Volunteer hours"],
        interactive=False,
        label="Applicants"
    )

    gr.Markdown("## 2. Run Merge Sort")
    with gr.Row():
        top_n_input = gr.Slider(
            minimum=1, maximum=2, value=1, step=1,
            interactive=False,
            label="Top N (must be less than total applicants)"
        )
        sort_button = gr.Button("Sort applicants", variant="primary", interactive=False)

    sort_status = gr.Markdown("Sorting has not started.")

    gr.Markdown("### Interact with the Merge Sort process")
    step_slider = gr.Slider(
        minimum=0, maximum=1, value=0, step=1,
        interactive=False,
        label="Sorting step — drag to move backward or forward"
    )
    trace_display = gr.Markdown("The sorting process will appear here.")

    gr.Markdown("## 3. Scholarship shortlist")
    shortlist_table = gr.Dataframe(
        headers=["Rank", "Applicant", "Final score"],
        interactive=False
    )

    gr.Markdown("## 4. Full ranking and score breakdown")
    full_table = gr.Dataframe(
        headers=[
            "Rank", "Full name", "GPA", "Normalized GPA",
            "Essay score", "Volunteer hours",
            "Normalized volunteer score", "Final score"
        ],
        interactive=False
    )

    add_button.click(
        fn=add_applicant,
        inputs=[first_name_input, last_name_input, gpa_input, essay_input, hours_input, applicants_state],
        outputs=[
            applicants_state, input_status,
            first_name_input, last_name_input, gpa_input, essay_input, hours_input,
            applicant_table, top_n_input, sort_button
        ]
    )

    sort_button.click(
        fn=run_sort,
        inputs=[applicants_state, top_n_input],
        outputs=[
            sort_status, shortlist_table, full_table,
            trace_state, step_slider, trace_display
        ]
    )

    # The slider selects a saved snapshot and redraws the explanation.
    step_slider.change(
        fn=render_trace,
        inputs=[trace_state, step_slider],
        outputs=trace_display
    )

    clear_button.click(
        fn=clear_all,
        inputs=None,
        outputs=[
            applicants_state, input_status, applicant_table,
            shortlist_table, full_table, top_n_input,
            step_slider, trace_display
        ]
    ).then(
        fn=lambda: ([], "Sorting has not started."),
        inputs=None,
        outputs=[trace_state, sort_status]
    )

#Launch demo
demo.launch(
      server_name="0.0.0.0",
      server_port=int(os.environ.get("PORT", 7860))
  )





