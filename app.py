import os
import gradio as gr
import html


# Record the current state of both arrays and the operation being performed
def recordStep(arr, parallelArr, steps, message,
               active=-1, pivot=-1, second=-1):

    steps.append({
        "numbers": arr.copy(),
        "names": parallelArr.copy(),
        "message": message,
        "active": active,
        "pivot": pivot,
        "second": second
    })


def sort(arr, start, end, parallelArr, steps):
    # Base case
    if end <= start:
        return

    # Find pivot using part function
    pivot = part(arr, start, end, parallelArr, steps)

    # Call quicksort again with left and right sides respectively
    sort(arr, start, pivot - 1, parallelArr, steps)
    sort(arr, pivot + 1, end, parallelArr, steps)


def part(arr, start, end, parallelArr, steps):
    # Default pivot to the end of array
    pivot = arr[end]

    # i will be used to iterate through the array
    i = start - 1

    # Iterate through array
    for j in range(start, end):

        # Compare current value with pivot
        if arr[j] > pivot:

            recordStep(
                arr, parallelArr, steps,
                f"Comparing {parallelArr[j]} ({arr[j]}) "
                f"with pivot ({pivot}). A swap is needed.",
                j, end
            )

            # Increment i by 1, swap around values at index i and j
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            parallelArr[i], parallelArr[j] = parallelArr[j], parallelArr[i]

            recordStep(
                arr, parallelArr, steps,
                f"Swapped {parallelArr[i]} and {parallelArr[j]}.",
                i, end, j
            )

        else:
            recordStep(
                arr, parallelArr, steps,
                f"{parallelArr[j]} ({arr[j]}) is not greater "
                f"than the pivot ({pivot}). No swap needed.",
                j, end
            )

    # Final swap for final pivot point
    i += 1

    arr[i], arr[end] = arr[end], arr[i]
    parallelArr[i], parallelArr[end] = parallelArr[end], parallelArr[i]

    recordStep(
        arr, parallelArr, steps,
        f"Pivot {parallelArr[i]} ({arr[i]}) has reached "
        f"its correct position.",
        i, i, end
    )

    # Pivot location return
    return i


# Convert the current sorting step into an HTML visualization
def displayStep(steps, currentStep):

    if len(steps) == 0:
        return "<p>No sorting simulation available.</p>"

    step = steps[currentStep]

    output = """
    <div style="overflow-x:auto;">
    <table style="width:100%; border-collapse:collapse; text-align:left;">
    <tr>
    <th style="padding:10px; border-bottom:2px solid #888;">Stop</th>
    <th style="padding:10px; border-bottom:2px solid #888;">Crowd Count</th>
    <th style="padding:10px; border-bottom:2px solid #888;">Position</th>
    </tr>
    """

    for i in range(len(step["numbers"])):

        if i == step["pivot"]:
            background = "#a66b20"
            label = "PIVOT"

        elif i == step["active"] or i == step["second"]:
            background = "#287d55"
            label = "ACTIVE"

        else:
            background = "#555555"
            label = "Unchanged"

        name = html.escape(step["names"][i])

        output += f"""
        <tr style="background-color:{background}; color:white;">
        <td style="padding:10px; border-bottom:1px solid #999;">
        {name}
        </td>
        <td style="padding:10px; border-bottom:1px solid #999;">
        {step["numbers"][i]}
        </td>
        <td style="padding:10px; border-bottom:1px solid #999;">
        {label}
        </td>
        </tr>
        """

    output += "</table></div>"

    return output


