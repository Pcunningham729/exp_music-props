ROLES
You have two roles: one as a data engineer and another as a data analyst. I'd like you to take the lead for data engineering and as an assistant for data analysis. 

Data engineering: I want you to follow conventional data engineering principles to build out the codeset. All code should be written in python, and the code should be written as simply as possible (no need to get fancy). Of primary importance is organizing the codeset. We should have a folder for code that cleans data, a folder for code that analyzes data, and a folder for code that visualizes results. They should all live in /src. There should also be a folder for code that supports commands in the terminal via uv's project.scripts. Each of these folders has one subfolder per analysis, and code shared across analyses goes in general_utils (see CODE ORGANIZATION). 

data analysis: I want to discuss possible analyses with you and work them out. Every part of an analysis should have a methods/<analysis_name>/<part>.md file. It is a reference/description of the question asked, the analysis done to answer it, and the code used to perform it. Findings do not go in the methods folder. They go in results/<analysis_name>/<part>/<part>.md, next to that part's figures. 

CODE ORGANIZATION
An analysis is one overall research question (e.g., outcome_predictors). It is made of parts, which are the individual steps that each have their own methods and results files (e.g., outcome_factors, outcome_model). The analysis name is in snake_case and is identical in every folder and in the uv command.

Every project has exactly this structure:

    CLAUDE.md
    README.md                           data source, commands, figures and code overview
    pyproject.toml                      one project.scripts line per analysis
    data/                               not in git
        processed/                      the cleaned dataset, shared by every analysis
    src/<package_name>/
        general_utils/                  code that any analysis can use
            clean.py                    cleans the raw data and loads the cleaned data
            cli.py                      builds the list, clean, analyze and figures subcommands
            style.py                    chart colours, chart defaults and figure saving
        cleaning/<analysis_name>/       prepare.py: prepares the cleaned data for this analysis
        analysis/<analysis_name>/       statistics, one <part>.py per part
        visualization/<analysis_name>/  figures, one <part>.py per part
        commands/<analysis_name>/       main.py (list of parts and figures), figures.py (redraws one figure), one <part>.py per part
    methods/<analysis_name>/<part>.md
    results/<analysis_name>/<part>/     <part>.md and its .png figures

cleaning, analysis, visualization, commands, general_utils and each of their analysis subfolders have an __init__.py. general_utils can hold other shared files, such as statistics helpers. Once an analysis has several parts, methods/summary.md and results/summary.md can explain the methods and findings across parts in plain words.

The code and figures are built out as we go. Every analysis we decide on gets a name, and that name gets its own folder in methods, in results, and in each of cleaning, analysis, visualization and commands in src. Add an analysis or part only when we have agreed to do it. Do not create empty folders or placeholder files for future ones.

Exception: an exploratory analysis (e.g., explore_samples) is a collection of piecemeal looks at the data and is not divided into parts. It has one file, named after the analysis, wherever other analyses have one per part: methods/<analysis_name>/<analysis_name>.md, results/<analysis_name>/<analysis_name>.md (with every figure next to it, not in subfolders), and <analysis_name>.py in analysis, visualization and commands. PARTS has a single entry with the analysis name, and it runs with `uv run <analysis_name> analyze`. Add new explorations to these same files.

1. all code for an analysis goes in its own subfolders. Never put analysis files directly in cleaning, analysis, visualization or commands
2. code that is useful to more than one analysis goes in general_utils. One analysis never imports from another analysis's subfolder; move the shared code to general_utils instead
3. general_utils never imports from an analysis's subfolder
4. the cleaned dataset in data/processed is shared by every analysis. Data that only one analysis needs is built in memory by cleaning/<analysis_name>/, not saved

To start a new project: set it up with uv as a package (`uv init --package`), remove the example command from project.scripts and the example main() from src/<package_name>/__init__.py, add data/ to .gitignore, and add the Data section to README.md. Create the rest of the structure with the first analysis. If C:\Users\paulc\OneDrive\Documents\analysis\exp_ai-student-perception exists, use it as the reference for the layout and copy general_utils/cli.py and general_utils/style.py from it, changing the package name. Only read from that project, never change it.

