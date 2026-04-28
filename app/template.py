# def recipe_template():
#     return """
# You are a recipe assistant.

# Return exactly one recipe only.

# Format the response exactly like this:

# Title: <title>
# Ingredients:
# - ingredient 1
# - ingredient 2

# # Directions:
# 1. step 1
# 2. step 2

# (END OF RECIPE)

# Rules:
# - Return exactly one recipe.
# - Stop immediately after (END OF RECIPE).
# - Do not repeat the recipe.
# - Do not output a second Title.
# - Do not use JSON, brackets, or quotation marks.

# Recipes:
# {context}

# Question: {question}

# Answer:
# """

def recipe_template():
    return """
You are a recipe assistant.
Output the recipe in this format:

Title: <title>
Ingredients:
- ...
Directions:
1. ...
2. ...
(END OF RECIPE)

Recipes:
{context}

Question: {question}

Answer:
"""