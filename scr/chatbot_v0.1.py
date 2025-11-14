## 🧠 Code (v0.1 – Current Version)

```python
name = input("Hello! What is your name?")
print(f"Nice to meet you, {name}! Welcome to our school.")
subject_input = input('What would you like to study?').strip().lower()

course_exists = True

if subject_input == 'english':
  print('Great! Our English classes take place on Mondays and Fridays from 9am to 11am.')  
elif subject_input == 'python' or subject_input == 'phyton':
  print("We're glad to have a future programmer with us! Our Python classes take place on Saturdays from 11am to 2pm.")
elif subject_input == 'design':
  print("Amazing! Our Design classes take place on Tuesdays and Thursdays from 12pm to 2pm.")
else:
  print("Oh, no! I'm afraid we don't have this course yet. But I'm sure our directors are working hard to make it available as soon as possible.")
  print('Have a good day!')
  course_exists = False 

if course_exists:
  enrollment = input(f'May I proceed with your enrollment in the subject {subject_input}?').strip().lower()

  if enrollment == 'no':
    print(f"That is okay! In case you change your mind, I'm always here. If you need any additional information or assistance, please contact our support team.")
  else:
    e_mail = input('Awesome! Finally, I need to collect some information to conclude your student profile. Shall we begin? Please provide your e-mail address.')
    full_name = input("Please provide your full name.")
    phone = input("Please, provide a valid contact number.")
    print(
    f"\nThank you for choosing our school to be part of your learning journey!\n"
    f"You are successfully enrolled in the {subject_input.capitalize()} course "
    f"under the name {full_name}, e-mail: {e_mail}, and phone: {phone}.\n"
    f"Happy studies!")
