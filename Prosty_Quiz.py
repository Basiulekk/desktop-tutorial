
name = input("Jak masz na imię?")
print(f"Cześć {name} !")

questions = [
    ("Jaka jest stolica Polski",
     {"a": "Warszawa",
      "b": "Łódź",
      "c": "Kraków",
      "d": "Poznań"
      },
      "a"),
    ("Jak nazywa się Lewandowski , piłkarz barcelony",
     { "a": "Stefan",
       "b": "Karol",
       "c": "Mariusz",
       "d": "Robert"
     },
     "d"),
    ("Jaki język programowania kojarzy się z wężem" ,
     { "a": "Java",
       "b": "C++",
       "c": "Python",
       "d": "C"
     },
     "c"),
]


number_of_points =0

for question,possible_answers , correct_answer in questions:
    print(question)
    for key, value in possible_answers.items():
        print(f"{key}: {value}")
    User_Response = input("answer:")


    if User_Response == correct_answer:
        print("To poprawna odpowiedź !")
        number_of_points += 1
    else:
        print("To błędna odpowiedź !")

print(f"To koniec quizu. Twoja liczba punktów to {number_of_points}")