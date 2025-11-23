# RESULTS OF QUIZ {{ quiz_id }}

{% include 'downloaded_quiz.md' with time = quiz.time, questions = quiz.questions%}

## STUDENT ANSWERS

{% for person in people %}

