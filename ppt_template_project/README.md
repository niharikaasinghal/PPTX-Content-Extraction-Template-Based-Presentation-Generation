------------------Overall Approach------------------

# The system is divided into four main stages.

# 1. Content Extraction
# The input presentation is parsed using the python-pptx library.
# For each slide, the system extracts:
    # Slide title
    # Body text
    # Bullet points

# The extracted data is converted into a structured format (Python dictionaries) and saved as: extracted/content.json
# This structured representation allows the system to reconstruct slides later.

# 2. Template Analysis
# Each template is analyzed to understand its layout capabilities.
# The system inspects:
#     number of slide layouts
#     number of placeholders in each layout
#     flexibility of layouts
# This information determines how well a template can support different types of slides.

# 3. Template Selection and Scoring
# Each template is assigned a score based on its compatibility with the extracted content.
# The scoring considers two main aspects:
# Template Capability
# Templates with more flexible layouts receive higher scores.

# Layout Structure	Score
# 4+ placeholders	+25
# 3 placeholders	+15
# 2 placeholders	+10
# 1 placeholder	+5

# Layouts with more placeholders can support more complex slide content.

# Content Compatibility
# Slides that contain more content require templates with richer layouts.

# Content Size	Score
# 4+ content items	+10
# 2–3 content items	+5
# 1 content item	+2

# This ensures templates that can handle dense content are preferred.

# Final Template Selection
# The template with the highest total score is selected.


# Why the Selected Template Was Chosen
# Template: ../templates/template1.pptx
# Layouts detected: 16
# Score: 395

# Template: ../templates/template2.pptx
# Layouts detected: 17
# Score: 420
# The template 2 achieved the highest compatibility score because:
# It contains more flexible slide layouts.


# How to Run the Project
# 1. Install Dependencies
# pip install python-pptx
# 2. Project Structure
# ppt_template_project
# │
# ├── input
# │   └── input.pptx
# │
# ├── templates
# │   ├── template1.pptx
# │   └── template2.pptx
# │
# ├── output
# │
# ├── extracted
# │
# └── src
#     ├── extractor.py
#     ├── template_analyzer.py
#     ├── template_selector.py
#     ├── generator.py
#     └── main.py

# 3. Run the Program
# Navigate to the src folder (cd src) and run: python main.py

# 4. Output
# The program will generate: output/final_presentation.pptx
# This file contains the recreated presentation using the selected template.

# Libraries Used- python-pptx, json