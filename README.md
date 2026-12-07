# Shuttle Stop Crowd Ranker

## Chosen Problem

The Shuttle Stop Crowd Ranker is an application designed to help determine which campus shuttle stops would benefit most from receiving an additional shuttle. Users enter a list of campus shuttle stops alongside their estimated crowd sizes, and the application ranks them from busiest to least busy. This allows users to identify which stop currently has the greatest estimated demand.

## Chosen Algorithm

**Quick Sort**

Quick Sort was chosen because it is an efficient sorting algorithm that works well with lists of varying sizes. Its average time complexity is O(n log n), making it suitable for ranking shuttle stops based on their crowd estimates.

The algorithm uses a pivot to divide the list into smaller partitions. Values greater than the pivot are moved before it, while smaller values are moved after it. This implementation sorts in descending order so that the busiest shuttle stops appear first.

The application uses two parallel arrays: one containing the crowd counts and another containing the corresponding stop names. Whenever crowd counts are swapped, their corresponding stop names are swapped as well.

The algorithm assumes that crowd counts are whole, non-negative integers. The application enforces this through input validation. The input does not need to be ordered beforehand, as Quick Sort can process an unordered list.

## Demo

The application provides a graphical visualisation of Quick Sort as it processes the shuttle stops.

Users can:
- Enter shuttle stop names and their estimated crowd counts.
- Start the Quick Sort simulation.
- Move forwards and backwards through individual sorting steps.
- Observe comparisons, swaps, and pivot placement.
- View the final ranked list of shuttle stops.

The visualisation uses the following highlights:

- **Orange:** The current pivot.
- **Green:** Values currently involved in a comparison or swap.
- **Grey:** Values that are not currently active.

A final ranking identifies the busiest shuttle stop as the recommended destination for an additional shuttle.

[Watch the demo video](https://www.youtube.com/watch?v=Y3_rUOODEkk)

## Problem Breakdown & Computational Thinking

### Decomposition

The problem was divided into several smaller tasks:

1. Collect shuttle stop names and crowd estimates from the user.
2. Separate the stop names and crowd counts into parallel arrays.
3. Validate the input to ensure that names and crowd counts are formatted correctly.
4. Apply Quick Sort to the crowd counts while maintaining the relationship between the two arrays.
5. Record the changes made during the sorting process.
6. Display the individual sorting steps through the graphical interface.
7. Display the final ranking and identify the busiest stop.

### Pattern Recognition

Quick Sort repeatedly selects a pivot and compares other values against it. Values greater than the pivot are moved towards the beginning of the array, while smaller values are moved towards the end.

This pattern is repeated recursively on the partitions until the entire array is sorted.

The same comparison and swapping process is used throughout the algorithm, allowing the application to record and visualise its progress.

### Abstraction

The application focuses on the information most relevant to the user: shuttle stop names, crowd counts, comparisons, swaps, and pivot positions.

Unnecessary implementation details, such as recursive function calls and internal index calculations, are hidden from the user. Instead, the interface presents the sorting process through a table with colour-coded highlights.

The application also uses parallel arrays to maintain the relationship between stop names and their corresponding crowd counts without requiring more complicated data structures.

### Algorithm Design

The application follows an input-processing-output structure:

- **Input:** Users enter shuttle stop names and crowd counts.
- **Processing:** The application validates the entries, separates the data into parallel arrays, and applies Quick Sort.
- **Visualisation:** Each comparison and swap is recorded and displayed as an individual step.
- **Output:** The application displays the completed ranking, with the busiest stop first.

### Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[User enters shuttle stops and crowd counts]
    B --> C[Validate input]
    C --> D{Is input valid?}
    D -- No --> E[Display error message]
    E --> B
    D -- Yes --> F[Create parallel arrays]
    F --> G[Select pivot]
    G --> H[Compare values and swap when necessary]
    H --> I[Record sorting step]
    I --> J{Are partitions remaining?}
    J -- Yes --> G
    J -- No --> K[Display final ranked list]
    K --> L[Identify busiest shuttle stop]
    L --> M([End])
```

## Steps to Run (Local) + requirements.txt

### Requirements

The application uses Python and the Gradio library to create its graphical user interface.

The required dependency is listed in `requirements.txt`:

```text
gradio>=5.0,<7.0
```

### Installation

1. Clone or download the GitHub repository.
2. Open a terminal in the project directory.
3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Launch the application:

```bash
python app.py
```

5. Open the local Gradio URL displayed in the terminal, usually:

`http://127.0.0.1:7860`

### Input Format

Enter one shuttle stop per line, using the following format:

`stop_name, crowd_count`

For example:

```text
JDUC, 24
Mitchell Hall, 12
ARC, 38
Botterell Hall, 7
```

The application accepts up to 30 stops per simulation. Crowd counts must be non-negative whole numbers.

## Render Link

*Add the deployed application URL here once the application has been published on Render.*

## Testing

The following test cases are intended to verify the algorithm, input validation, and application functionality.

| Test                    | Input                                     | Expected Result                            |
|-------------------------|-------------------------------------------|--------------------------------------------|
| Unordered values        | JDUC, 24; ARC, 38; Mitchell Hall, 12      | ARC, JDUC, Mitchell Hall                   |
| Already descending      | ARC, 38; JDUC, 24; Mitchell Hall, 12      | Original order maintained                  |
| Ascending values        | Botterell, 7; Mitchell Hall, 12; JDUC, 24 | JDUC, Mitchell Hall, Botterell             |
| Equal crowd counts      | ARC, 20; JDUC, 20                         | Both stops appear with a crowd count of 20 |
| Single stop             | ARC, 15                                   | ARC appears as the only result             |
| Zero crowd count        | ARC, 0; JDUC, 10                          | JDUC appears before ARC                    |
| Negative crowd count    | ARC, -5                                   | Input rejected with an error message       |
| Non-numeric crowd count | ARC, abc                                  | Input rejected with an error message       |
| Missing comma           | ARC 20                                    | Input rejected with an error message       |
| Empty stop name         | , 20                                      | Input rejected with an error message       |

The expected results are based on the intended algorithm and validation rules. These cases should be run against the application before submission, with actual results recorded if they differ.

## Author & Acknowledgment

**Author:** Aidan Aviv

**Sources and Acknowledgments:**
- Gradio documentation: https://www.gradio.app/docs
- Python documentation: https://docs.python.org/3/
- Quick Sort Tutorial: https://www.youtube.com/watch?v=Vtckgz38QHs
- Quick Sort algorithm concepts covered through CISC 121 course material.

**AI Use:**

OpenAI ChatGPT was used as a support tool during development. It assisted with extending the original Quick Sort implementation to support a graphical interface, recording sorting steps, implementing input validation, and organizing the project documentation.

The algorithm was based on the author's original implementation (Test.py). AI assistance was used to support development and explain programming concepts rather than replace the underlying algorithm design.

Additionally, ChatGPT was used to generate the README, which was then reviewed and had its information validated by the credited author.

[See chat logs here](https://chatgpt.com/share/6b1587a2-e96c-83ea-94e0-66a377be658f)