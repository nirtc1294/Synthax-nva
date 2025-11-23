## MAIN QUIZ

Time Limit : {{ time }}

{% for question in questions %}

Question {{ loop.index }}

{{ question.question }}

{% for option in question.options %}
{{ option }}
{% endfor %}

Correct Answer : {{ question.answer }}
{% endfor %}