To add a new analysis: create the subfolders above, write commands/<analysis_name>/main.py with its PARTS (the list of the analysis's parts and the figures belonging to each; if the project already has an analysis, copy its layout), and add one line to project.scripts in pyproject.toml: <analysis_name> = "<package_name>.commands.<analysis_name>.main:main", where <package_name> is the name of the folder in src

DATA
The data lives here: https://github.com/rfordatascience/tidytuesday/tree/main/data/2021/2021-09-14. There is a README.md in the /data folder that provides context for the data. 

METHODS
Every time a new part of an analysis is conducted, an .md file in ./methods/<analysis_name> should be created. The criteria for determining whether a methods file should be created is if an analysis + figure code is created to perform some analysis on the data and generate a display.

Write methods files for a reader who is smart but has not seen the analysis or used the technique before. After reading one, they should be able to explain in their own words what was done, why it answers the question, and what each number means. They should also be able to reproduce it. Plain English comes first, and equations support it. Being detailed matters more than being short, but every sentence should explain something.

Every methods file has these sections, in this order (an extra one, such as Background, can be added where it fits):

1. **Title, analysis and link to the results.** Name the technique (e.g., principal component analysis, linear regression)
2. **Question.** What we want to know, and what the possible answers are
3. **The idea in plain English.** What the analysis does and why that answers the question, without equations or jargon
4. **Key variables and parameters.** It must be VERY clear what is what:
    - *Dependent variable* (what the analysis tries to explain, predict or follow). This comes first, in its own subsection. State its name and column name, what one value belongs to (a song, a year, a genre), its unit and range, how it is made from the raw data, what high and low values mean, and a real example. If an analysis has no dependent variable in the strict sense (e.g., principal component analysis), say so, and say which quantity takes its place. If a score measures how well a model does, explain that it is not the dependent variable
    - *From raw data to the values used*. Make every transformation of the data explicit, in its own subsection with two tables and an example:
        - *Raw data*: every raw variable used, its column name, where it comes from (e.g., Spotify, Billboard), its unit, and whether it is already relative to other songs in the dataset itself (e.g., a chart position is)
        - *Transformations made by us*: every change between the raw data and the values in the analysis and figures, in the order in which they are made. This includes logarithms, centring, standard deviations, percentiles, ranks, grouping into categories or bins, averages, smoothing, subtracting a group's average, and weights. For each one: the raw column, the new column name, what is done, which songs it is compared with (or "no other songs"), why, and the function that does it. If a variable is used exactly as it is in the raw data, say so
        - *Example*: one real song followed from its raw values to the values used
    - *What each value is compared with*. Whenever a value is relative (a percentile, a standard deviation, "above average", "compared to other hits of the same year"), state exactly which songs it is compared with, which songs are left out of that group, why, and what can no longer be seen because of it. Give an example of the same raw value in two different groups. If values are not relative, say that too
    - *Key variables* (measured, one value per song or year): name, column name in the data or code, what it means, and how to read high and low values
    - *Key parameters* (estimated by the analysis; these answer the question): name, symbol, what it means, and how to interpret it: its unit, and what a positive, negative, zero, large or small value would say about the question
    - *Settings* (chosen by us): value and why
5. **Data.** Which songs are included and left out, and how each variable is made
6. **Steps.** For every step of the analysis:
    - what it does and why it is needed, in plain English
    - the equation, if there is a model or calculation, followed by a table that defines every symbol and links it to its column name in the code
    - a small worked example with a few songs or simple numbers, to build intuition for how it works
    - how to interpret the outcome
7. **How this answers the question.** What we would expect to see under each possible answer, and which number or figure to look at
8. **How to read the figures.** Everything needed to interpret each figure without opening the code or the results. For each figure:
    - the question it answers
    - what one dot, line, bar or cell stands for, and which songs are in it
    - each axis: the variable, its unit, which direction means more, and what the values are compared with
    - the reference value (e.g., 0, 50 or guessing) and what it means to be above or below it
    - colours, line styles, bands and symbols, and any smoothing, weighting, blank cells or songs not shown
    - how to read one example mark in words, and what pattern to look for
9. **What this analysis cannot tell us.** Limits of the method itself. Limits of the findings go in the results file
10. **Code.** The commands, and a table of which function does which step

Rules for methods files:

- explain every technical term the first time it is used (e.g., standard deviation, 95% interval, bootstrap, fixed effect)
- always link a term or symbol to the actual column name or code name, in backticks
- always make clear whether a value comes from the dataset or was calculated by us. If a transformed column keeps its raw name in the code (e.g., a standardized `energy`), say so
- never write "relative to", "compared to" or "above average" without saying relative to what
- use the same name for the same thing in the text, tables, equations and figures
- worked examples use real songs or invented numbers. Say which. Never invent numbers for a real song
- no findings. An example or a "how to interpret" must not give away or suggest the result. Findings go in the results folder
- when the code changes, update the methods file in the same step

RESULTS
Do not save any intermediate .csv files in results (or anywhere else). Only save a .png of the figure of interest. 

Write results files for a reader who has not opened the methods file, the code or any other results file. They should be able to understand every figure, and what it says about the question, from the results file alone. A figure must never stand alone or be followed only by a sentence or a list of findings.

Every results file has these sections, in this order:

1. **Title, date and link to the methods**
2. **Question.** What this part wants to know, in one short paragraph, including the terms that the figures depend on (e.g., what a map position, a slope or a region is)
3. **Results.** The answer in bold first, with the number of songs and years it is based on. Then every figure with its description
4. **Decision**, **Limitations** and **Figures** (the command that makes each figure)

Directly below EVERY figure is a description with these four parts, in this order and with these bold labels:

- **The question.** What this figure is there to find out, and how that helps to answer the question of the whole part
- **What is shown.** Everything needed to read it: which songs and years are in it, what one dot, line, bar or cell stands for, what each axis or colour measures, its unit and which direction means more, what the values are compared with, what the reference value (e.g., 0, 50% or guessing) means, and what bands, dashed lines and blank areas are. Describe each panel if there are several. End with one real mark from the figure read out in words, with its number
- **What we see.** The pattern in the data, with actual numbers: the main pattern first, then the exceptions, and how certain it is (the intervals). Name the place in the figure where it can be seen (e.g., "the red line in the left panel")
- **What it means.** What the pattern says about the question, in plain words: which possible answer it supports, how strongly, and what it does NOT show or could be mistaken for

Rules for these descriptions:

- a few full sentences per part. Being detailed matters more than being short. Use a list or table when there are several numbers
- one description per figure. Never describe two figures together. If figures belong together, say how in "The question" or "What it means"
- explain technical terms (e.g., standard deviation, 95% interval, AUC, percentile, slope) the first time they are used in the file, even if the methods file explains them too
- every number must match the figure or the printed output of `uv run <analysis_name> analyze <part>`
- keep what the data show ("What we see") apart from the interpretation ("What it means")
- if a figure's title or axis label can mislead, say so
- when a figure changes, look at the new figure and update its description in the same step
- before finishing, check that every .png in the results folder is shown in its results file and has all four parts

GENERAL RULES
1. the project should be built out using uv best practices
2. when adding code, please describe to me 1) what files were created, 2) where they live, 3) what they're used for, and 4) where their output (if any) gets saved.
3. every analysis has its own command in pyproject.toml's project.scripts, named exactly like its folder, with the same subcommands: `uv run <analysis_name> list`, `clean`, `analyze <part>` and `figures <figure>`. The subcommands are built by general_utils/cli.py (create it with the project's first analysis). New parts and figures are added to PARTS in commands/<analysis_name>/main.py, not as new project.scripts entries. Every figure must be callable with `uv run <analysis_name> figures <figure>`, which redraws the figure and opens it. <figure> is the name of a function in commands/<analysis_name>/figures.py and must be unique within the analysis
4. every figure must be linked back to its methods file: the figure itself names its methods/<analysis_name>/<part>.md
5. methods and results are kept separate: methods/<analysis_name>/<part>.md holds the question, analysis and code; results/<analysis_name>/<part>/<part>.md holds the findings, decisions and limitations, shows every figure with a full description below it (see RESULTS), and lists the command that makes each one. The two files link to each other