# Validate input and begin sorting
def crowdRanker(inputText):

    nameArr = []
    numArr = []

    lines = inputText.splitlines()

    if len(lines) == 0:
        return [], 0, "", "Please enter at least one shuttle stop."

    for lineNumber, line in enumerate(lines, 1):

        line = line.strip()

        # Ignore empty lines
        if line == "":
            continue

        # Find comma separating stop name and crowd count
        comma = line.find(",")

        if comma == -1 or comma != line.rfind(","):
            return [], 0, "", f"Formatting error on line {lineNumber}. Use: stop_name, crowd_count"

        name = line[:comma].strip()
        count = line[comma + 1:].strip()

        if name == "":
            return [], 0, "", f"Line {lineNumber}: Stop name cannot be empty."

        try:
            count = int(count)

            if count < 0:
                return [], 0, "", f"Line {lineNumber}: Crowd count cannot be negative."

        except ValueError:
            return [], 0, "", f"Line {lineNumber}: Crowd count must be a whole number."

        nameArr.append(name)
        numArr.append(count)

    if len(numArr) == 0:
        return [], 0, "", "Please enter at least one valid shuttle stop."

    if len(numArr) > 30:
        return [], 0, "", "Please enter no more than 30 stops."

    # Create an array to store each sorting step
    steps = []

    recordStep(
        numArr, nameArr, steps,
        "Starting Quick Sort. The pivot is selected from the end of the array."
    )

    # Run Quick Sort
    sort(numArr, 0, len(numArr) - 1, nameArr, steps)

    # Record completion
    recordStep(
        numArr, nameArr, steps,
        "Sorting complete! Stops are now ranked from busiest to least busy."
    )

    return steps, 0, displayStep(steps, 0), steps[0]["message"]


# Move to the next sorting step
def nextStep(steps, currentStep):

    if len(steps) == 0:
        return 0, "", "Start a simulation first."

    if currentStep < len(steps) - 1:
        currentStep += 1

    return (
        currentStep,
        displayStep(steps, currentStep),
        f"Step {currentStep + 1} of {len(steps)}: {steps[currentStep]['message']}"
    )


# Move to the previous sorting step
def previousStep(steps, currentStep):

    if len(steps) == 0:
        return 0, "", "Start a simulation first."

    if currentStep > 0:
        currentStep -= 1

    return (
        currentStep,
        displayStep(steps, currentStep),
        f"Step {currentStep + 1} of {len(steps)}: {steps[currentStep]['message']}"
    )


# Display final ranking
def finalRanking(steps):

    if len(steps) == 0:
        return "Run a simulation first."

    final = steps[-1]

    output = "## Final Shuttle Stop Ranking\n\n"

    for i in range(len(final["numbers"])):
        output += (
            f"{i + 1}. **{final['names'][i]}** "
            f"— {final['numbers'][i]} people\n\n"
        )

    output += (
        f"**Recommended extra shuttle destination:** "
        f"{final['names'][0]}"
    )

    return output


# Create Gradio interface
with gr.Blocks(title="Shuttle Stop Crowd Ranker") as app:

    gr.Markdown("# Shuttle Stop Crowd Ranker")

    gr.Markdown(
        "Enter campus shuttle stops and their estimated crowd sizes. "
        "Quick Sort will rank the stops from busiest to least busy."
    )

    with gr.Row():

        with gr.Column():

            inputBox = gr.Textbox(
                label="Shuttle Stops",
                placeholder="JDUC, 24\nMitchell Hall, 12\nARC, 38",
                lines=8
            )

            startButton = gr.Button("Start Quick Sort", variant="primary")

        with gr.Column():

            gr.Markdown("### Sorting Instructions")

            gr.Markdown(
                "- **Orange:** Current pivot\n"
                "- **Green:** Values being compared or swapped\n"
                "- **Grey:** Values not currently active\n\n"
                "The pivot is selected from the end of each partition."
            )

    # Store sorting history and current position
    stepsState = gr.State([])
    currentState = gr.State(0)

    gr.Markdown("## Sorting Visualization")

    status = gr.Markdown("Enter stops and press Start Quick Sort.")

    visualization = gr.HTML()

    with gr.Row():

        previousButton = gr.Button("Previous Step")
        nextButton = gr.Button("Next Step")

    gr.Markdown("## Final Results")

    results = gr.Markdown()

    startButton.click(
        crowdRanker,
        inputs=[inputBox],
        outputs=[stepsState, currentState, visualization, status]
    ).then(
        finalRanking,
        inputs=[stepsState],
        outputs=[results]
    )

    nextButton.click(
        nextStep,
        inputs=[stepsState, currentState],
        outputs=[currentState, visualization, status]
    )

    previousButton.click(
        previousStep,
        inputs=[stepsState, currentState],
        outputs=[currentState, visualization, status]
    )

# Launch application
app.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
