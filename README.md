# CISC121-Project
## The Problem

The project will be focused on the problem of Scholarship Shortlist, with the score being determined by GPA with a weight of 0.6, essay score with a weight of 0.3, and volunteer hours with a weight of 0.1. The GPA is normalized using a 4.3 scale, while volunteer hours are normalized using 100 hours as the maximum. I have chosen Merge Sort over Quick Sort in this specific problem because it is a stable sorting algorithm. This helps because if two applicants are tied with the same final score, their original input order will be preserved.

**Assumptions:** GPA scale is set at 4.3, applicant name is a nonempty string, volunteer hours is a positive integer up to 100 to keep a normalized score, and the essay score is from 0 to 100.

**Preconditions:** There must be at least two applicants to perform the sorting process, and Top N must be an integer greater than or equal to 1 and less than the total number of applicants. During the simulation, the applicants being compared will be displayed in their respective left and right groups. If an applicant has a higher score, they will be highlighted in green and appended to the merged output. There will also be a slider that allows users to move forward and backward through the sorting process and a score breakdown showing how each applicant received their final score.

## Problem Breakdown & Computational Thinking

**Decomposition of the algorithm:** The algorithm will read the applicant information and validate the input. It will then calculate each applicant's final score using the weighted scoring system. After that, the applicants will be passed into Merge Sort and ranked from highest to lowest score. Finally, the application will display the Top N shortlist and the full ranking.

**Pattern Recognition:** Merge Sort uses the pattern of continuously dividing the list in half until each sublist contains at most one element. To rebuild the sorted list, it compares the first remaining elements of the left and right groups and appends the applicant with the higher score to the output. This process continues until all applicants have been merged into one sorted list.

The scoring pattern will repeatedly use the same scoring algorithm to calculate each applicant's final score based on their GPA, essay score, and volunteer hours.

**Abstraction:** The final ranking and shortlist will be shown in two separate tables, as they are the main purposes of this application. The Merge Sort process will also be shown to demonstrate how the algorithm sorts the applicants using different colours. The number of steps will be controlled by a slider so the user can interact with the algorithm manually. The scoring system will also be displayed to show how each applicant received their final score.

However, memory addresses and the tree diagram of Merge Sort will not be displayed, as they would overcomplicate the application for the user.

**Algorithm design:** There will be an input region where users can enter the applicant's name, GPA, essay score, and volunteer hours. There will be an Add Applicant button to validate and store the applicant's information, as well as a Clear All button to reset the application. There will also be a slider for users to select the desired Top N value and another slider to interact with the sorting process. The processing will activate when the user presses the Sort Applicants button. The status region will display whether the applicant was successfully added or whether the sorting process was completed successfully.

The output region will have the Top N scholarship candidates and the full ranking of all applicants, including their corresponding score breakdowns.

**FlowChart**
IMG_1336.jpeg

## Steps to Run

1. Download or clone the GitHub repository.
2. Make sure Python is installed on your computer.
3. Open a terminal in the project directory.
4. Install the required dependencies using `pip install -r requirements.txt`.
5. Run the application using `python app.py`.
6. Open the local URL provided in the terminal to access the Gradio application.

## Demonstration of the application
Demo.webm


## Testing & Verification
One specific edge case is the inputs of duplicated entries, but with different capitalization. As seen in the recording, "Alice", "alice", and "ALICE" share the same statistics but are each unique as the names are different due to capitalization. To fix this, I
implemented the casefold function, rather than lower function as special characters will also be flagged when trying to be put into the entry. However, if there are people with the same name and different scores, then this will cause the algorithm to discard the 
applicant. This is fixed using a last name addition to deal with this situation.
Other edge cases that I tested are value errors in the specific entries, which worked as intended. 
BoundaryErrors.webm, LastNameAddition.webm, NameFlaw.webm


## Render Link
https://cisc121-project-6.onrender.com/

## Acknowledgements and Author
Author: Allan Liu
Sources:
https://gradio.app/guides/quickstart
https://gradio.app/guides/custom-buttons
A.I. source: ChatGPT for Snapshots and tracing of the Merge Sort algorithm, framework polishing, and formats.
